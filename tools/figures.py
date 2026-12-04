"""Draw a picture for the README: pieces of the app's window with boxes, arrows and short notes on them.

Used by tools/screenshots.py. Everything is in points with the origin at the top left, drawn at 2x.
"""

import Quartz       # noqa: F401  lets PyObjC handle the CGContext below
from AppKit import (NSAffineTransform, NSBezierPath, NSBitmapImageRep, NSCalibratedRGBColorSpace, NSColor,
                    NSCompositingOperationSourceOver, NSCursor, NSFont, NSFontAttributeName,
                    NSForegroundColorAttributeName, NSGraphicsContext, NSImage, NSImageInterpolationHigh)
from Foundation import NSAttributedString, NSMakePoint, NSMakeRect, NSMakeSize

SCALE = 2
PNG = 4             # NSBitmapImageFileTypePNG
NOTE = '#7C4DE8'    # used nowhere in the app, so a note is never taken for a part of it
FONT = {'normal': 'PingFangSC-Regular', 'bold': 'PingFangSC-Semibold'}


def color(text):
    return NSColor.colorWithCalibratedRed_green_blue_alpha_(*(int(text[k:k + 2], 16) / 255 for k in (1, 3, 5)), 1)


def bitmap(width, height, scale=SCALE):
    rep = NSBitmapImageRep.alloc().initWithBitmapDataPlanes_pixelsWide_pixelsHigh_bitsPerSample_samplesPerPixel_hasAlpha_isPlanar_colorSpaceName_bytesPerRow_bitsPerPixel_(
        None, round(width * scale), round(height * scale), 8, 4, True, False, NSCalibratedRGBColorSpace, 0, 0)
    rep.setSize_(NSMakeSize(width, height))
    return rep


def capture(window, scale=SCALE):
    """The inside of an NSWindow, without the title bar. A larger scale is for a piece that is enlarged."""
    view = window.contentView()
    size = view.bounds().size
    rep = bitmap(size.width, size.height, scale)
    view.cacheDisplayInRect_toBitmapImageRep_(view.bounds(), rep)
    image = NSImage.alloc().initWithSize_(size)
    image.addRepresentation_(rep)
    return image


def spot(widget, pad=4):
    """Where a widget is in its window: (x, y, width, height), with some room around it."""
    top = widget.winfo_toplevel()
    return (widget.winfo_rootx() - top.winfo_rootx() - pad, widget.winfo_rooty() - top.winfo_rooty() - pad,
            widget.winfo_width() + 2 * pad, widget.winfo_height() + 2 * pad)


def around(*rects):
    """The smallest rectangle that holds all of them."""
    x, y = min(r[0] for r in rects), min(r[1] for r in rects)
    return x, y, max(r[0] + r[2] for r in rects) - x, max(r[1] + r[3] for r in rects) - y


class Figure:

    def __init__(self, width, height, image):
        """image: a capture; the figure gets the colour of its corner, so pieces of it have no visible edge."""
        self.width, self.height = width, height
        self.rep = bitmap(width, height)
        cg = NSGraphicsContext.graphicsContextWithBitmapImageRep_(self.rep).CGContext()
        self.context = NSGraphicsContext.graphicsContextWithCGContext_flipped_(cg, True)
        NSGraphicsContext.saveGraphicsState()
        NSGraphicsContext.setCurrentContext_(self.context)
        self.context.setImageInterpolation_(NSImageInterpolationHigh)
        flip = NSAffineTransform.transform()
        flip.translateXBy_yBy_(0, height)
        flip.scaleXBy_yBy_(1, -1)
        flip.concat()
        image.representations()[0].colorAtX_y_(1, 1).set()
        NSBezierPath.bezierPathWithRoundedRect_xRadius_yRadius_(NSMakeRect(0, 0, width, height), 10, 10).fill()

    def save(self, path):
        NSGraphicsContext.restoreGraphicsState()
        self.rep.representationUsingType_properties_(PNG, None).writeToFile_atomically_(path, True)

    def piece(self, image, crop, x=0, y=0, zoom=1):
        """Put a part of a capture at x, y. Returns a function from places in the window to places here."""
        cx, cy, w, h = crop
        source = NSMakeRect(cx, image.size().height - cy - h, w, h)
        image.drawInRect_fromRect_operation_fraction_respectFlipped_hints_(
            NSMakeRect(x, y, w * zoom, h * zoom), source, NSCompositingOperationSourceOver, 1, True, None)
        return lambda r: (x + (r[0] - cx) * zoom, y + (r[1] - cy) * zoom, r[2] * zoom, r[3] * zoom)

    def box(self, rect):
        color(NOTE).set()
        path = NSBezierPath.bezierPathWithRoundedRect_xRadius_yRadius_(NSMakeRect(*rect), 7, 7)
        path.setLineWidth_(2.5)
        path.stroke()

    def pointer(self, rect):
        """A mouse pointer on the lower right of a rectangle."""
        image = NSCursor.arrowCursor().image()
        size = image.size()
        image.drawInRect_fromRect_operation_fraction_respectFlipped_hints_(
            NSMakeRect(rect[0] + rect[2] * 0.8, rect[1] + rect[3] * 0.5, size.width * 1.5, size.height * 1.5),
            NSMakeRect(0, 0, 0, 0), NSCompositingOperationSourceOver, 1, True, None)

    def arrow(self, start, end):
        color(NOTE).set()
        (x1, y1), (x2, y2) = start, end
        length = max(((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5, 1)
        ux, uy = (x2 - x1) / length, (y2 - y1) / length
        line = NSBezierPath.bezierPath()
        line.setLineWidth_(2.5)
        line.moveToPoint_(NSMakePoint(x1, y1))
        line.lineToPoint_(NSMakePoint(x2 - ux * 8, y2 - uy * 8))
        line.stroke()
        head = NSBezierPath.bezierPath()
        head.moveToPoint_(NSMakePoint(x2, y2))
        for side in (1, -1):
            head.lineToPoint_(NSMakePoint(x2 - ux * 11 + side * uy * 6, y2 - uy * 11 - side * ux * 6))
        head.closePath()
        head.fill()

    def note(self, text, x, y, anchor='left', to=None, number=None, detail='', box=True, size=15):
        """A note in a coloured pill. x is its left side, right side or middle, as anchor says; y its middle.
        to: the rectangle it is about, which gets a box and an arrow. Returns the place of the pill.
        """
        def attributed(t, weight, s):
            return NSAttributedString.alloc().initWithString_attributes_(t, {
                NSFontAttributeName: NSFont.fontWithName_size_(FONT[weight], s), NSForegroundColorAttributeName: NSColor.whiteColor()})

        lines = [attributed(t, 'bold', size) for t in text.split('\n')] + \
                [attributed(t, 'normal', size - 2) for t in detail.split('\n') if t]
        sizes = [t.size() for t in lines]
        indent = 30 if number else 12
        w, h = max(s.width for s in sizes) + indent + 12, sum(s.height for s in sizes) + 10
        left, top = x - {'left': 0, 'right': w, 'middle': w / 2}[anchor], y - h / 2
        pill = (left, top, w, h)
        if to is not None:
            if box:
                self.box(to)
            self.arrow(*self.between(pill, to))
        color(NOTE).set()
        NSBezierPath.bezierPathWithRoundedRect_xRadius_yRadius_(NSMakeRect(*pill), 9, 9).fill()
        if number:
            NSColor.whiteColor().set()
            NSBezierPath.bezierPathWithOvalInRect_(NSMakeRect(left + 8, top + 5 + sizes[0].height / 2 - 9, 18, 18)).fill()
            digit = NSAttributedString.alloc().initWithString_attributes_(str(number), {
                NSFontAttributeName: NSFont.fontWithName_size_(FONT['bold'], 13), NSForegroundColorAttributeName: color(NOTE)})
            digit.drawAtPoint_(NSMakePoint(left + 17 - digit.size().width / 2, top + 5 + (sizes[0].height - digit.size().height) / 2))
        for line, s in zip(lines, sizes):
            line.drawAtPoint_(NSMakePoint(left + indent, top + 5))
            top += s.height
        return pill

    @staticmethod
    def between(a, b):
        """Start on the edge of a and end on the edge of b for an arrow: straight where they face each other."""
        def meet(a0, a1, b0, b1):
            low, high = max(a0, b0), min(a1, b1)
            if low < high:
                return (low + high) / 2, (low + high) / 2
            return (a1, b0) if a1 <= b0 else (a0, b1)

        (ax, bx), (ay, by) = meet(a[0], a[0] + a[2], b[0], b[0] + b[2]), meet(a[1], a[1] + a[3], b[1], b[1] + b[3])
        if ax != bx and ay != by:       # from the middle of the pill's side to the corner
            ay = a[1] + a[3] / 2
            by += 6 if by == b[1] else -6
        return (ax, ay), (bx, by)
