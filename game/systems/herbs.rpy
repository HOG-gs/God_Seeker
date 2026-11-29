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
define HERBS = {
    # 治伤
    "comfrey":    {"title": "紫草", "folk": "接骨草", "dc": 10, "look": "大叶粗糙扎手，一串下垂的紫色钟形花；根黑皮白芯，切开是黏的"},
    "yarrow":     {"title": "蓍草", "folk": "止血草", "dc": 10, "look": "叶子细碎像羽毛，顶上一片平平的白色小花"},
    "plantain":   {"title": "车前草", "folk": "路边草", "dc": 8, "look": "贴地一圈宽叶，叶脉一道道平行，抽出细穗"},
    "calendula":  {"title": "金盏花", "folk": "黄菊头", "dc": 8, "look": "橙黄的菊花样花，花瓣粘手、有树脂味"},
    "sphagnum":   {"title": "泥炭藓", "folk": "吸水苔", "dc": 10, "look": "浅绿到淡红的软苔，一捏出一把水"},
    "stjohns":    {"title": "贯叶连翘", "folk": "仲夏草", "dc": 12, "look": "黄色五瓣花；叶子对着光看有透明小点；捏花苞手指变红"},
    # 嗓子、生病
    "licorice":   {"title": "甘草", "folk": "甜棍子", "dc": 8, "look": "切成段的干根，红褐皮，断面黄色一丝一丝，嚼着甜"},
    "sage":       {"title": "鼠尾草", "folk": "耗子耳朵", "dc": 10, "look": "灰绿的长圆叶，叶面细皱像绒布，揉了冲鼻药香"},
    "thyme":      {"title": "百里香", "folk": "山香", "dc": 12, "look": "细小的叶子，木质的细茎，辛香"},
    "mullein":    {"title": "毛蕊花", "folk": "羊毛蜡烛", "dc": 10, "look": "一人高的花茎，大叶子厚厚一层绒毛"},
    "willow":     {"title": "白柳树皮", "folk": "柳皮", "dc": 8, "look": "灰色的皮卷，里面浅褐，嚼着苦涩"},
    "ginger":     {"title": "姜", "folk": "姜", "dc": 8, "look": "黄色的块茎，辛辣"},
    "mint":       {"title": "薄荷", "folk": "凉叶", "dc": 8, "look": "方形的茎，叶子对生，揉一下发凉"},
    # 安神
    "valerian":   {"title": "缬草", "folk": "臭根", "dc": 12, "look": "根有一股旧袜子味，开白色到淡粉色的小花簇"},
    "chamomile":  {"title": "洋甘菊", "folk": "苹果花", "dc": 10, "look": "白瓣黄心的小花，花心鼓成锥形、剖开是空心的，有苹果香"},
    "mugwort":    {"title": "艾蒿", "folk": "艾", "dc": 8, "look": "叶子深裂，背面银白有毛，揉了有艾香"},
    # 毒
    "foxglove":   {"title": "毛地黄", "folk": "死人铃", "dc": 14, "red": True, "look": "第一年是一丛皱叶，背面毛茸茸；第二年抽出一串紫色钟形花"},
    "belladonna": {"title": "颠茄", "folk": "甜樱桃", "dc": 12, "red": True, "look": "黑亮的樱桃样浆果，底下托着五角轮叶；紫褐色钟形花"},
    "aconite":    {"title": "乌头", "folk": "狼头草", "dc": 14, "red": True, "look": "深紫色头盔形的花，叶子深裂像手掌"},
    "hemlock":    {"title": "毒芹", "folk": "野胡萝卜精", "dc": 14, "look": "光滑的茎上有紫红斑点，伞状白花，揉了一股老鼠味"},
    "datura":     {"title": "曼陀罗", "folk": "鬼喇叭", "dc": 12, "look": "大白喇叭花，傍晚才开；果子满身尖刺；叶子揉了一股臭味"},
    "wormwood":   {"title": "苦艾", "folk": "苦蒿", "dc": 10, "look": "银灰绿，叶子裂成一缕一缕像羽毛，苦得舌头发麻"},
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
# 待定：最高一层第四个位置放了曼陀罗, 它也有毒, 要不要也绑红绳？规格只写了毛地黄、颠茄、乌头三样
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

init python:
    # 这张卡认不认得出来：自然被动检定（被动是 10 + 调整值, 不掷骰, 同一张卡每次结果都一样）
    # 蜂蜜 dc 是 0, 永远认得
    def herb_known(hid):
        return herb_passive("nature", HERBS[hid]["dc"])
