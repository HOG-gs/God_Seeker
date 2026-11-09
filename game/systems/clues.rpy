# 祷文只写一处, 剧本和线索表都引用它, 改词时不会漏改。
# 必须定义在 CLUES 上面：同一文件里 define 按顺序执行。
# 创世神话其一（草案）, 全文见 docs/spec/08-world.md
define PRAYER_1 = "在万物之先，唯有深渊与沉默，没有光，也没有名字。\n有翼者自深处升起，背负着光，将它托向穹顶。\n光照到的地方，黑暗退去，世界第一次有了形状。"

# 线索表：标题和笔记不直接点破真相（比如不说“圣徽”“祷文”）, 让玩家自己拼。
# 线索表：id -> 标题、伊斯平的笔记, 以及可选的 text（抄下来的原文, 日志里单独显示）。
define CLUES = {
    # 石碑
    "lightbearer_symbol": {
        "title": "驭光者？？",
        "note": "这个图案好像与一个被称为“驭光者”的东西有关。",
    },
    "pilgrim_shrine": {
        "title": "朝圣的祭坛",
        "note": "那块碑好像是祭坛的样子，大概是有人在这里祭祀过罢。",
    },
    # 石壁
    "prayer_first": {
        "title": "石壁上的文字",
        "note": "石壁上刻着一段工整的文字，开什么玩笑，搞这么复杂。",
        "text": PRAYER_1,
    },
    "prayer_lightbearer": {
        "title": "与“驭光者”有关的文字",
        "note": "石壁上那段文字的开头，刻着和石碑上一样的光芒。看样子跟那个所谓的“驭光者”有关。",
    },
    # 多处可得：石壁刻痕（察觉天然 20）、篝火
    "forerunner": {
        "title": "先行者",
        "note": "有人比我先到这里，而且没过多久的样子。但我觉得这家伙不太聪明，至少我就不会将东西留在原地",
    },
    # 洞顶俯瞰（察觉）。用途待设计
    "pilgrim_path": {
        "title": "石头上的路",
        "note": "从高处才看得出来：有一条奇怪的痕迹，从洞口经过石碑，一直通向深处。",
    },
    # 洞穴通道唱歌成功；隐藏侧道节点 M3 再接
    "left_echo": {
        "title": "左侧的回声",
        "note": "我美妙的歌声似虎在通道左侧拐了个弯，那面墙绝对有问题。",
    },
}


init python:
    def gain_clue(cid):
        if cid in clues:
            return
        clues.append(cid)
        renpy.notify("获得线索：" + CLUES[cid]["title"])

    def has_clue(cid):
        return cid in clues
    
    