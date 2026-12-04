"""Let the Jyutping model listen to the length of a recording instead of always 30 seconds.

    uv run --python 3.12 --with onnx --with numpy tools/shorten_whisper.py

WhisperPOC exports the model for exactly 30 s of sound. This rewrites the two files in
data/models/pronunciation so that they take any length up to that; the weights stay as they are,
and 30 s of input still give exactly the same output. speech/onnx_whisper.py works with both kinds
of files and is faster with the rewritten ones. Running it again changes nothing.
"""

import os

import numpy as np
import onnx
from onnx import helper, numpy_helper

PROJECT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_DIR = os.path.join(PROJECT, 'data', 'models', 'pronunciation')
FRAMES = 1500       # encoder frames in 30 s


def constants(graph):
    values = {t.name: numpy_helper.to_array(t) for t in graph.initializer}
    for node in graph.node:
        if node.op_type == 'Constant':
            values[node.output[0]] = numpy_helper.to_array(node.attribute[0].t)
    return values


def flexible(value_info, name):
    value_info.type.tensor_type.shape.dim[2].dim_param = name


def save(model, path):
    graph = model.graph
    del graph.value_info[:]         # shapes inside the graph, worked out for 30 s
    used = {name for node in graph.node for name in node.input}
    for node in [n for n in graph.node if n.op_type == 'Constant' and n.output[0] not in used]:
        graph.node.remove(node)
    onnx.checker.check_model(model)
    onnx.save(model, path + '.tmp')
    os.replace(path + '.tmp', path)
    print('rewrote', os.path.relpath(path, PROJECT))


def encoder(path):
    model = onnx.load(path)
    graph = model.graph
    if graph.input[0].type.tensor_type.shape.dim[2].dim_param:
        print(os.path.relpath(path, PROJECT), 'takes any length already')
        return
    values = constants(graph)

    # the position table is added whole: take as many rows as there are frames
    (table,) = [t.name for t in graph.initializer if list(t.dims)[:1] == [FRAMES]]
    (add,) = [n for n in graph.node if table in n.input]
    (frames,) = [name for name in add.input if name != table]
    graph.initializer.append(numpy_helper.from_array(np.array([0], dtype=np.int64), 'first_row'))
    at = list(graph.node).index(add)
    graph.node.insert(at, helper.make_node('Shape', [frames], ['frame_count'], start=1, end=2))
    graph.node.insert(at + 1, helper.make_node('Slice', [table, 'first_row', 'frame_count', 'first_row'], ['positions']))
    add.input[list(add.input).index(table)] = 'positions'

    # reshapes with the length written into them: 0 keeps the length the input has
    for node in graph.node:
        target = values.get(node.input[1]) if node.op_type == 'Reshape' else None
        if target is not None and FRAMES in target.tolist():
            assert target[1] == FRAMES and list(target).count(FRAMES) == 1, target
            target = target.copy()
            target[1] = 0
            name = 'shape_' + '_'.join(map(str, target)).replace('-', 'm')
            if name not in {t.name for t in graph.initializer}:
                graph.initializer.append(numpy_helper.from_array(target, name))
            node.input[1] = name

    flexible(graph.input[0], 'mel_frames')
    for output in graph.output:
        flexible(output, 'frames')
    save(model, path)


def decoder(path):
    model = onnx.load(path)
    cross = [i for i in model.graph.input if i.name in ('cross_k', 'cross_v')]
    if cross[0].type.tensor_type.shape.dim[2].dim_param:
        print(os.path.relpath(path, PROJECT), 'takes any length already')
        return
    assert not any(FRAMES in v.tolist() for v in constants(model.graph).values() if v.ndim == 1 and v.size < 8)
    for value_info in cross:
        flexible(value_info, 'frames')
    save(model, path)


if __name__ == '__main__':
    encoder(os.path.join(MODEL_DIR, 'whisperjp_encoder.onnx'))
    decoder(os.path.join(MODEL_DIR, 'whisperjp_decoder.onnx'))
