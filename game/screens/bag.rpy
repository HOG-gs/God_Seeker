# 背包（道具）：照着笔记本写, 盖住右栏, 左边地图不动。
# 两层页面：current 为 None 时是列表页, 点了某件道具就进它的详情页, “返回”回到列表。
# 以后笔记本会并进来, 做成“道具 / 书籍 / 笔记本”分页。
# 背包为按照笔记本写法得到的产物
# pick=True 时是选择模式（写法同 notebook）：用 call screen 打开,
# 详情页多一个“就用这个”, 返回道具 id；合上返回 None。
screen bag(pick=False):
    # 当前在看的道具 id；只属于这个 screen, 合上就清空, 下次打开回到列表页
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
            action If(pick, Return(None), Hide("bag"))

        # ---------- 列表页 ----------
        if current is None:
            text "伊斯平的背包":
                xpos 40
                ypos 30

            if not inventory:
                text "空空如也。":
                    xpos 40
                    ypos 120
            else:
                vbox:
                    xpos 40
                    ypos 120
                    spacing 36
                    for iid, count in inventory.items():
                        textbutton ITEMS[iid]["title"] + " ×" + str(count):
                            action SetScreenVariable("current", iid)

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

                text ITEMS[current]["title"]:
                    xsize 880
                # 标题下一条暗金细线, 和笔记本一样
                add Solid("#3a3226") xsize 880 ysize 3

                text ITEMS[current]["desc"]:
                    xsize 880

                # 道具上写着的原文, 淡金色
                if "text" in ITEMS[current]:
                    text ITEMS[current]["text"] color "#e8c170":
                        xsize 880

                if pick:
                    textbutton "就用这个" action Return(current)
