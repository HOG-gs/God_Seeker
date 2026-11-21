# 右栏顶部状态栏：当前地点、伤势、灵感。
# 写法和 left_panel 一样：一个 frame, 里面的文字各自按位置摆放。

# 伤势档位 -> (文字, 颜色), 由具体hp比例而定
define INJURY_INFO = [
    ("完好", "#8fb87a"),   # 绿
    ("受伤", "#d9a04a"),   # 橙
    ("重伤", "#d9604a"),   # 红
    ("倒下", "#8a7a7a"),   # 灰
]

# 灵感上限, 用来画空心的菱形
define INSPIRATION_MAX = 3

# 生命上限；以后的成长就是提高它, 显示仍是四档
define HP_MAX = 12

screen status_bar():
    # 盖在 NVL 窗口上面, 不然会被右栏背景挡住
    zorder 50

    frame:
        padding (0, 0)
        xpos 960
        xsize 960
        ysize 72
        background Solid("#16161b")

        # 左边：当前地点
        text current_place:
            xpos 40
            yalign 0.5

        # 右边：伤势和灵感, 横着排。
        # 东西多了（力竭、环位、调试都出现时）会压到左边的地点名, 所以这一排字号小一点、间距窄一点
        hbox:
            xalign 1.0
            xoffset -40
            yalign 0.5
            spacing 28

            # 力竭：有才显示
            if exhaustion > 0:
                text "力竭 [exhaustion]" color "#c08a4a" size 28

            # 环位：学会过神术才显示。和灵感一样, 剩几个画几个实心, 用掉的画空心
            if known_spells:
                text "环位 " + "●" * spell_slots + "○" * (SPELL_SLOTS_MAX - spell_slots) color "#e8c170" size 28

            $ injury_text, injury_color = INJURY_INFO[injury_level(hp,HP_MAX)]
            text injury_text color injury_color size 28

            # 剩几点画几个实心, 用掉的画空心
            # 第一章渔村里还没教重掷, 先不显示；第一次能重掷时才出现（do_check 的重掷教学）
            if insp_shown:
                text "灵感 " + "◆" * inspiration + "◇" * (INSPIRATION_MAX - inspiration) color "#e8c170" size 28

            # 随身物品：道具、笔记、咒文合在一个按钮里。拿到第一件道具或第一条线索才出现。
            # 背包用单独的开关, 道具用完了按钮也不会再消失；线索不会失去, 直接看 clues。
            # 有道具就先停在道具页, 只有线索时停在笔记页
            if bag_unlocked or clues:
                textbutton "随身物品" action Show("belongings", tab="items" if bag_unlocked else "notes") text_size 28
            # 只在开发模式下出现
            if config.developer:
                textbutton "调试" action Show("debug_menu") text_size 28

    # 状态栏底部一条暗金细线, 和右栏正文分开
    add Solid("#3a3226") xpos 960 ypos 72 xsize 960 ysize 3

init python:
    def injury_level(hp, hp_max):
        if hp <= 0:
            return 3
        elif hp <= hp_max / 3:
            return 2
        elif hp <= hp_max * 2 / 3:
            return 1
        else:
            return 0
