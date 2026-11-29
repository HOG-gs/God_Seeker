# 道具表：id -> 名字、描述, 以及可选的 text（道具上写着的原文, 背包里单独显示）。写法仿照 CLUES。
# 道具可以堆叠：inventory 是 {道具 id: 数量} 的字典（state.rpy）, 数量变成 0 就把这一项删掉。
define ITEMS = {
    # 开场就带着（mouth_intro）。侧殿学会初光时第一次发光, 之后是施法媒介
    "pendant": {
        "title": "白金吊坠",
        "desc": "一个白金吊坠，中心空洞，外环有一圈看不懂的刻痕。你小的时候，来了个弹琴的老头，他随手把这个送给了你。",
    },
    # 开局就穿戴着的装备（装备栏位见 systems/equipment.rpy）。不弹提示。待润色：
    "longsword": {
        "title": "长剑",
        "desc": "跟着你走了好几年的长剑，刃口有几处缺口，但还算趁手。",
    },
    "small_shield": {
        "title": "小圆盾",
        "desc": "一面绑在左臂上的小圆盾，挡不住大家伙，挡挡冷箭还行。",
    },
    "travel_armor": {
        "title": "旅行皮甲",
        "desc": "一身打了好几块补丁的皮甲，外面罩着斗篷。",
    },
    # 第一章节庆广场（festival.rpy）。待润色：
    # 烤鱼摊大婶塞给你的。还没有用途
    "grilled_fish": {
        "title": "烤鱼",
        "desc": "一串还冒着热气的烤鱼，大婶硬塞给你的。",
    },
    # 民兵的投斧摊，输赢都拿得到。用途：⑤丛林里引开母野猪（还没写）
    "smoked_fish": {
        "title": "熏鱼干",
        "desc": "一小包熏得硬邦邦的鱼干，味道冲得很，人和野兽都爱吃。",
    },
    # 第一章回家时从行囊里拿出来（festival.rpy）。以后放进装备的乐器栏（02-systems 第 15 节）。待润色：
    # 家里床底下的木箱子（festival 的 home_menu“四处看看”）。用途：③夜聊拿给贝克林看；⑤丛林岔路上的【已知】（还没写）
    # 描述是 Claude 的候选
    "treasure_map": {
        "title": "藏宝图",
        "desc": "九岁那年和贝克林照着歌画的。海、弯腰的老树、会唱歌的石头、山脚下的大叉。",
    },
    # 第一章下午的支线带出渔村的东西（sidequests.rpy）。描述待润色：
    "loaded_dice": {
        "title": "灌铅骰子",
        "desc": "一颗特别喜欢六的骰子。第二章城里的赌场用得上。",
    },
    "pearl": {
        "title": "珍珠",
        "desc": "半夜从码头礁石缝里掏出来的，两只螃蟹为它打了一架。",
    },
    "legendary_rod": {
        "title": "传奇鱼竿",
        "desc": "黑亮的老鱼竿，平时挂在村长家墙上。钓上鱼王的人能用一年。",
    },
    "lute": {
        "title": "鲁特琴",
        "desc": "跟着你走南闯北的鲁特琴，琴身上磕了好几处，音色倒是一点没变。",
    },

    # 婆婆的草药小屋（story/village/herb.rpy）。描述照第二十三节“物品说明”, 待润色
    "herb_note": {
        "title": "婆婆的单子",
        "desc": "一张油乎乎的单子，字歪歪扭扭，药名全是俗名。",
        "text": "甜棍子：一大把。耗子耳朵：一撮。蜜：最后。\n棍子先下冷水，耳朵等锅歇了再丢，蜜等不烫手。",
    },
    # 喝一份, 下一次表演检定优势（作者 2026-11-26 定；tea_drunk, systems/checks.rpy）。“使用道具”还没做, 先只在晚上上台前问一次
    "throat_tea": {
        "title": "润喉茶",
        "desc": "照婆婆的方子熬的。唱歌前喝一碗，嗓子会好受不少。",
    },
    # 放在背包里, 用自然认植物、用医药使用草药、用生存在野外找草药 +1（herb_passive / herb_tag / herb_check, systems/checks.rpy）
    "herb_book": {
        "title": "《草药通识》",
        "desc": "婆婆翻烂了的书。每页一种草，画着叶子和根，旁边用小字记着村里的叫法。",
    },
    "herb_recipes": {
        "title": "两张方子",
        "desc": "婆婆手写的两张方子：润喉茶，接骨草膏。",
        "text": "润喉茶：甜棍子两份，耗子耳朵一份，蜜。\n接骨草膏：接骨草泡油，加蜂蜡熬成膏。",
    },

    "bandage": {
        "title": "绷带",
        "desc": "一卷干净的亚麻布条，勉强用用。",
    },
    # 荆棘堡地窖, 民兵的箱子里（afternoon.rpy 的 keep_cellar）。治伤一级（recover_injury）；“使用道具”还没做, 先只能拿到。【待润色】
    "salve": {
        "title": "药膏",
        "desc": "一小罐黑乎乎的药膏，民兵备着治跌打刀伤的。闻着像烂海草。",
    },
    # 荆棘堡地窖深处的旧油窖。一份 = 一次：丛林吓退母野猪、山洞里不花木材点火把（作者 2026-11-24：像巨魔尿一样能用几次）。
    # 以后冲突框架、能出示物品的事件也能用（刺鼻）。【待润色】
    "lamp_oil": {
        "title": "陈年灯油",
        "desc": "一只封着口的陶罐，里面的灯油不知道放了多少年。一开盖，味道冲得人直往后仰。",
    },
    "wood": {
        "title": "木材",
        "desc": "几根还算干燥的木柴，差不多也够了。",
    },
    # 篝火休息时吃一份, 才能治伤、缓解力竭、回环位（mouth.rpy 的添柴休息）
    "rations": {
        "title": "干粮",
        "desc": "硬得能当石头使的面饼和几条肉干。别人的，但现在是你的了。",
    },
    # 先行者的包裹里。还没有用途
    "coins": {
        "title": "通用钱币",
        "desc": "去哪都需要它！越多越好！",
    },
    # 篝火旁拔出来的手杖。用途：撬开封印门（seal.rpy）
    "pilgrim_staff": {
        "title": "手杖",
        "desc": "一根被磨得发亮的手杖，杖头缠着褪色的布条，看样子不是为了打斗而设计，而是专门为了僧侣和朝圣者设计的手杖。",
    },
    # 外厅尸体腰间。还没有用途
    "dagger": {
        "title": "匕首",
        "desc": "一把旧匕首，连着皮鞘。刃口保养得不错，可惜再也没有出鞘的机会了。",
    },
    # 残骨身上的钥匙。用途：打开封印门（seal.rpy）
    "bone_key": {
        "title": "钥匙",
        "desc": "一把从碎骨里捡出来的旧钥匙，沉甸甸的，齿口磨得很圆。",
    },
    # 墓室供龛的陪葬品（tomb.rpy）。还没有用途, 正篇里当第一桶金
    "silver_chalice": {
        "title": "银圣杯",
        "desc": "一只发黑的银杯，杯沿镶着几颗小宝石。擦一擦应该还能卖个好价钱。但是这可是古代的宝贝！",
    },
    "ancient_gold": {
        "title": "古金币",
        "desc": "金子就是金子啊，造型什么的没关系！",
    },
    "crown_ring": {
        "title": "王冠金戒指",
        "desc": "一枚刻着王冠的金戒指，内圈磨得很光滑。小心，不要随便把戒指戴在手上！",
    },
    # 史东的裹尸布：和巨剑一起拿到（inner.rpy 击倒、安息两种结局）。用途：第二章进城时巨剑裹在里面（平民在城里不准佩长剑）
    # 待润色：
    "shroud": {
        "title": "裹尸布",
        "desc": "一块厚实的亚麻布，边上绣着一圈褪色的王冠。史东的巨剑就裹在里面。",
    },
    # 史东的巨剑：安息结局他交给你, 击倒结局你可以从地上拿。还没有用途
    "stone_greatsword": {
        "title": "史东的家传巨剑",
        "desc": "一柄沉重的巨剑，剑格上刻着的纹章已经看不清。黑暗褪去以后，剑身干净得像新的一样。传说中，此剑的剑刃永远不会磨损。",
    },
    "old_coins": {
    "title": "古旧的钱币",
    "desc": "这种明显现今已经用不了的货币，有谁会在意还有几个呢？",
    },
}


# 拿到时放硬币声的道具（钱和陪葬品）；其他道具放布袋声
define COIN_ITEMS = {"old_coins", "coins", "ancient_gold", "silver_chalice", "crown_ring"}

init python:
    # 拿到道具的声音：里面有一样是钱或陪葬品就放硬币声, 否则放布袋声
    def item_sfx(iids):
        for iid in iids:
            if iid in COIN_ITEMS:
                return "coins.mp3"
        return "item.mp3"

    def gain_item(iid, count=1):
        inventory[iid] = inventory.get(iid, 0) + count
        store.bag_unlocked = True
        play_sfx(item_sfx([iid]))
        renpy.notify("获得了：" + ITEMS[iid]["title"] + " ×" + str(count))

    # 一次拿到好几样：只弹一条提示, 不然后一条会盖掉前一条。
    # 用法：gain_items({"bandage": 1, "rations": 2})
    def gain_items(items):
        names = []
        for iid, count in items.items():
            inventory[iid] = inventory.get(iid, 0) + count
            names.append(ITEMS[iid]["title"] + " ×" + str(count))
        store.bag_unlocked = True
        play_sfx(item_sfx(items))
        renpy.notify("获得了：" + "、".join(names))

    # count 是“至少要有几个”, 比如生火要两份木材就写 has_item("wood", 2)
    def has_item(iid, count=1):
        return inventory.get(iid, 0) >= count

    # 不够就什么也不做, 返回 False；用之前通常先 has_item 判断过
    def lose_item(iid, count=1):
        if not has_item(iid, count):
            return False
        inventory[iid] -= count
        if inventory[iid] == 0:
            del inventory[iid]
        renpy.notify("失去了：" + ITEMS[iid]["title"] + " ×" + str(count))
        return True
