# 笔记本（线索日志）：盖住右栏, 左边地图不动。
# 两层页面：current 为 None 时是列表页, 点了某条线索就进它的详情页, “返回”回到列表。
# pick=True 时是选择模式（写法同 left_panel 的 choosing）：用 call screen 打开,
# 详情页多一个“就说这个”, 返回线索 id；合上返回 None。
screen notebook(pick=False):
    # 当前在看的线索 id；只属于这个 screen, 合上就清空, 下次打开回到列表页
    default current = None

    modal True
    zorder 60

    frame:
        padding (0, 0)
        xpos 960
        ypos 75
        xsize 960
        ysize 1005
        background Solid("#2a231a")

        # 两页都有的“合上”
        textbutton "合上":
            xalign 1.0
            xoffset -40
            ypos 30
            action If(pick, Return(None), Hide("notebook"))

        # ---------- 列表页 ----------
        if current is None:
            text "伊斯平的笔记本":
                xpos 40
                ypos 30

            if not clues:
                text "什么都没有呢。":
                    xpos 40
                    ypos 120
            else:
                vbox:
                    xpos 40
                    ypos 120
                    spacing 36
                    for cid in clues:
                        textbutton CLUES[cid]["title"]:
                            action SetScreenVariable("current", cid)

        # ---------- 详情页 ----------
        else:
            textbutton "返回":
                xpos 40
                ypos 30
                action SetScreenVariable("current", None)

            vbox:
                xpos 40
                ypos 120
                spacing 24

                text CLUES[current]["title"]:
                    xsize 880
                # 标题下一条暗金细线, 和状态栏底下那条一样
                add Solid("#3a3226") xsize 880 ysize 3

                text CLUES[current]["note"]:
                    xsize 880

                # 抄下来的原文（比如祷文）, 淡金色
                if "text" in CLUES[current]:
                    text CLUES[current]["text"] color "#e8c170":
                        xsize 880

                if pick:
                    textbutton "就说这个" action Return(current)
