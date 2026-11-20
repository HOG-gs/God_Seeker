# 默契与想法：同伴的两个隐藏数值。规则见 docs/spec/02-systems.md 第 16 节。
#   默契 bond：只涨不跌, 悄悄涨, 玩家看不到也不弹提示。第二章起用在合奏加值、额外对话、第五章站不站你这边
#   想法 way：一个数轴, 先暗地记着；人物界面以后再定
#   她记住的话 said：关键回答记下答案 id, 以后引用“你以前说过……”。只有这时弹“某某记住了这一刻”（作者已定：第一章只有骑士梦）
# 用法：$ bond_up("becklin")；$ lean("becklin", 1)；$ remember("becklin", "night.knight", "good")

default bond = {"becklin": 0}

default way = {"becklin": 0}         # 正数偏自己的路，负数偏规矩
default said = {"becklin": {}}       # 字典套字典：{同伴: {场合: 答案 id}}
define WAY_LIMIT = 3
define COMPANION_NAMES = {
    "becklin": "贝克林",
}

init python:

    def bond_up(who, n=1):
        bond[who] = bond.get(who, 0) + n

    def lean(who, n):
        value = way.get(who, 0) + n
        way[who] = max(-WAY_LIMIT, min(WAY_LIMIT, value))

    def remember(who, key, answer):
        said.setdefault(who, {})[key] = answer
        renpy.notify(COMPANION_NAMES[who] + "记住了这一刻")
