# 右栏顶部状态栏：当前地点、伤势、灵感。
# 写法和 left_panel 一样：一个 frame, 里面的文字各自按位置摆放。

# 伤势档位 -> (文字, 颜色), 下标就是 injury 的值（0 完好 … 3 倒下）
define INJURY_INFO = [
    ("完好", "#8fb87a"),   # 绿
    ("受伤", "#d9a04a"),   # 橙
    ("重伤", "#d9604a"),   # 红
    ("倒下", "#8a7a7a"),   # 灰
]

# 灵感上限, 用来画空心的菱形
define INSPIRATION_MAX = 3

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

        # 右边：伤势和灵感, 横着排
        hbox:
            xalign 1.0
            xoffset -40
            yalign 0.5
            spacing 48

            $ injury_text, injury_color = INJURY_INFO[injury]
            text injury_text color injury_color

            # 剩几点画几个实心, 用掉的画空心
            text "灵感 " + "◆" * inspiration + "◇" * (INSPIRATION_MAX - inspiration) color "#e8c170"

            textbutton "笔记" action Show("notebook")

    # 状态栏底部一条暗金细线, 和右栏正文分开
    add Solid("#3a3226") xpos 960 ypos 72 xsize 960 ysize 3
