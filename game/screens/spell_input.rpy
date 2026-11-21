# 念咒文：玩家自己把咒文打出来。盖住右栏, 左边地图不动, 位置和随身物品一样。
# 用 call screen 打开, 返回值：
#   玩家打的字（字符串）—— 调用的地方用 normalize() 去掉空格标点再和原文比；
#   False —— 点了“返回”, 不念了。调用的地方用 isinstance(said, str) 判断是不是打了字。
# ok_text：确认按钮上的字。念咒文是“念”, 和史东问答时是“说”
screen spell_input(prompt, ok_text="念"):
    # 玩家正在输入的内容；只属于这个 screen, 关掉就清空
    default typed = ""

    modal True
    # 80：史东战里问答也用这个输入框, 要比战斗画面（60）和叙述浮窗（70）高（2026-11-21）
    zorder 80

    frame:
        padding (0, 0)
        xpos 960
        ypos 75
        xsize 960
        ysize 1005
        background Solid("#2a231a")

        vbox:
            xpos 40
            ypos 120
            spacing 48

            text prompt:
                xsize 880

            # 输入框绑定到 typed：打一个字, typed 就跟着变。
            # returnable=True：按回车等于点“念”, 直接把 typed 返回
            input:
                value ScreenVariableInputValue("typed", returnable=True)
                length 30
                xsize 880
                color "#e8c170"

            hbox:
                spacing 48
                textbutton ok_text action Return(typed)
                # 不能用 Return(None)：Ren'Py 会把 None 当成 True 返回
                textbutton "返回" action Return(False)
