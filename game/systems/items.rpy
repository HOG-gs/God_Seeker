# 道具表：id -> 名字、描述, 以及可选的 text（道具上写着的原文, 背包里单独显示）。写法仿照 CLUES。
# 道具可以堆叠：inventory 是 {道具 id: 数量} 的字典（state.rpy）, 数量变成 0 就把这一项删掉。
define ITEMS = {

    "bandage": {
        "title": "绷带",
        "desc": "一卷干净的亚麻布条，勉强用用。",
    },
    "wood": {
        "title": "木材",
        "desc": "几根还算干燥的木柴，差不多也够了。",
    },
    # 还没有用途, 先占位
    "rations": {
        "title": "干粮",
        "desc": "硬得能当石头使的面饼和几条肉干。别人的，但现在是你的了。",
    },
    # 还没有用途, 先占位
    "coins": {
        "title": "通用钱币",
        "desc": "去哪都需要它！越多越好！",
    },
    # 还没有用途, 先占位。
    "pilgrim_staff": {
        "title": "手杖",
        "desc": "一根被磨得发亮的手杖，杖头缠着褪色的布条，看样子不是为了打斗而设计，而是专门为了僧侣和朝圣者设计的手杖。",
    },
    # 外厅尸体腰间。先占位, 还没有用途。
    "dagger": {
        "title": "匕首",
        "desc": "一把旧匕首，连着皮鞘。刃口保养得不错，可惜再也没有出鞘的机会了。",
    },
    # 残骨身上的钥匙。用途：封印门（M3）
    "bone_key": {
        "title": "钥匙",
        "desc": "一把从碎骨里捡出来的旧钥匙，沉甸甸的，齿口磨得很圆。",
    },
    "old_coins": {
    "title": "古旧的钱币",
    "desc": "这种明显现今已经用不了的货币，有谁会在意还有几个呢？",
    },
}


init python:
    def gain_item(iid, count=1):
        inventory[iid] = inventory.get(iid, 0) + count
        store.bag_unlocked = True
        renpy.notify("获得了：" + ITEMS[iid]["title"] + " ×" + str(count))

    # 一次拿到好几样：只弹一条提示, 不然后一条会盖掉前一条。
    # 用法：gain_items({"bandage": 1, "rations": 2})
    def gain_items(items):
        names = []
        for iid, count in items.items():
            inventory[iid] = inventory.get(iid, 0) + count
            names.append(ITEMS[iid]["title"] + " ×" + str(count))
        store.bag_unlocked = True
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
