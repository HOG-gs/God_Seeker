# 祷文只写一处, 剧本和线索表都引用它, 改词时不会漏改。
# 必须定义在 CLUES 上面：同一文件里 define 按顺序执行。
# 创世神话三段（草案）, 全文见 docs/spec/08-world.md
# 二·过渡（外厅石壁）
define PRAYER_2 = "光落下，化作河流；光凝结，化作群山。\n万灵在光中醒来，各自领受长短不一的岁月。\n诸神立下誓约：守护它们，却不驱使它们。"
# 三·光影相生（封印门顶）
define PRAYER_3 = "唯有幽者不肯起誓，退回星空深处，等待光明疲倦的那一天。"
# 一·创世（洞穴口石壁）
define PRAYER_1 = "在万物之先，唯有深渊与沉默，没有光，也没有名字。\n有翼者自深处升起，背负着光，将它托向穹顶。\n光照到的地方，黑暗退去，世界第一次有了形状。"

# 丰收之歌（那首老歌）：第一章节庆上唱, 一段一页（story/village/festival.rpy）。
# 歌词是 Claude 的草稿, 待作者润色；全文见 Claude Docs「第一章：丰收节」。古调是 PRAYER_1、PRAYER_2 的文言版
define SONG_STORY = "很久很久以前，世上没有光，\n海不会唱歌，山也没模样。\n长翅膀的人从深处飞上来，\n背着一捧光，托到天顶上。"
define SONG_KNIGHT = "后来天黑了，光也要躲藏，\n最后一捧光，藏进海边的山岗。\n有位骑士跪下来，举剑对着光：\n“我守在这里，不睡也不忘。”"
define SONG_CHORUS = "骑士啊骑士，守光的骑士，\n石头做的门，铁打的心肠，\n等一个人回来，把光带回家乡。"
define SONG_ROUTE = "背对大海走，走进绿林中，\n找那棵弯腰的老树，它朝北边望；\n听见石头在唱歌，你就跟着唱，\n看见山的影子，低下头，别张望。"
define SONG_ANCIENT = "太初唯渊，唯默，无光，亦无名。\n有翼者自深处起，负光而升，托之于穹。\n光之所至，暗乃退却，世始有形。\n光落为河，光凝为山；万灵醒于光中，各受其年。\n诸神立誓：护之，而不役之。"
define SONG_END = "等到骑士醒来的那一夜，\n山会为来人，打开它的门。"

# 侧殿书桌上祭司的遗言
define PRIEST_LETTER = "我快要支撑不住了。不过，骑士大人已然安眠，门也保持了封禁，把钥匙带在身上。从今往后，我就守在外厅，履行我的职责，直到永恒。"
# 侧殿祭坛残页上的咒文（初光）, 石壁原文的简化版
define SPELL_DAWN = "有翼者负光而生，光芒所至，黑暗褪去。"

# 线索表：标题和笔记不直接点破真相（比如不说“圣徽”“祷文”）, 让玩家自己拼。
# 线索表：id -> 标题、伊斯平的笔记, 以及可选的 text（抄下来的原文, 日志里单独显示）。
define CLUES = {
    # ---------- 第一章：渔村 ----------
    # 节庆上唱完丰收之歌（festival.rpy）。待润色：
    "harvest_song": {
        "title": "那首老歌",
        "note": "从小唱到大的丰收之歌。今晚唱完最后一句，山里响了一声。大概是巧合吧。",
        "kind": "原文",
        "source": "丰收节",
        "text": "\n\n".join([SONG_STORY, SONG_KNIGHT, SONG_CHORUS, SONG_ROUTE, SONG_ANCIENT, SONG_CHORUS, SONG_END]),
    },
    # 节庆上的外乡人（先行者第一次露面, festival_after）。聊完就有；⑥在洞口认出手杖时并进「先行者」（还没做）
    # 笔记作者已润色
    "stranger": {
        "title": "外乡人",
        "note": "节庆上遇到的外乡人。能一字不差接上古调，说是在旧书上见过；管其他人叫‘同路人’。",
        "kind": "线索",
        "source": "丰收节",
    },
    # ---------- 山洞 ----------
    # 石碑
    "lightbearer_symbol": {
        "title": "驭光者？？",
        "note": "这个图案好像与一个被称为“驭光者”的东西有关。",
        "kind": "线索",
        "source": "洞口的石碑",
    },
    "pilgrim_shrine": {
        "title": "朝圣的祭坛",
        "note": "那块碑好像是祭坛的样子，大概是有人在这里祭祀过罢。",
        "kind": "线索",
        "source": "洞口的石碑",
    },
    # 石壁
    "prayer_first": {
        "title": "石壁上的文字",
        "note": "石壁上刻着一段工整的文字，开什么玩笑，搞这么复杂。",
        "note_ch1": "洞口的石壁上刻着丰收之歌的古调。一首渔村的儿歌，怎么会刻在这种地方？",
        "kind": "原文",
        "source": "洞穴口的石壁",
        "text": PRAYER_1,
    },
    "prayer_lightbearer": {
        "title": "与“驭光者”有关的文字",
        "note": "石壁上那段文字的开头，刻着和石碑上一样的光芒。看样子跟那个所谓的“驭光者”有关。",
        "kind": "推理",
        "source": "洞穴口的石壁",
    },
    # 多处可得：石壁刻痕（察觉天然 20）、篝火
    "forerunner": {
        "title": "先行者",
        "note": "有人比我先到这里，而且没过多久的样子。但我觉得这家伙不太聪明，至少我就不会将东西留在原地",
        # 从渔村一路过来时的笔记（⑥, 作者已定）
        "note_ch1": "那个外乡人到过这里，而且没过多久。他连手杖都丢下了，走得这么急做什么了？",
        "kind": "推理",
        "source": "洞穴口留下的痕迹",
    },
    # 洞顶俯瞰（察觉）。用途待设计
    "pilgrim_path": {
        "title": "石头上的路",
        "note": "从高处才看得出来：有一条奇怪的痕迹，从洞口经过石碑，一直通向深处。",
        "kind": "线索",
        "source": "洞顶",
    },
    # 外厅石壁的第二段
    "prayer_second": {
        "title": "外厅石壁上的文字",
        "note": "又是一段刻在石壁上的字，接得上洞口那段。",
        "kind": "原文",
        "source": "外厅的石壁",
        "text": PRAYER_2,
    },
    # 封印门顶的第三段
    "prayer_third": {
        "title": "门顶的字",
        "note": "那是刻在封印门顶上的一行字。读的时候，总觉得有什么在看着我。",
        "kind": "原文",
        "source": "封印门顶",
        "text": PRAYER_3,
    },
    # 外厅尸体的挂袋
    "pilgrim_notes": {
        "title": "残破的笔记",
        "note": "先行者在收集神殿里的文字和传说，说收齐了会有什么用。这里之后，他要去一个叫‘英雄遗产’的地方。",
        "kind": "原文",
        "source": "外厅尸体的挂袋",
        "text": "……驭光者之殿，第一处……石上的字，抄下了……\n……殿里的文字与传说，都要收齐。（后面被血洇开了）\n……下一处：英雄遗产……向北……（字迹模糊）",
    },
    # 外厅打赢残骨后
    "skeleton": {
        "title": "骷髅",
        "note": "虽然你对于传说中的亡灵了解并不多，但是你现在至少知道，不要靠近那些不动的骨头堆！",
        "kind": "线索",
        "source": "外厅的骨堆",
    },
    # 坍塌通道的断壁
    "dead_end": {
        "title": "断路",
        "note": "或许有人希望从这里离开，但此处无疑是条死路。",
        "kind": "线索",
        "source": "坍塌通道",
    },
    # 侧殿
    "priest_booklet": {
        "title": "祭司的册子",
        "note": "侧殿书桌上那本册子的最后一页。写下它的祭司说，要守在外厅，直到永恒。",
        "kind": "原文",
        "source": "侧殿的书桌",
        "text": PRIEST_LETTER,
    },
    "bier": {
        "title": "停灵的石台",
        "note": "侧殿中央的石台，长短正好躺下一个穿盔甲的人，四角刻着光芒。",
        "kind": "线索",
        "source": "侧殿的石台",
    },
    "altar_pages": {
        "title": "祭坛上的残页",
        "note": "别逗我了，这个祭司都成骨架了，所谓咒文不过是我经常编出来骗小孩的罢了。",
        "note_ch1": "别逗我了，这个祭司都成骨架了，所谓咒文不过是我经常编出来骗小孩的罢了。可这句子，和那首歌也太像了。",
        "kind": "原文",
        "source": "侧殿的祭坛",
        "text": SPELL_DAWN,
    },
    # 外厅推理问卷确认后
    "hall_deduction": {
        "title": "那个人的死",
        "note": "推理环节，我试着推断了那个人是怎么死的。",
        "note_ch1": "昨晚那个外乡人死在了外厅。我试着推断他是怎么死的。",
        "kind": "推理",
        "source": "外厅的尸体",
    },
    # 墓室（tomb.rpy）
    "empty_tomb": {
        "title": "空棺",
        "note": "墓室的石棺是空的，棺盖是从里面顶开的？人呢？",
        "kind": "线索",
        "source": "墓室的石棺",
    },
    "crown_order": {
        "title": "王冠纹章",
        "note": "这是王冠骑士的纹章，以前听诗人讲故事的时候提起过。",
        "kind": "传闻",
        "source": "听说过",
    },
    "knight_oath": {
        "title": "墓志铭",
        "note": "石棺上刻着他的名字和一句话。",
        "kind": "原文",
        "source": "墓室的石棺",
        "text": "史东。荣耀即是吾命。",
    },
    "solamnic_oath": {
        "title": "骑士的誓词",
        "note": "这是骑士的誓言，每一位骑士皆是如此。",
        "kind": "传闻",
        "source": "听说过",
    },
    # crown_order 和 solamnic_oath 都拿到时合成
    "knight_stone": {
        "title": "王冠骑士史东",
        "note": "这里葬着一位索兰尼亚的王冠骑士，史东。",
        "kind": "推理",
        "source": "墓室的石棺",
    },
    "empty_wall": {
        "title": "空着的铁钩",
        "note": "墓室墙上本该挂着他的头盔、盾和长剑，现在全空了。东西呢？",
        "kind": "线索",
        "source": "墓室的墙",
    },
    "scrape": {
        "title": "地上的划痕",
        "note": "一道划痕，很怪，或许可以顺着看看。",
        "kind": "线索",
        "source": "墓室的地面",
    },
    # 洞穴通道唱歌成功；有了它才能推开左边的墙, 进隐藏侧道（path.rpy）
    "left_echo": {
        "title": "左侧的回声",
        "note": "我美妙的歌声似虎在通道左侧拐了个弯，那面墙绝对有问题。",
        "kind": "线索",
        "source": "洞穴通道",
    },
    # ---------- 第二章：中心城 ----------
    # 酒馆重逢, 贝克林说起执剑祭（tavern.rpy）。待润色：
    "sword_festival": {
        "title": "执剑祭的比武",
        "note": "每年执剑祭有一场比武，谁赢了就能当场受封骑士，不管是不是贵族。报名要户籍，得去图书馆找典吏登记；武器甲胄自己准备。",
        "kind": "传闻",
        "source": "贝克林",
    },
}

# 追加笔记：别人听你讲了某条线索以后补充的说法, 显示在那条线索的正文下面。
# 线索 id → {谁说的 → 追加的文字}。记的是对方给的新信息, 不是伊斯平做了什么；
# 只写对方亲眼见过、亲耳听过的, 不让她解释自己不可能懂的规矩。
# 文字是 define：以后润色, 旧存档看到的也是新文字。待润色：
define NOTE_ADDS = {
    # 节庆上问过他的名字（festival_after 的外乡人追问）
    "stranger": {
        "name": "他说他叫维亚托。",
    },
    "forerunner": {
        # 节庆上问过他的名字：认出手杖、「外乡人」并进「先行者」时一起带过来（mouth_staff）
        "name": "他说他叫维亚托。",
        "becklin": "贝克林说：他在村里问过路。谢她的时候，管她叫‘同路人’。",
    },
    "crown_order": {
        "becklin": "贝克林在街上见过几个骑士，盾上画的都不是王冠。不过她也就见过那几个。",
    },
    "knight_oath": {
        "becklin": "贝克林说竞技场门口挂的旗子上，也写着这一句。",
    },
}

# 已经解锁的追加：[(线索 id, 谁说的), ...], 按拿到的先后排。进存档的只有 id, 文字去 NOTE_ADDS 查
default note_adds = []


init python:
    # 是不是从第一章渔村一路走过来的（山洞 Demo 直接开局时不是）。⑥山洞里的新反应都看它
    def from_village():
        return "village.morning" in visited

    # 线索笔记：从渔村过来的, 有 note_ch1 就用它（⑥, 作者已定）
    def clue_note(cid):
        entry = CLUES[cid]
        if from_village() and "note_ch1" in entry:
            return entry["note_ch1"]
        return entry["note"]

    def gain_clue(cid):
        if cid in clues:
            return
        clues.append(cid)
        play_sfx("clue.mp3")
        renpy.notify("获得线索：" + CLUES[cid]["title"])

    def has_clue(cid):
        return cid in clues

    # 给线索 cid 追加 who 的说法。写法照 gain_clue：防重复 → 记下来 → 提示
    def add_note(cid, who):
        if (cid, who) in note_adds:
            return
        note_adds.append((cid, who))
        # 还没有这条线索（比如挑的是“那个人的死”, 追加记在“先行者”上）：先悄悄记着,
        # 以后拿到这条线索时就能看到；现在不弹提示, 免得提示一条笔记本里没有的东西
        if has_clue(cid):
            play_sfx("clue.mp3")
            renpy.notify("笔记更新：" + CLUES[cid]["title"])

    
    