# 战斗画面：上面是场景（以后放战斗背景和敌人），下面左边留给指令窗、右边是四张队伍卡。
# 规格见 docs/spec/02-systems.md 第 17 节。在 conflict.rpy 的 battle 里 show, battle_end 里 hide。

# 布局的数字都在这里, 想调比例只改这几行
# 方案 A（示意图的比例, 2026-11-20 试看）：场景 640、底部 440；卡片上面是立绘, 下面数值。
# 方案 B 是 BATTLE_TOP 700、CARD_H 324、PORTRAIT_H 120（头像条）。正式美术怎么画和美术朋友一起定
define BATTLE_TOP = 640          # 场景的高度, 也是下半部分开始的地方
define CARD_X = 740              # 第一张卡的左边
define CARD_W = 280
define CARD_H = 384              # 底边留出快捷菜单那一行
define CARD_GAP = 10             # 卡片之间的空隙
define PORTRAIT_H = 200          # 立绘的高度（宽度就是卡片里面的宽度）

# 敌人在场景里多大、脚踩在哪（试看压迫感用, 数字都是占位）：敌人 id -> (宽, 高, 脚底的 y)
#   脚底默认在场景底边往上 40；Boss 可以比场景还高（头顶出画面被切掉）, 脚踩到卡片上沿
#   以后换成立绘时, 宽高就是立绘缩放后的大小
define ENEMY_STAGE = {
    "wild_sow":      (600, 360, BATTLE_TOP - 40),    # 野兽：整只都在画面里
    "tainted_bones": (400, 620, BATTLE_TOP - 30),    # 人形：顶到场景上沿
    "stone":         (760, 960, BATTLE_TOP + 12),    # Boss：比场景高得多, 头和肩膀出画面
}
define ENEMY_STAGE_DEFAULT = (480, 520, BATTLE_TOP - 40)

define field_narrator = Character(kind=nvl_narrator, callback=nvl_auto_page)   # 平时：右栏 NVL
define battle_narrator = Character(None, screen="battle_say", what_style="battle_say_text")   # 战斗：浮窗

# 读档后：define 的变量不进存档, 战斗中途存的档读回来 narrator 会变回右栏的 NVL 旁白。
# 读完档检查一下, 还在战斗中就换回浮窗旁白（第 6 步, 2026-11-21）
init python:
    def battle_after_load():
        if store.in_battle:
            store.narrator = battle_narrator
    config.after_load_callbacks.append(battle_after_load)

# 浮窗里台词的样式。从 default 继承, 不带 say_dialogue 那套底部对话框的位置偏移（gui.dialogue_xpos/ypos）
style battle_say_text is default:
    size 32
    color "#d8cfc0"

screen battle_commands(mode="act"):
    zorder 70
    default cat = "fight"       # 当前选中的大类
    default sub = None          # 大类下面再展开的一层（现在只有 施法 → 神术 用到）

    frame:
        pos (40, BATTLE_TOP + 16)
        xysize (660, CARD_H)
        padding (20, 16)
        background Solid("#16161c")      # 应对时不再整窗变红, 改成被打的人物卡片闪红（作者已定, 2026-11-20）

        if mode == "react":
            vbox:
                spacing 24
                text "应对！" size 36 color "#e8c170"
                # 三个按钮（Claude 补）：只有 ap >= 1 时才会叫出应对（enemy_strike）, 所以不用写 sensitive。说明文字待润色
                hbox:
                    spacing 40
                    textbutton "格挡":
                        action Return("block")
                        tooltip "花费 1 行动点。运动检定，成功伤害减半。"
                    textbutton "闪避":
                        action Return("dodge")
                        tooltip "花费 1 行动点。特技检定，成功不受伤。"
                    textbutton "不应对":
                        action Return("none")
                        tooltip "不花行动点，硬接这一下。"
        else:

            hbox:
                spacing 40

                # 左列：大类
                vbox:
                    spacing 16
                    textbutton "战斗" action [SetScreenVariable("cat", "fight"), SetScreenVariable("sub", None)] selected cat == "fight"
                    # 施法：单独一个大类, 放在战斗下面；学会法术才出现, 不剧透以后会有（作者已定 2026-11-21）
                    if known_spells:
                        textbutton "施法" action [SetScreenVariable("cat", "cast"), SetScreenVariable("sub", None)] selected cat == "cast"
                    textbutton "行动" action [SetScreenVariable("cat", "act"), SetScreenVariable("sub", None)] selected cat == "act"
                    textbutton "逃跑" action Return("flee") sensitive not player_feared

                # 右列：这个大类下的小项
                vbox:
                    spacing 16
                    if cat == "fight":
                        # 攻击的成功率（预感 tag_attack）先不放在按钮上, 等以后做“选择目标”时在目标上显示（作者已定, 2026-11-20）
                        textbutton "攻击":
                            action Return("attack")
                            sensitive ap >= 1
                            tooltip "花费 1 行动点。进行一次攻击。"
                        textbutton "强力攻击":
                            action Return("strong")
                            sensitive ap >= 2
                            tooltip "花费 2 行动点。进行一次无视应对的攻击。"
                        # 以下照“攻击”的写法补齐（Claude）；条件照搬 conflict.rpy battle_menu 原来的 if, 说明文字待润色
                        # 防御和光芒之盾二选一：光芒状态下防御变成光芒之盾
                        if light_state:
                            textbutton "光芒之盾":
                                action Return("shield")
                                sensitive ap >= 1
                                tooltip "花费 1 行动点。这回合 AC +5，回复 2d4 生命。"
                        else:
                            textbutton "防御":
                                action Return("guard")
                                sensitive ap >= 1 and can_guard()
                                tooltip "花费 1 行动点。这回合举盾，AC +{}。要熟练手上的武器才能用。".format(guard_bonus())

                    # 施法 → 咏唱 / 神术；神术再展开一层列出法术（作者已定 2026-11-21）。说明文字待润色
                    elif cat == "cast" and sub == "spells":
                        textbutton "初光":
                            action Return("dawn")
                            sensitive ap >= 1 and spell_slots >= 1 and not dawn_pending
                            tooltip "花费 1 行动点、1 个环位。光聚在剑尖，下回合开头放出去。"
                        textbutton "瞬发初光":
                            action Return("dawn_quick")
                            sensitive ap >= 2 and spell_slots >= 1
                            tooltip "花费 2 行动点、1 个环位。当场放出去。"
                        textbutton "返回" action SetScreenVariable("sub", None)

                    elif cat == "cast":
                        textbutton "咏唱":
                            action Return("chant")
                            sensitive ap >= 1 and "dawn" in known_spells and not dawn_chanted
                            tooltip "花费 1 行动点。念出法术书里的咒文：这回合的初光增强，它的下一次攻击劣势。不结束回合。"
                        textbutton "神术":
                            action SetScreenVariable("sub", "spells")
                            tooltip "选一道神术施展。"

                    elif cat == "act":
                        # 照规格第 17 节（作者已定 2026-11-21）：原来“说话”下面的一层拆开, 交谈、唱歌直接放在这里；咏唱挪到 战斗 → 施法
                        # 有战意的敌人（史东）只在动摇时才能交谈, 其他时候不显示
                        if enemy_stance in (None, "waver"):
                            textbutton "交谈":
                                action Return("talk")
                                sensitive ap >= 1
                                tooltip "花费 1 行动点。对它说点什么，或者从笔记里挑一件说。不结束回合。"
                        textbutton "唱歌":
                            action Return("sing")
                            sensitive ap >= 1
                            tooltip "花费 1 行动点。选一种语调唱一段。不结束回合。"
                        textbutton "查看敌人":
                            action Return("look")
                            tooltip "不花行动点。看看它现在的样子和下一步的动作。"
                        textbutton "等待":
                            action Return("wait")
                            tooltip "结束这回合。没用上的应对，下回合多 1 行动点。"

    # 说明浮窗：鼠标停在哪个按钮上, 就显示它的 tooltip
    $ tip = GetTooltip()
    if tip:
        frame:
            pos (40, BATTLE_TOP - 120)
            xsize 660
            padding (20, 12)
            background Solid("#1c1a16e6")
            text tip size 24

screen battle_say(who, what):
    zorder 70
    frame:
        xalign 0.5       
        ypos 30          
        xsize 1200
        padding (36, 24)    
        background Solid("#1c1a16e6")
        text what id "what"      # 字号颜色在 battle_say_text 样式里

# 闪红：透明 → 半透明红 → 透明, 一直重复
transform react_blink:
    alpha 0.0
    linear 0.3 alpha 0.45
    linear 0.3 alpha 0.0
    repeat

screen battle_scene():
    zorder 60        # 越大越靠上。状态栏是 50, 要盖住它就比它大

    add Solid("#2a2a22") xysize (1920, BATTLE_TOP) pos (0, 0)                  # 上半：场景
    add Solid("#121216") xysize (1920, 1080 - BATTLE_TOP) pos (0, BATTLE_TOP)  # 下半：深色底

    # 敌人（占位色块）：水平居中, 脚底对准 ENEMY_STAGE 里的 y。yanchor 1.0 = 用底边来定位
    if enemy_id:
        $ stage_w, stage_h, stage_foot = ENEMY_STAGE.get(enemy_id, ENEMY_STAGE_DEFAULT)
        fixed:
            xysize (stage_w, stage_h)
            xalign 0.5
            ypos stage_foot
            yanchor 1.0
            add Solid("#3b2e24")
            text ENEMIES[enemy_id]["name"] size 36 color "#e8c170" xalign 0.5 yalign 0.85

    # 暗角：只盖场景, 左右压暗、中间留亮, 视线落到敌人身上。图由 docs/tools/make_vignette.py 生成（占位）
    add "gui/battle/vignette.png" pos (0, 0)
    if turn_order:
        frame:
            pos(1700, 40)
            xsize 180
            background Solid("#1c1a16e6")
            padding(16,12)

            vbox:
                spacing 12
                
                for i, who in enumerate(turn_order):
                    $ name = "伊斯平" if who == "ispin" else ENEMIES[enemy_id]["name"]
                    # 用 ►（U+25BA）不用 ▶（U+25B6）：▶ 在 Unicode 里算 emoji, Ren'Py 会换成彩色 emoji 字体画出蓝框
                    $ label = ("► " + name) if i == turn_index else name
                    $ color = "#e8c170" if i == turn_index else "#9a8f7e"
                    text label color color size 26

    # 队伍卡片：只画已经在队里的人（state.rpy 的 party）, 不给没入队的留空位, 免得提前剧透有队友
    for i, member in enumerate(party):
        frame:
            pos (CARD_X + i * (CARD_W + CARD_GAP), BATTLE_TOP + 16)
            xysize (CARD_W, CARD_H)
            padding (20, 16)     # 字和卡片边框之间留点空
            background Solid("#16161c")
            if member == "ispin":
                $ injury_text, injury_color = INJURY_INFO[injury_level(hp, HP_MAX)]
                # 装备一行：武器和副手的名字, 没装的跳过
                $ gear = " · ".join(ITEMS[equipped[s]]["title"] for s in ("weapon", "offhand") if equipped.get(s))

                vbox:
                    spacing 10
                    # 立绘（占位）：以后换成 add "images/portraits/ispin_battle.png" 之类
                    fixed:
                        xysize (CARD_W - 40, PORTRAIT_H)
                        add Solid("#3a3228")
                        text "立绘（占位）" size 22 color "#7a6e5e" align (0.5, 0.5)
                    text "伊斯平" size 28
                    hbox:
                        spacing 24
                        text injury_text color injury_color size 24
                        text "灵感 " + "◆" * inspiration size 24
                    text "行动 " + "●" * ap size 24
                    text gear size 22 color "#9a8f7e"

            else:
                # 队友的卡片等正篇队伍战斗重构时再做（每人一份生命、行动点）, 先只写名字
                text COMPANION_NAMES.get(member, member) size 24 color "#5a5a5a" align (0.5, 0.5)

        # 应对时被打的人闪红：盖一层红色, 一明一暗（react_target 在 conflict.rpy 的 battle_react 里设）
        if react_target == member:
            add Solid("#c02828") pos (CARD_X + i * (CARD_W + CARD_GAP), BATTLE_TOP + 16) xysize (CARD_W, CARD_H) at react_blink

screen battle_choice(items):
    zorder 70
    frame:
        pos (40, BATTLE_TOP + 16)
        xysize (660, CARD_H)
        padding (20, 16)
        background Solid("#16161c")

        vbox:
            spacing 16
            for i in items:
                if i.action:
                    textbutton i.caption action i.action
                else:
                    # 菜单开头那句说明（比如“来一段？”）当标题, 和“应对！”一个样子
                    text i.caption size 32 color "#e8c170"


# ---------- 测试：战斗画面和叙述浮窗（第 3 步做完指令窗后删掉）----------
# 用法：Shift+O 打开控制台, 输入 jump battle_ui_test。点两下看浮窗, 测完回到主菜单
label battle_ui_test:
    $ enemy_id = "wild_sow"
    show screen battle_scene
    # 第 5 步：先攻。掷一次, 看先攻条的顺序和高亮
    $ turn_order = roll_initiative()
    $ turn_index = 0
    $ narrator = battle_narrator
    "先攻：[turn_order]"
    "它压低了头，前蹄在地上一下一下地刨。"
    "看样子下一下要直冲过来。"
    # 第 3 步：指令窗。行动点先给 2, 不然按钮全是灰的
    $ ap = 2
    # 攻击按钮上的预感提示：真正的战斗在 battle_round 里算, 测试时自己算一下
    $ tag_attack = check_tag("attack", ENEMIES[enemy_id]["ac"], sight=True)
    call screen battle_commands
    "你选了 [_return]。"
    # 第 4 步：应对窗（红框）
    call screen battle_commands(mode="react")
    "你选了 [_return]。"
    $ narrator = field_narrator
    hide screen battle_scene
    return
