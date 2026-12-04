"""The language of the interface: English, or Chinese from the table below.

The code says tr('English text'), with values by name: tr('{n} words', n=3). A text that is not in the
table stays English. Nothing but the interface is translated: lyrics, jyutping and saved data are the
same in both languages.
"""

import re
import subprocess

LANGUAGES = {'en': 'English', 'zh': '中文'}

ZH = {
    # everywhere
    'Learning Cantonese': '粤语歌学习',
    'Home': '首页',
    'Back': '返回',
    'Settings': '设置',
    'Select Songs': '曲库',
    'Word Book': '生词本',
    'Flashcards': '记忆卡片',
    'Dictation': '粤拼默写',
    'Pronunciation': '发音练习',
    'Cancel': '取消',
    'Close': '关闭',
    'All songs': '全部歌曲',
    '{n} songs': '{n} 首歌曲',

    # menu bar
    'Main': '菜单',
    'Settings…': '设置…',
    'Exit': '退出',

    # keys
    'Left {key}': '左 {key}',
    'Right {key}': '右 {key}',
    'Space': '空格',

    # dates
    'today': '今天',
    'yesterday': '昨天',
    'tomorrow': '明天',
    'new': '新字',
    'just now': '刚刚',
    '{n} min ago': '{n} 分钟前',
    '{n} h ago': '{n} 小时前',
    '{n} days ago': '{n} 天前',
    'in {n} days': '{n} 天后',

    # tables
    'Song': '歌曲',
    'Practiced': '练习次数',
    'Completed': '完成度',
    'Error rate': '错误率',
    'Last practiced': '最近练习',
    'Word': '汉字',
    'Pinyin': '粤拼',
    'Mistakes': '错误次数',
    'This time': '本次错误',
    'Songs': '来源歌曲',
    'Level': '熟练度',
    'Next review': '下次复习',
    'Marked': '标记',
    'Mostly': '主要问题',
    'not heard': '未检测到',
    'unclear': '无法判断',
    'Click header: sort  ·  Shift-click: add sort level  ·  right-click: filter  ·  drag header border: resize':
        '单击表头：排序  ·  Shift + 单击：多级排序  ·  右键单击表头：筛选  ·  拖动表头边界：调整列宽',
    'Marked: times marked / times checked  ·  Click header: sort  ·  right-click: filter  ·  drag header border: resize':
        '标记：标记次数 / 评测次数  ·  单击表头：排序  ·  右键单击表头：筛选  ·  拖动表头边界：调整列宽',
    'Reset View': '重置视图',
    'Filter': '筛选',
    'Filter by {column}': '按“{column}”筛选',
    'All': '全选',
    'None': '全不选',
    'Apply': '应用',
    'Clear Filter': '清除筛选',
    '{n} of {total} values selected': '已选 {n} / {total} 项',

    # home
    '{songs} songs  ·  {words} words in word book  ·  {due} due for review':
        '{songs} 首歌曲  ·  生词本 {words} 字  ·  今日待复习 {due} 字',
    'Flashcards ({n})': '记忆卡片（{n}）',
    'Continue': '继续练习',
    'line {n} / {total}  ·  {ago}': '第 {n} / {total} 行  ·  {ago}',
    'not started': '尚未开始',

    # settings
    'Keys': '快捷键',
    'For the pronunciation lyrics and all flashcards (Whole phrase: flashcards only)\nClick a key to change it':
        '适用于发音练习和所有记忆卡片（“整句示范”仅用于记忆卡片）\n单击按键即可修改',
    'Record': '录音',
    'Listen': '示范发音',
    'Whole phrase': '整句示范',
    'My recording': '录音回放',
    'Press a key…': '请按新的按键…',
    'Esc: keep the old key': 'Esc：保留原按键',
    "This key can't be used, press another one": '该按键不可用，请换一个',
    '{key} is already used, press another key  ·  Esc: keep the old key': '{key} 已被占用，请换一个  ·  Esc：保留原按键',
    '{key} is already used for {name}, press another key  ·  Esc: keep the old key':
        '{key} 已用于“{name}”，请换一个  ·  Esc：保留原按键',
    'Saved': '已保存',
    'Recording': '录音方式',
    'Press twice': '点按录音',
    'Press the key to start, press it again to stop and check': '按一次开始录音，再按一次结束并评测',
    'Hold': '长按录音',
    'Keep the key down while you speak, let go to stop and check': '按住按键录音，松开后结束并评测',
    'Done': '完成',

    # song table and download
    'Search': '搜索',
    'Search Online': '在线搜索',
    'Show Lyrics': '查看歌词',
    'Delete Song': '删除歌曲',
    'Select a song': '未选择歌曲',
    'Please select a song first.': '请先选择一首歌曲。',
    'Delete “{song}” and its practice statistics?': '确定删除《{song}》及其练习记录吗？',
    'Type a song name in the search box first.': '请先在搜索框中输入歌名。',
    'Results for “{query}”': '“{query}”的搜索结果',
    'No song with this exact name in songs info.csv.': '歌曲索引中没有完全同名的歌曲。',
    'Download Lyric': '下载歌词',
    'Song exists': '歌曲已存在',
    '“{song}” is already downloaded. Download it again?': '《{song}》已下载，是否重新下载？',
    'Download': '下载',
    'Downloading…': '正在下载…',
    'Download failed': '下载失败',
    'Could not download “{song}”:\n{error}': '无法下载《{song}》：\n{error}',
    'No lyrics found on the page': '页面中没有歌词',
    'Downloaded': '下载完成',
    '“{song}” by {singer} is ready to practise.': '《{song}》（{singer}）已添加到曲库。',

    # lyrics
    'Show tones': '显示声调',
    'Show jyutping': '显示粤拼',
    'Green jyutping = words in your word book (ones you got wrong before)': '绿色粤拼：已收入生词本的字（曾经答错）',
    'This song has no lyrics.': '这首歌曲没有歌词。',
    'Line {n} / {total}': '第 {n} / {total} 行',

    # dictation
    'Check': '检查',
    'Back to line 1': '回到第 1 行',
    'Words to review from this session': '本次需要复习的字',
    'Review in Word Book ({n})': '在生词本中复习（{n}）',
    'Enter: check, Enter again: next line  ·  ← →: change line (nothing typed, or already checked)':
        'Enter：检查，再按一次进入下一行  ·  ← →：切换歌词行（未输入或已检查时）',
    'Completed {done}/{total} lines ({percent})  ·  error rate {error}  ·  practised {n} time':
        '已完成 {done}/{total} 行（{percent}）  ·  错误率 {error}  ·  练习 {n} 次',
    'Completed {done}/{total} lines ({percent})  ·  error rate {error}  ·  practised {n} times':
        '已完成 {done}/{total} 行（{percent}）  ·  错误率 {error}  ·  练习 {n} 次',
    '🎉 You reached the end of the song  ·  {n} word missed this time': '已到歌曲末尾  ·  本次答错 {n} 字',
    '🎉 You reached the end of the song  ·  {n} words missed this time': '已到歌曲末尾  ·  本次答错 {n} 字',
    '🎉 You reached the end of the song  ·  nothing missed this time': '已到歌曲末尾  ·  本次全部正确',
    'There is no input': '尚未输入',
    '✗ {n} wrong — answers in green  ·  Enter for next line': '✗ 错误 {n} 处，正确读音以绿色显示  ·  Enter：下一行',
    '✓ All correct  ·  Enter for next line': '✓ 全部正确  ·  Enter：下一行',

    # recording
    'Speed': '语速',
    'Speech models not found in {folder}': '未找到语音模型：{folder}',
    'Pronunciation check is not available on this Mac: {error}': '此 Mac 无法使用发音评测：{error}',
    'Loading speech models…': '正在加载语音模型…',
    '● Record': '● 录音',
    '● Record ({key})': '● 开始录音（{key}）',
    '● Hold to record ({key})': '● 按住录音（{key}）',
    '● Let go to check': '● 松开后评测',
    '■ Stop and check ({key})': '■ 结束并评测（{key}）',
    'Starting microphone…': '正在启动麦克风…',
    'Starting microphone… wait': '正在启动麦克风，请稍候…',
    'Checking…': '正在评测…',
    'Listening to your recording…': '正在分析录音…',
    '{key}: start / stop recording': '{key}：开始 / 结束录音',
    'Hold {key}: record': '按住 {key}：录音',
    '1–{n}: listen at that speed': '1–{n}：以该语速播放示范',
    'Press {key}, then {prompt}': '按 {key}，然后{prompt}',
    'Hold {key} and {prompt}': '按住 {key}，{prompt}',
    '● Recording': '● 正在录音',
    '● Recording  {seconds} s  ·  {prompt}, then press {key}': '● 正在录音  {seconds} 秒  ·  {prompt}，完成后按 {key}',
    '● Recording  {seconds} s  ·  {prompt}, then let go of {key}': '● 正在录音  {seconds} 秒  ·  {prompt}，完成后松开 {key}',
    'Too short. Keep {key} down until you have finished': '录音过短，请按住 {key} 直到读完',
    'Could not open the microphone: {error}': '无法打开麦克风：{error}',
    'The microphone did not start. Check the input device in System Settings → Sound':
        '麦克风未启动，请在“系统设置 → 声音”中检查输入设备',
    'No voice was recorded. If this keeps happening, allow the microphone in '
    'System Settings → Privacy & Security → Microphone':
        '未检测到声音。如果反复出现，请在“系统设置 → 隐私与安全性 → 麦克风”中允许使用麦克风',
    'The check failed: {error}': '评测失败：{error}',
    '▶ {name} ({key})': '▶ {name}（{key}）',
    '■ Stop': '■ 停止',
    'Could not play the sound: {error}': '无法播放声音：{error}',
    'This Mac has no Cantonese voice. Add one in System Settings → Accessibility → '
    'Spoken Content → System Voice → Manage Voices':
        '此 Mac 没有粤语嗓音，请在“系统设置 → 辅助功能 → 朗读内容 → 系统嗓音 → 管理嗓音”中添加',
    "the Mac's voice did not answer, try again": '系统嗓音没有响应，请重试',
    'the sound could not be played': '音频播放出错',

    # pronunciation of a lyric line
    'sing or read the line': '唱出或读出这一行',
    '← →: change line  ·  Enter: next line': '← →：切换歌词行  ·  Enter：下一行',
    "This line can't be checked: its characters and jyutping don't pair up one to one":
        '这一行无法评测：汉字与粤拼不能逐一对应',
    'Red: sounded different, with what was heard below  ·  Amber: lazy sound (懒音), common in casual speech'
    '  ·  Tones are not checked':
        '红色：声母或韵母可能有误，下方为听到的读音  ·  琥珀色：懒音，日常口语中常见  ·  不评测声调',
    'Marked in this session': '本次标记的字',
    'Pronunciation Book': '发音易错字',
    '🎉 You reached the end of the song': '已到歌曲末尾',
    '{n} sounded different': '{n} 字可能有误',
    '{n} lazy sound': '{n} 处懒音',
    '{n} lazy sounds': '{n} 处懒音',
    '{marks}  ·  Enter for next line': '{marks}  ·  Enter：下一行',
    '✓ Sounds right  ·  Enter for next line': '✓ 声母、韵母正确  ·  Enter：下一行',

    # word book
    '{song}  ·  missed this time': '{song}  ·  本次答错',
    'Highlight': '标为重点',
    'Delete': '删除',
    'Clear': '清空',
    '{n} words': '共 {n} 字',
    '{shown} of {total} words shown': '显示 {shown} / {total} 字',
    '{n} characters': '共 {n} 字',
    '{shown} of {total} characters shown': '显示 {shown} / {total} 字',
    '{count}  ·  {due} due today': '{count}  ·  今日待复习 {due} 字',
    'Clear word book': '清空生词本',
    'The word book is already empty.': '生词本中没有内容。',
    'Delete all {n} words from the word book?\nTheir flashcard progress and song records are removed too.':
        '确定删除生词本中的全部 {n} 个字吗？\n对应的卡片进度和歌曲错误记录也会一并删除。',
    'Clear pronunciation book': '清空发音易错字',
    'The pronunciation book is already empty.': '发音易错字中没有内容。',
    'Delete all {n} characters from the pronunciation book?\n'
    'Their flashcard progress is removed too. The dictation word book is not touched.':
        '确定删除全部 {n} 个发音易错字吗？\n对应的卡片进度也会一并删除，粤拼默写的生词本不受影响。',

    # flashcards
    'read the character or the whole phrase': '读出单字或整句',
    '← →: change card  ·  Enter: next card': '← →：切换卡片  ·  Enter：下一张',
    'Answer first, then you can listen to it and record it': '作答后可播放示范并录音',
    'Recording needs the speech models, which are not installed. Listen works without them':
        '录音评测需要语音模型，当前未安装；示范发音可正常使用',
    'Jyutping without tones  ·  Enter: check  ·  empty Enter: show answer  ·  ← →: change card':
        '输入不带声调的粤拼  ·  Enter：检查（未输入时显示答案）  ·  ← →：切换卡片',
    "Don't know": '显示答案',
    'Next': '下一张',
    'Card {n} / {total}': '第 {n} / {total} 张',
    'Wrong {n} times in songs  ·  level {level}': '歌曲中答错 {n} 次  ·  熟练度 {level}',
    'Missed {n}× this time': '本次答错 {n} 次',
    'Marked {n} of {total} times in songs  ·  level {level}': '歌曲中评测 {total} 次，标记 {n} 次  ·  熟练度 {level}',
    '(you typed {typed})': '（输入：{typed}）',
    'Answer: {answer}': '答案：{answer}',
    '✓ Sounds right  ·  Enter for next card': '✓ 声母、韵母正确  ·  Enter：下一张',
    '~ Lazy sound: heard {heard}, counted as right  ·  Enter for next card': '~ 懒音：听到 {heard}，按正确计  ·  Enter：下一张',
    '✗ {char} {jyutping}: heard {heard}  ·  Listen, then record it again':
        '✗ {char} {jyutping}：听到 {heard}  ·  请听示范后重新录音',
    '✗ {char} {jyutping}: not heard  ·  Listen, then record it again':
        '✗ {char} {jyutping}：未检测到  ·  请听示范后重新录音',
    'Your word book is empty': '生词本中没有内容',
    'Words you get wrong while practising songs show up here.': '练习歌曲时答错的字会自动收录到这里。',
    'No missed words here': '所选歌曲没有答错的字',
    'Pick another song, or review the whole word book.': '请选择其他歌曲，或复习整个生词本。',
    'No marked characters here': '没有被标记的字',
    'Characters marked on the Pronunciation page of a song show up here.': '发音练习中被标记的字会自动收录到这里。',
    'Nothing to review today 🎉': '今日没有待复习的字',
    'Next review: {when}': '下次复习：{when}',
    'Review all words anyway': '复习全部',
    'Review all characters anyway': '复习全部',
    'Session complete': '本轮复习完成',
    'Correct on the first try: {right} / {total}  ({percent})': '首次正确率：{percent}（{right} / {total}）',
    'Right on the first try: {right} / {total}  ({percent})': '首次正确率：{percent}（{right} / {total}）',
    'To review again: {words}': '需要再次复习：{words}',
    'Next round': '下一轮',
}

_current = 'en'


def system_language():
    """The first language set in macOS that the app has, else English."""
    try:
        preferred = subprocess.run(['defaults', 'read', '-g', 'AppleLanguages'],
                                   capture_output=True, text=True, timeout=5).stdout
    except (OSError, subprocess.TimeoutExpired):
        return 'en'
    for code in re.findall(r'\b([a-z]{2,3})(?:-\w+)*', preferred):      # "zh-Hans-CN" -> zh
        if code in ('en', 'zh', 'yue'):
            return 'en' if code == 'en' else 'zh'
    return 'en'


def use_language(name):
    global _current
    _current = name if name in LANGUAGES else system_language()


def current_language():
    return _current


def tr(text, **values):
    """text in the language of the interface, with the values put in."""
    if _current == 'zh':
        text = ZH.get(text, text)
    return text.format(**values) if values else text
