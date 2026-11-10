# 随身物品：道具和笔记本合成一个界面, 上面两个分页。盖住右栏, 左边地图不动。
# 写法照原来的笔记本和背包：current 为 None 时是列表页, 点了某一项就进它的详情页, “返回”回到列表。
# 状态栏的“背包”和“笔记”打开的都是它, 只是默认停在不同的分页。
#
# 参数：tab 打开时停在哪一页（"items" 道具 / "notes" 笔记）；
#       only 只给看某一页（比如壁龛只能放道具）, 不填两页都能看；
#       pick=True 时是选择模式：用 call screen 打开, 详情页多一个“就用这个”, 返回道具或线索的 id, 合上返回 None。
# 道具 id 和线索 id 不重名, 所以调用的地方只看 id 就知道选的是什么。
screen belongings(pick=False, tab="items", only=None):
    default page = only or tab
    # 当前在看的 id；只属于这个 screen, 合上就清空, 下次打开回到列表页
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
            action If(pick, Return(None), Hide("belongings"))

        # ---------- 列表页 ----------
        if current is None:
            # 分页按钮：当前这一页高亮
            hbox:
                xpos 40
                ypos 30
                spacing 48
                if only in (None, "items"):
                    textbutton "道具":
                        action SetScreenVariable("page", "items")
                        selected page == "items"
                if only in (None, "notes"):
                    textbutton "笔记":
                        action SetScreenVariable("page", "notes")
                        selected page == "notes"

            if page == "items":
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
            else:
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
            # 道具和线索的表结构一样, 只是描述的键不同（desc / note）
            if page == "items":
                $ entry = ITEMS[current]
                $ body = entry["desc"]
            else:
                $ entry = CLUES[current]
                $ body = entry["note"]

            textbutton "返回":
                xpos 40
                ypos 30
                action SetScreenVariable("current", None)

            vbox:
                xpos 40
                ypos 120
                spacing 24

                text entry["title"]:
                    xsize 880
                # 标题下一条暗金细线, 和状态栏底下那条一样
                add Solid("#3a3226") xsize 880 ysize 3

                text body:
                    xsize 880

                # 抄下来的原文（比如祷文）或道具上写着的字, 淡金色
                if "text" in entry:
                    text entry["text"] color "#e8c170":
                        xsize 880

                if pick:
                    textbutton "就用这个" action Return(current)
