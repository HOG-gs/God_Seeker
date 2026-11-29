# 草药表：id -> 正名、俗名、认药 DC、卡片上的特征。写法仿照 ITEMS / CLUES。
# 数据照 Claude Docs「草药图鉴」的草药表抄的（2026-11-26 那版）：正名、DC、特征是规格里的, 俗名是占位, 待作者润色。
# 卡片上只写特征（看得见、闻得到、尝得出的）；自然被动检定过了才在卡片底下写出正名, 没过显示“？”。
#
# 字段：
#   title  正名（检定过了才显示）
#   folk   俗名（婆婆单子上、《草药通识》里对照用）
#   dc     认药 DC（自然被动）
#   look   卡片上的特征
#   red    罐子绑红绳（最高一层：毛地黄、颠茄、乌头）
#   risk   《草药通识》里写的危险和容易认错的草（规格“危险和认错”一栏；没有就不写）
define HERBS = {
    # 治伤
    "comfrey":    {"title": "紫草", "folk": "接骨草", "dc": 10, "look": "大叶粗糙扎手，一串下垂的紫色钟形花；根黑皮白芯，切开是黏的", "risk": "只能外用，常喝伤肝；叶子和毛地黄像"},
    "yarrow":     {"title": "蓍草", "folk": "止血草", "dc": 10, "look": "叶子细碎像羽毛，顶上一片平平的白色小花", "risk": "叶子和毒芹、苦艾像"},
    "plantain":   {"title": "车前草", "folk": "路边草", "dc": 8, "look": "贴地一圈宽叶，叶脉一道道平行，抽出细穗"},
    "calendula":  {"title": "金盏花", "folk": "黄菊头", "dc": 8, "look": "橙黄的菊花样花，花瓣粘手、有树脂味"},
    "sphagnum":   {"title": "泥炭藓", "folk": "吸水苔", "dc": 10, "look": "浅绿到淡红的软苔，一捏出一把水"},
    "stjohns":    {"title": "贯叶连翘", "folk": "仲夏草", "dc": 12, "look": "黄色五瓣花；叶子对着光看有透明小点；捏花苞手指变红", "risk": "用了之后容易晒伤"},
    # 嗓子、生病
    "licorice":   {"title": "甘草", "folk": "甜棍子", "dc": 8, "look": "切成段的干根，红褐皮，断面黄色一丝一丝，嚼着甜", "risk": "多了腻嗓子，常喝腿肿"},
    "sage":       {"title": "鼠尾草", "folk": "耗子耳朵", "dc": 10, "look": "灰绿的长圆叶，叶面细皱像绒布，揉了冲鼻药香", "risk": "放多了口干；和苦艾像"},
    "thyme":      {"title": "百里香", "folk": "山香", "dc": 12, "look": "细小的叶子，木质的细茎，辛香"},
    "mullein":    {"title": "毛蕊花", "folk": "羊毛蜡烛", "dc": 10, "look": "一人高的花茎，大叶子厚厚一层绒毛", "risk": "绒毛扎喉咙；叶子和毛地黄像"},
    "willow":     {"title": "白柳树皮", "folk": "柳皮", "dc": 8, "look": "灰色的皮卷，里面浅褐，嚼着苦涩", "risk": "多了伤胃"},
    "ginger":     {"title": "姜", "folk": "姜", "dc": 8, "look": "黄色的块茎，辛辣"},
    "mint":       {"title": "薄荷", "folk": "凉叶", "dc": 8, "look": "方形的茎，叶子对生，揉一下发凉"},
    # 安神
    "valerian":   {"title": "缬草", "folk": "臭根", "dc": 12, "look": "根有一股旧袜子味，开白色到淡粉色的小花簇", "risk": "白天喝了犯困"},
    "chamomile":  {"title": "洋甘菊", "folk": "苹果花", "dc": 10, "look": "白瓣黄心的小花，花心鼓成锥形、剖开是空心的，有苹果香", "risk": "和没香味的野甘菊像"},
    "mugwort":    {"title": "艾蒿", "folk": "艾", "dc": 8, "look": "叶子深裂，背面银白有毛，揉了有艾香"},
    # 毒
    "foxglove":   {"title": "毛地黄", "folk": "死人铃", "dc": 14, "red": True, "look": "第一年是一丛皱叶，背面毛茸茸；第二年抽出一串紫色钟形花", "risk": "恶心、呕吐、看东西有黄绿光晕、心跳乱，过量致死；和紫草、毛蕊花像"},
    "belladonna": {"title": "颠茄", "folk": "甜樱桃", "dc": 12, "red": True, "look": "黑亮的樱桃样浆果，底下托着五角轮叶；紫褐色钟形花", "risk": "口干、瞳孔放大、看不清近处、发热、胡言乱语；小孩吃几颗就会死"},
    "aconite":    {"title": "乌头", "folk": "狼头草", "dc": 14, "red": True, "look": "深紫色头盔形的花，叶子深裂像手掌", "risk": "摸了手都发麻；致命"},
    "hemlock":    {"title": "毒芹", "folk": "野胡萝卜精", "dc": 14, "look": "光滑的茎上有紫红斑点，伞状白花，揉了一股老鼠味", "risk": "剧毒；和野胡萝卜（茎有毛）、蓍草像"},
    "datura":     {"title": "曼陀罗", "folk": "鬼喇叭", "dc": 12, "look": "大白喇叭花，傍晚才开；果子满身尖刺；叶子揉了一股臭味", "risk": "全株有毒：口干、发热、看见不存在的东西，过量致死"},
    "wormwood":   {"title": "苦艾", "folk": "苦蒿", "dc": 10, "look": "银灰绿，叶子裂成一缕一缕像羽毛，苦得舌头发麻", "risk": "太苦不能喝；多了伤神经；和鼠尾草像"},
    # 海边
    "samphire":   {"title": "海蓬子", "folk": "盐草", "dc": 8, "look": "一节一节的肉质绿茎，像小珊瑚，咸"},
    "bladderwrack": {"title": "墨角藻", "folk": "泡泡草", "dc": 8, "look": "褐色海藻，叶片上一对对气泡"},
    # 林子和洞里
    "pine_resin": {"title": "松脂", "folk": "松油", "dc": 8, "look": "树皮里流出来的黏黄胶，干了是琥珀色小块"},
    "foxfire":    {"title": "狐火", "folk": "狐火", "dc": 12, "look": "白天看就是一块烂木头，到了暗处发出很淡的青绿光"},
    # 蜂蜜不是草药, 是底料：放在桌上, 不用认（不做检定）。茶的判定把它当一样东西（herb.rpy 的 tea_judge）
    "honey":      {"title": "蜂蜜", "folk": "蜜", "dc": 0, "look": "一小罐琥珀色的稠浆，粘手"},
}

# 婆婆的药架：4 列 × 6 行, 一行一层, 第一行是最高一层（绑红绳的在这层）。
# 规格：狐火、毒芹婆婆不存, 药架上是空罐子（书里照样有一页）, 所以不在这张表里；26 种去掉这两种正好 24 张。
# 最高一层第四个位置放了曼陀罗, 不绑红绳（作者 2026-11-28 定：照规格只有毛地黄、颠茄、乌头三样）
define HERB_SHELF = [
    "foxglove", "belladonna", "aconite", "datura",
    "comfrey", "yarrow", "plantain", "calendula",
    "sphagnum", "stjohns", "licorice", "sage",
    "thyme", "mullein", "willow", "ginger",
    "mint", "valerian", "chamomile", "mugwort",
    "wormwood", "samphire", "bladderwrack", "pine_resin",
]

# 桌上的东西：蜂蜜（底料）。界面里可以单独放在药架下面
define HERB_TABLE = ["honey"]

# 从药架上拿到手里的：草药 id -> 份数。配完（herb_task_brew 里）清空, 规格“剩下的全部放回去”
# 不放进 inventory：拿多拿少都只在小屋里用, 随身物品里不出现
default brew_hand = {}
# 配比时定下的：草药 id -> 这一锅用几份（不超过手上的）。火候里“放进锅里”就照这个放
default brew_plan = {}
# 火候走到了第几个阶段（1–7, 见 herb.rpy 的 POT_STAGES）
default brew_now = 1
# 认药的结果：草药 id -> 认没认出来。每张卡只掷一次（herb_roll_cards）, 以后再来药架也照这个显示
default herb_seen = {}
# 这一锅配比、火候的医药被动结果：开始配药时各掷一次。在取药和配比之间来回走不会重掷
default brew_remember = False
default brew_hints = False

# 《草药通识》：每种草一页, 药架上没有的狐火、毒芹也有（规格）。顺序照药架
define HERB_BOOK = HERB_SHELF + ["hemlock", "foxfire"]

# 配比、火候的医药被动难度（规格「草药图鉴」药茶小游戏②③）
define HERB_RATIO_DC = 12
define HERB_FIRE_DC = 12

init python:
    # 药架上每张卡各掷一次自然被动（暗骰 d20 + 调整值）, 结果存进 herb_seen。
    # 在剧本里（label herb_brew）调用：screen 每次重画都会执行代码, 在 screen 里掷就会一直重掷
    # 已经掷过的不再掷：认出来的就是认出来了, 没认出来的这次也不会再碰运气
    def herb_roll_cards():
        for hid in HERB_SHELF + HERB_TABLE:
            if hid not in herb_seen:
                herb_seen[hid] = herb_passive("nature", HERBS[hid]["dc"])

    # 这张卡认不认得出来：只读 herb_seen, 不掷骰（screen 里用）。蜂蜜 dc 是 0, 掷多少都认得
    def herb_known(hid):
        return herb_seen.get(hid, False)

    # 界面上怎么称呼这种草：认得出来写正名；认不出来写“？”加上特征的第一句, 免得把名字漏出去
    def herb_label(hid):
        if herb_known(hid):
            return HERBS[hid]["title"]
        first = HERBS[hid]["look"].split("，")[0].split("；")[0]
        return "？（" + first + "）"

    # 检定结果的小标签, 比如“[自然·成功]”。“[[”是 Ren'Py 文字里方括号的转义（单个“[”会被当成变量替换）
    def herb_check_label(skill, ok):
        name, color = SKILL_INFO[skill]
        if ok:
            return "{color=" + color + "}[[" + name + "·成功]{/color} "
        return "{color=#9a8f7e}[[" + name + "·失败]{/color} "

    # 火候：把配比定下的份数放进锅里, 记下是第几个阶段放的（一起尝 tea_judge 照这两个判定）
    def herb_put(hid):
        brew_pot[hid] = brew_plan[hid]
        brew_stage[hid] = brew_now
