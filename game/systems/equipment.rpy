# 装备：六个栏位, 战斗数值（AC、伤害、攻击、防御）都从穿戴的装备算出来。规格见 docs/spec/02-systems.md 第 15 节。
#
# 写法：道具的名字和描述还在 ITEMS（items.rpy）；能装备的道具在下面的 EQUIP_INFO 里多记一份“装在哪、有什么数值”。
# 装着的东西也留在随身物品里（背包里看得到）, equipped 只记“哪一栏装的是哪个”。
# 用 FastAPI 打比方：ITEMS / EQUIP_INFO 是 schema 和配置, equipped 是存档里的状态, player_ac() 这些是算出来的值（computed property）。

# 栏位：id -> 中文名（以后装备界面用）
define EQUIP_SLOTS = {
    "weapon":     "武器",
    "offhand":    "副手",
    "wear":       "穿着",
    "instrument": "乐器",
    "trinket":    "饰品",
    "focus":      "魔法触媒",
}

# 能装备的道具：道具 id -> slot 装在哪一栏, 以及这一栏用得到的数值。数值是占位, 试玩再调
#   武器：weapon_type 武器种类（看熟不熟练）、hands 单手 / 双手、damage 伤害骰（不含力量, 力量另加）、
#         ability 用哪项属性、guard 熟练时“防御”这回合加多少 AC
#   副手 / 穿着：ac 加多少 AC
#   乐器：表演检定再加一次熟练加值（作者已定）
#   魔法触媒：吊坠, 侧殿学会初光以后才起作用
define EQUIP_INFO = {
    "longsword":        {"slot": "weapon", "weapon_type": "longsword", "hands": 1, "damage": (1, 8, 0), "ability": "Str", "guard": 2},
    "dagger":           {"slot": "weapon", "weapon_type": "simple", "hands": 1, "damage": (1, 4, 0), "ability": "Str", "guard": 1},
    # 巨剑：双手, 装上就不能拿盾；伊斯平一开始不熟练（作者已定）, 不熟练就不加熟练、不能防御
    "stone_greatsword": {"slot": "weapon", "weapon_type": "greatsword", "hands": 2, "damage": (2, 6, 0), "ability": "Str", "guard": 3},
    "small_shield":     {"slot": "offhand", "ac": 1},
    "travel_armor":     {"slot": "wear", "ac": 4},
    "lute":             {"slot": "instrument"},
    "pendant":          {"slot": "focus"},
}

# 没穿甲时的 AC：10 + 敏捷调整值（5e）
define BASE_AC = 10

# 开局穿戴：长剑、小圆盾、旅行皮甲, 总 AC = 10 + 0（敏捷 10）+ 4 + 1 = 15, 和原来写死的一样
default equipped = {
    "weapon": "longsword",
    "offhand": "small_shield",
    "wear": "travel_armor",
    "instrument": None,
    "trinket": None,
    "focus": "pendant",
}

# 熟练的武器种类（作者已定：熟练才加熟练加值、才能防御）。吟游诗人：简易武器、长剑、短剑、刺剑
# 候选：第二章在校场跟贝克林练剑, 学会巨剑（weapon_profs.add("greatsword")）
default weapon_profs = {"simple", "longsword", "shortsword", "rapier"}

init python:
    # 这一栏装的道具的数值表；没装就是空字典
    def equip_info(slot):
        iid = equipped.get(slot)
        return EQUIP_INFO.get(iid, {}) if iid else {}

    # 装上一件：放进它该去的栏位。双手武器会把副手空出来。返回 False 表示这件不能装备
    def equip(iid):
        info = EQUIP_INFO.get(iid)
        if info is None:
            return False
        slot = info["slot"]
        equipped[slot] = iid
        if slot == "weapon" and info.get("hands") == 2:
            equipped["offhand"] = None
        return True

    # 卸下一栏
    def unequip(slot):
        equipped[slot] = None

    # 手上的武器熟不熟练
    def weapon_proficient():
        return equip_info("weapon").get("weapon_type") in weapon_profs

    # AC = 10 + 敏捷调整值 + 穿着 + 副手
    def player_ac():
        return BASE_AC + ability_mod("Dex") + equip_info("wear").get("ac", 0) + equip_info("offhand").get("ac", 0)

    # 伤害骰：武器的骰子, 固定加值里加上属性调整值（长剑 1d8 + 力量 2, 和原来写死的 (1, 8, 2) 一样）
    def player_damage():
        info = equip_info("weapon")
        count, sides, bonus = info.get("damage", (1, 4, 0))   # 空手：1d4
        return (count, sides, bonus + ability_mod(info.get("ability", "Str")))

    # 能不能“防御”：要熟练手上的武器（作者已定）
    def can_guard():
        return weapon_proficient()

    # “防御”这回合加多少 AC：看武器（单手配盾 +2, 巨剑 +3）
    def guard_bonus():
        return equip_info("weapon").get("guard", 0)

    # 有没有带着乐器（表演检定再加一次熟练）
    def has_instrument():
        return equipped.get("instrument") is not None
