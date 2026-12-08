define ABILITIES = {"Str": 14, "Dex":10, "Con":12, "Int": 15, "Wis":10, "Cha": 16} #伊斯平作为一名初出茅庐的吟游诗人, 这是他的基础能力

#Str: 身体的力量 Dex: 对于身体的掌控力, 敏捷 Con: 耐力与健康, 体质 Int: 逻辑推理和学习能力, 智力 Wis: 对于世界的了解, 经历, Cha: 表演, 社交, 魅力。
#前三项属性为身体能力, 后三项属性为精神能力。

# 力竭（5e 2024 简化）：每级所有检定 -2, 最多 3 级, 篝火短休去掉 1 级
define EXHAUSTION_PENALTY = 2
define EXHAUSTION_MAX = 3

# 熟练加值：5e 1–4 级为 +2
define PROFICIENCY = 2

# 5e 的 18 项技能：技能 id -> (所属属性, 是否熟练)
# 伊斯平熟练：运动、巧手、表演、奥秘
define SKILLS = {
    # 力量
    "athletics":       ("Str", True),    # 运动
    # 敏捷
    "acrobatics":      ("Dex", False),   # 特技
    "sleight_of_hand": ("Dex", True),    # 巧手
    "stealth":         ("Dex", False),   # 隐匿
    # 智力
    "arcana":          ("Int", True),    # 奥秘
    "history":         ("Int", False),   # 历史
    "investigation":   ("Int", False),   # 调查
    "nature":          ("Int", False),   # 自然
    "religion":        ("Int", False),   # 宗教
    # 感知
    "animal_handling": ("Wis", False),   # 驯兽
    "insight":         ("Wis", False),   # 洞悉
    "medicine":        ("Wis", False),   # 医药
    "perception":      ("Wis", False),   # 察觉
    "survival":        ("Wis", False),   # 求生
    # 魅力
    "deception":       ("Cha", False),   # 欺瞒
    "intimidation":    ("Cha", False),   # 威吓
    "performance":     ("Cha", True),    # 表演
    "persuasion":      ("Cha", True),   # 说服
}

# 检定选项显示用：技能 id -> (中文名, 颜色)；顺序和 SKILLS 一致
define SKILL_INFO = {
    # 力量
    "athletics":       ('运动', '#d9604a'),   # 红
    # 敏捷
    "acrobatics":      ('特技', '#e08a3c'),   # 橙
    "sleight_of_hand": ('巧手', '#c9b458'),   # 黄绿
    "stealth":         ('隐匿', '#7a7f99'),   # 灰蓝
    # 智力
    "arcana":          ('奥秘', '#a87fe0'),   # 紫
    "history":         ('历史', '#b58a5a'),   # 铜棕
    "investigation":   ('调查', '#5a8fd9'),   # 蓝
    "nature":          ('自然', '#6fae4f'),   # 草绿
    "religion":        ('宗教', '#d4a53c'),   # 金
    # 感知
    "animal_handling": ('驯兽', '#a8835c'),   # 皮革棕
    "insight":         ('洞悉', '#4fb8c9'),   # 青
    "medicine":        ('医药', '#8fd0a0'),   # 薄荷绿
    "perception":      ('察觉', '#5fb3a0'),   # 青绿
    "survival":        ('求生', '#8a9a5b'),   # 橄榄
    # 魅力
    "deception":       ('欺瞒', '#9a6fb0'),   # 暗紫
    "intimidation":    ('威吓', '#b8423a'),   # 暗红
    "performance":     ('表演', '#e07fa8'),   # 粉
    "persuasion":      ('说服', '#e0a07f'),   # 杏
    # 不是技能：战斗里的攻击检定。属性和熟不熟练看手上的武器（skill_mod, systems/equipment.rpy）
    "attack":          ('攻击', '#d9604a'),
}

# 游历（开局夜聊里四选一, night.rpy）：选了哪个就多两项技能熟练（作者已定, 06-idea-pool）。
# “会注意到”的东西（多一句描写、多一条不用检定的路）写在各个场景里, 用 origin == "scribe" 这样判断
define ORIGIN_SKILLS = {
    "pilgrim": ("religion", "medicine"),        # 朝圣：宗教、医药
    "scribe":  ("history", "investigation"),    # 抄书：历史、调查
    "wilds":   ("survival", "perception"),      # 山野：求生、察觉
    "street":  ("deception", "stealth"),        # 市井：欺瞒、隐匿
}
default origin = None   # 还没选（山洞 Demo 直接开局时也是 None）

# 婆婆的草药小屋（story/village/herb.rpy）
default tea_drunk = False   # 喝了润喉茶, 下一次表演检定优势（作者 2026-11-26 定）, 用掉就关
default herb_task = False   # 正在做跟草药有关的检定：《草药通识》+1 只在这时算
define HERB_BOOK_SKILLS = ("nature", "medicine", "survival")

# 检定结果提示：roll_check 的结果 id -> (显示文字, 颜色)
define ROLL_INFO = {
    "success":         ('成功', '#e8c170'),     # 淡金
    "cost":            ('勉强成功', '#c08a4a'), # 暗橙
    "fail":            ('失败', '#8a7a7a'),     # 灰
    "crit":            ('大成功！', '#ffd76a'), # 亮金：天然 20 且成功
}

init python:
    def ability_mod(ability):
        # 5e 换算：属性值 -> 调整值, // 向下取整, 所以 9 得 -1
        return (ABILITIES[ability] - 10) // 2

    def skill_mod(skill):
        if skill == "attack":
            # 攻击：用武器的属性；熟练这种武器才加熟练（作者已定）
            ability = equip_info("weapon").get("ability", "Str")
            proficient = weapon_proficient()
        else:
            ability, proficient = SKILLS[skill]
            # 游历给的两项熟练
            if skill in ORIGIN_SKILLS.get(origin, ()):
                proficient = True
        mod = ability_mod(ability)
        if proficient:
            mod += PROFICIENCY
        # 带着乐器：表演再加一次熟练加值（作者已定）
        if skill == "performance" and has_instrument():
            mod += PROFICIENCY
        # 力竭：每级所有检定 -2（预感、被动检定、战斗里的检定都算）
        mod -= EXHAUSTION_PENALTY * exhaustion
        # 大树下供奉过：所有检定 +1, 直到下次睡觉（作者已定，2026-11-22；story/village/afternoon.rpy）
        if blessed:
            mod += 1
        # 《草药通识》：只在跟草药有关的检定里 +1（herb_passive / herb_tag / herb_check 打开 herb_task）
        if herb_task and skill in HERB_BOOK_SKILLS and has_item("herb_book"):
            mod += 1
        return mod

    # 身上带着的优势：喝了润喉茶, 下一次表演检定优势（do_check 掷完就用掉, check_tag 预览也算上）
    def buff_adv(skill):
        return skill == "performance" and tea_drunk

    # 跟草药有关的被动检定和选项标签：《草药通识》在背包里就 +1
    def herb_passive(skill, dc):
        store.herb_task = True
        ok = passive_check(skill, dc)
        store.herb_task = False
        return ok

    def herb_tag(skill, dc):
        store.herb_task = True
        tag = check_tag(skill, dc)
        store.herb_task = False
        return tag

    # 力竭 +n 级, 最多 EXHAUSTION_MAX 级。去掉力竭见篝火短休（systems/rest.rpy）
    def gain_exhaustion(n=1):
        store.exhaustion = min(exhaustion + n, EXHAUSTION_MAX)
        renpy.notify("获得一层力竭")

    def roll_check(skill, dc, adv=False, dis=False):
        die_1 = renpy.random.randint(1, 20)
        die_2 = renpy.random.randint(1, 20)

        if(adv and adv != dis):
            if(die_2 > die_1):
                die_1 = die_2
        if(dis and adv != dis):
            if(die_2 < die_1):
                die_1 = die_2
        
        total = die_1 + skill_mod(skill)

        diff = total - dc
        
        if(diff >= 0):
            result = "success"
        elif(diff >= -4):
            result = "cost"
        else:
            result = "fail"
        
        return {"result": result, "natural": die_1, "total": total}

    def success_chance(skill, dc, adv=False, dis=False):
        mod = skill_mod(skill)
        count = 0
        for d in range(1, 21):
            if(d + mod >= dc):
                count+=1
            
        p = count/20

        if(adv and adv != dis):
            p = 1 - (1 - p) ** 2
        elif(dis and adv != dis):
            p = p ** 2
        
        return p

    def risk_label(skill, dc, adv=False, dis=False):

        p = success_chance(skill, dc, adv, dis)

        # 从高往低判断, 每档只写下限；正好落在边界上的归高的那档
        if(p >= 0.85):
            return "一片明朗"
        elif(p >= 0.60):
            return "大致明朗"
        elif(p >= 0.35):
            return "明暗参半"
        elif(p >= 0.10):
            return "晦暗难辨"
        else:
            return "几近漆黑"
    
    # sight：这次要不要用眼睛, 含义见 systems/light.rpy
    # 被动检定：暗骰, d20 + 调整值对比难度, 玩家看不到骰子（作者已定 2026-11-28；原来是不掷骰的 10 + 调整值）
    # 要用眼睛又在黑暗里时劣势：掷两次取低的
    # 每调用一次就掷一次：不要在 screen 里直接调用（画面每次重画都会重掷）, 先在剧本里掷好存起来再给 screen 用
    def passive_check(skill, dc, sight=None):
        roll = renpy.random.randint(1, 20)
        if dark_penalty(skill, sight):
            roll = min(roll, renpy.random.randint(1, 20))
        return roll + skill_mod(skill) >= dc

    def check_tag(skill, dc, sight=None, adv=False, dis=False):
        name, color = SKILL_INFO[skill]
        name_part = "{color=" + color + "}" + name + "{/color}"
        # 预感关着（神还没在看你）：只显示技能名, 不显示成功率（规格 02-systems“预感的来源”）
        if not divine_sight:
            return "{image=gui/icons/dice.png}" + "[" + name_part + "]"
        risk = risk_label(skill, dc, adv=adv or buff_adv(skill), dis=dis or dark_penalty(skill, sight))
        risk_part = "{color=" + '#e8c170' + "}" + risk + "{/color}"
        return "{image=gui/icons/dice.png}" + "[" + name_part + "·" + risk_part + "]"

    # 语气标签：放在对话选项前面, 长得像检定框但不掷骰, 只说你用什么态度开口（作者 2026-12-06, 先用在埃尔多）。
    # 用法同 check_tag：menu 前先 $ m_kind = mood_tag("kind"), 选项里写 "[m_kind] “……”"
    # 名字和颜色都是 Claude 先填的占位,【待作者定】
    def mood_tag(mood):
        name, color = MOOD_INFO[mood]
        return "[" + "{color=" + color + "}" + name + "{/color}" + "]"

define MOOD_INFO = {
    "kind":    ("友善", "#9fc28a"),
    "joke":    ("打趣", "#e8c170"),
    "anxious": ("着急", "#e0a060"),
    "trade":   ("狡黠", "#b39ddb"),
    "stern":   ("质问", "#8fa8c0"),
    "calm":    ("冷静", "#9a8f7e"),
    "angry":   ("愤怒", "#d46a5a"),
}

# 通用检定流程：掷骰；没完全成功时, 可以花 1 点灵感用同一项技能重掷一次。
# 用法：call do_check("history", 12), 结果在 _return 里, 和 roll_check 的返回值一样。
# 攀爬、紧急情况等不允许重掷的检定, 传 can_reroll=False, 或直接用 roll_check。
# 自动检定（不给玩家选项、到了就掷, 比如察言观色）也用它：传 can_reroll=False, 结果照常显示。
# 默认不保留“勉强成功”：中间档并入失败, 结果提示也显示失败。
# 剧本里写了勉强成功的分支时才传 partial=True, 免得勉强成功被当成成功, 或者提示和剧情对不上。
# sight：这次要不要用眼睛, 黑暗时要用眼睛的检定劣势（见 systems/light.rpy）。选项标签 check_tag 要传同样的值。
# auto_wait：自动滚动的演出里（比如唱歌）用：结果那一行停这么多秒就自己翻过去, 不用点。默认 None 是照常等玩家点
# adv：这次有优势（比如游历给的小加成）。选项标签 check_tag 也要传同样的值
# dis：这次有劣势（比如喝了缬草茶犯困）。check_tag 也要传同样的值。优势劣势同时有就抵掉（5e）
label do_check(skill, dc, can_reroll=True, partial=False, sight=None, auto_wait=None, adv=False, dis=False):
    # 劣势：黑暗里看不清, 或者被恐惧之容吓住了（史东战）, 或者调用的地方给的
    $ check_dis = dark_penalty(skill, sight) or player_feared or dis
    # 润喉茶：这一次表演检定优势, 掷完就用掉（重掷也照样有）
    if buff_adv(skill):
        $ adv = True
        $ tea_drunk = False
    $ check_roll = roll_check(skill, dc, adv=adv, dis=check_dis)
    if not partial and check_roll["result"] == "cost":
        $ check_roll["result"] = "fail"
    call check_result(skill, check_roll, auto_wait)
    # 灵感进了山洞才有（作者 2026-12-07）：insp_shown 在 mouth_intro 打开, 之前的检定（渔村、丛林）一律不能重掷
    # [改稿前] if check_roll["result"] != "success" and can_reroll and inspiration > 0:
    if check_roll["result"] != "success" and can_reroll and insp_shown and inspiration > 0:
        # 勉强成功也能重掷, 但提示语不能说“不如意”
        if check_roll["result"] == "cost":
            $ reroll_prompt = "差一点就成了。"
        else:
            $ reroll_prompt = "结果并不如意。"
        # 重掷教学：全游戏第一次能重掷时说一句（2026-12-07 起在山洞里, 灵感从 mouth_intro 才有；原来在第一章⑤丛林）
        if "hint.reroll" not in visited:
            $ visited.add("hint.reroll")
            $ insp_shown = True
            # 灵感第一次出现：先给一句吊坠的描写（作者已定）
            "胸口的吊坠突然变得温暖。"
            "{size=-6}{color=#9a8f7e}（没成功的时候，可以花 1 点灵感再试一次。）{/color}{/size}"
        menu (keep_page=True):
            "[reroll_prompt]"

            "花 1 点灵感，再试一次（剩余 [inspiration] 点）":
                $ play_sfx("inspiration.mp3")
                $ inspiration -= 1
                # 先用掉激励语调给的临时灵感（只在战斗里会有）
                if battle_temp_insp > 0:
                    $ battle_temp_insp -= 1
                $ check_roll = roll_check(skill, dc, adv=adv, dis=check_dis)
                if not partial and check_roll["result"] == "cost":
                    $ check_roll["result"] = "fail"
                call check_result(skill, check_roll)

            "就这样吧":
                pass
    return check_roll

# 显示一行检定结果, 例如“🎲[历史] 勉强成功”。只显示档位, 不显示点数。
# 以后加骰子动画和音效, 只改这里（见 docs/spec/06-idea-pool.md 的“掷骰演出”）。
label check_result(skill, check, auto_wait=None):
    # 天然 20 不自动成功, 所以要同时是成功才算大成功
    if check["natural"] == 20 and check["result"] == "success":
        $ result_key = "crit"
    else:
        $ result_key = check["result"]
    $ result_text, result_color = ROLL_INFO[result_key]
    $ skill_name = SKILL_INFO[skill][0]
    $ line = "{image=gui/icons/dice.png}[" + skill_name + "] {color=" + result_color + "}" + result_text + "{/color}"
    # 骰子声只在战斗外响：战斗里检定太频繁
    if not in_battle:
        $ play_sfx("dice.mp3")
    # 自动滚动：停 auto_wait 秒自己翻过去（{nw} 不等点击）；玩家点一下可以提前
    if auto_wait:
        $ line += "{w=" + str(auto_wait) + "}{nw}"
    "[line]"
    return

# 被动检定的结果标签（作者 2026-11-28：被动检定也都显示成败）, 例如“[察觉·成功] ”。
# 用法：先 $ ok = passive_check(...), 再 $ ptag = passive_tag("perception", ok)；台词里写 "[ptag]还没到门口……"
# 没过时没有正文可接, 就单独一行："[ptag]"。只在剧本台词里用（screen 里方括号要转义, 见 herbs.rpy 的 herb_check_label）
init python:
    def passive_tag(skill, ok):
        name, color = SKILL_INFO[skill]
        return "{color=" + (color if ok else "#9a8f7e") + "}[" + name + "·" + ("成功" if ok else "失败") + "]{/color} "

# 跟草药有关的主动检定（用自然认植物、用医药使用草药、用生存在野外找草药）：《草药通识》在背包里就 +1。参数和 do_check 一样
label herb_check(skill, dc, can_reroll=True, partial=False):
    $ herb_task = True
    call do_check(skill, dc, can_reroll=can_reroll, partial=partial)
    $ herb_task = False
    return _return
