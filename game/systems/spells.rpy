# 神术：规则见规格“神术：初光”（docs/spec/02-systems.md）。
# 法术表：id -> 名字（name 用在通知和规则里, title 用在法术书）、分类 school、说明 desc、用法 rules、咒文原文 text, 以及几种伤害骰。骰子写法和装备的伤害骰一样（systems/equipment.rpy）：(个数, 面数, 固定加值)。
#   damage 普通伤害；undead_damage 对亡灵额外的伤害；
#   chant_ 开头的两项是这回合咏唱过以后用的。
define SPELLS = {
    "dawn": {
        "name": "初光",
        "title": "初光",
        "school": "神术",
        "desc": "传说中驭光者的第一道光。",
        "rules": "1 个环位。光先聚在剑尖，到你下个回合开头释放。\n似乎施法前咏唱，会增强法术的强度？",
        "text": SPELL_DAWN,
        "level": 1,
        "damage": (1, 8, 0),
        "undead_damage": (1, 6, 0),
        "chant_damage": (1, 12, 0),
        "chant_undead_damage": (2, 6, 0),
    },
}
# 环位上限。现在只有 1 环, 吃了干粮的休息恢复 1 个（systems/rest.rpy）
define SPELL_SLOTS_MAX = 2

init python:
    # 比对咒文时不算数的字符：半角和全角空格、换行, 以及中英文标点
    SPELL_IGNORE = " 　\n，。、！？；：“”‘’…—,.!?;:'\"-"

    # 去掉空格和标点, 只留下字本身。玩家打“有翼者负光而生 光芒所至”也能和原文对上
    # 用法：normalize(玩家输入) == normalize(SPELL_DAWN)
    def normalize(s):
        return "".join(c for c in s if c not in SPELL_IGNORE)

    # 学会一个法术：记下来, 环位补满, 弹通知。第一次学会时法术书分页才出现, 通知里一起说
    def learn_spell(sid):
        first = not known_spells
        known_spells.add(sid)
        store.spell_slots = SPELL_SLOTS_MAX
        message = "学会了法术：" + SPELLS[sid]["name"]
        if first:
            message += "\n法术书已解锁"
        play_sfx("spell_learn.mp3")
        renpy.notify(message)
