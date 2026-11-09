# 道具表：id -> 名字、描述, 以及可选的 text（道具上写着的原文, 背包里单独显示）。写法仿照 CLUES。
# 道具可以堆叠：inventory 是 {道具 id: 数量} 的字典（state.rpy）, 数量变成 0 就把这一项删掉。
define ITEMS = {

    "bandage": {
        "title": "绷带",
        "desc": "一卷干净的亚麻布条, 能把伤口扎紧，让你能再坚持一会。",
    },
    "wood": {
        "title": "木材",
        "desc": "几根还算干燥的木柴, 也够生一小堆火了。",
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
