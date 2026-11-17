# 开发者调试菜单：只在开发模式（config.developer）下出现，发布版里看不到。
# 写法照笔记本和背包：盖住右栏，左边地图不动。
# 用来代替写在正式菜单里的测试入口：发线索和道具、改残骨状态、回满状态、直接开打。

screen debug_menu():
    modal True
    zorder 70

    frame:
        padding (0, 0)
        xpos 960
        ypos 75
        xsize 960
        ysize 1005
        background Solid("#1e2a22")

        text "调试":
            xpos 40
            ypos 30

        textbutton "合上":
            xalign 1.0
            xoffset -40
            ypos 30
            action Hide("debug_menu")

        viewport:
            xpos 40
            ypos 110
            xsize 880
            ysize 870
            mousewheel True
            scrollbars "vertical"

            vbox:
                spacing 18

                # ---------- 状态 ----------
                text "状态" color "#e8c170"
                hbox:
                    spacing 36
                    textbutton "回满伤势和灵感" action [SetVariable("hp", HP_MAX), SetVariable("inspiration", INSPIRATION_MAX)]
                    textbutton "力竭 +1" action Function(gain_exhaustion)
                    textbutton "力竭清零" action SetVariable("exhaustion", 0)
                    textbutton "伤势 -3" action SetVariable("hp", hp - 3)
                    textbutton "学会初光（环位补满）" action Function(learn_spell, "dawn")

                # ---------- 光亮 ----------
                text ("火把：亮着" if torch_lit else "火把：熄了") color "#e8c170"
                textbutton "切换火把" action ToggleVariable("torch_lit")

                # ---------- 残骨 ----------
                text "残骨：[bones_state]，先手：[bones_first]" color "#e8c170"
                hbox:
                    spacing 36
                    textbutton "跪着" action SetVariable("bones_state", "dormant")
                    textbutton "醒着" action SetVariable("bones_state", "awake")
                    textbutton "切换先手" action ToggleVariable("bones_first")
                # 和地图节点一样：只有右栏菜单在等玩家选择时才能跳走
                textbutton "直接打残骨":
                    action [Hide("debug_menu"), Jump("debug_battle")]
                    sensitive map_open and renpy.call_stack_depth() == 0

                # ---------- 剧情测试 ----------
                # 第二章还没有地图节点, 先从这里进酒馆重逢；演完回到当前地点
                textbutton "测试：贝克林重逢":
                    action [Hide("debug_menu"), Jump("becklin_reunion")]
                    sensitive map_open and renpy.call_stack_depth() == 0

                # ---------- 线索 ----------
                text "线索（点一下获得）" color "#e8c170"
                for cid, clue in CLUES.items():
                    textbutton ("◆ " if has_clue(cid) else "◇ ") + clue["title"] + "  (" + cid + ")":
                        action Function(gain_clue, cid)

                # ---------- 道具 ----------
                text "道具（点一下 +1）" color "#e8c170"
                for iid, item in ITEMS.items():
                    textbutton item["title"] + " ×" + str(inventory.get(iid, 0)) + "  (" + iid + ")":
                        action Function(gain_item, iid)

                # ---------- 标记 ----------
                text "visited 标记" color "#e8c170"
                if not visited:
                    text "（空）"
                for flag in sorted(visited):
                    text flag size 28


# 从调试菜单开打：打完显示结果，回到当前地点的中枢菜单。
label debug_battle:
    nvl clear
    call battle("tainted_bones")
    "战斗结果：[_return]"
    jump expression MAP_NODES[current_node]["hub"]
