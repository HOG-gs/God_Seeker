# 随身物品：道具、笔记本和法术书合成一个界面, 上面几个分页（法术书学会神术以后才有）。盖住右栏, 左边地图不动。
# 写法照原来的笔记本和背包：current 为 None 时是列表页, 点了某一项就进它的详情页, “返回”回到列表。
# 状态栏的“随身物品”按钮打开它：有道具时停在道具页, 只有线索时停在笔记页。
#
# 参数：tab 打开时停在哪一页（"items" 道具 / "notes" 笔记 / "spells" 法术书）；
#       only 只给看某一页（比如壁龛只能放道具）, 不填两页都能看；
#       pick=True 时是选择模式：用 call screen 打开, 详情页多一个“就用这个”, 返回道具或线索的 id, 合上返回 False。
# 道具 id、线索 id、法术 id 互不重名, 所以调用的地方只看 id 就知道选的是什么。
screen belongings(pick=False, tab="items", only=None):
    default page = only or tab
    # 当前在看的 id；只属于这个 screen, 合上就清空, 下次打开回到列表页
    default current = None

    modal True
    # 80：比战斗画面（60）、叙述浮窗和指令窗（70）都高。战斗里咏唱翻法术书时不会被浮窗盖住（2026-11-21）
    zorder 80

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
            # 选东西时合上 = 什么也没选。不能写 Return(None)：Ren'Py 会把它变成 True, 调用的地方就分不清了
            action If(pick, Return(False), Hide("belongings"))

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
                if only in (None, "spells") and known_spells:
                    textbutton "法术书":
                        action SetScreenVariable("page", "spells")
                        selected page == "spells"

            if page == "items":
                if not inventory:
                    text "空空如也。":
                        xpos 40
                        ypos 120
                else:
                    # 东西多了会超出底边, 放进可以滚动的框里（和对话框那个 viewport 一样）
                    viewport:
                        xpos 40
                        ypos 120
                        xsize 880
                        ysize 840
                        scrollbars "vertical"
                        mousewheel True
                        draggable True
                        vbox:
                            spacing 36
                            for iid, count in inventory.items():
                                textbutton ITEMS[iid]["title"] + " ×" + str(count):
                                    action SetScreenVariable("current", iid)
            elif page == "spells":
                if not known_spells:
                    text "你还不会任何神术。":
                        xpos 40
                        ypos 120
                else:
                    # 法术书顶上先写环位, 和状态栏一样画实心空心
                    text "环位 " + "●" * spell_slots + "○" * (SPELL_SLOTS_MAX - spell_slots) color "#e8c170":
                        xpos 40
                        ypos 120
                    # 东西多了会超出底边, 放进可以滚动的框里（和对话框那个 viewport 一样）
                    viewport:
                        xpos 40
                        ypos 200
                        xsize 880
                        ysize 760
                        scrollbars "vertical"
                        mousewheel True
                        draggable True
                        vbox:
                            spacing 36
                            for sid in known_spells:
                                # 名字后面带上分类和环级, 比如“初光（1 环神术）”
                                textbutton "{}（{} 环{}）".format(SPELLS[sid]["title"], SPELLS[sid]["level"], SPELLS[sid]["school"]):
                                    action SetScreenVariable("current", sid)
            else:
                if not clues:
                    text "什么都没有呢。":
                        xpos 40
                        ypos 120
                else:
                    # 东西多了会超出底边, 放进可以滚动的框里（和对话框那个 viewport 一样）
                    viewport:
                        xpos 40
                        ypos 120
                        xsize 880
                        ysize 840
                        scrollbars "vertical"
                        mousewheel True
                        draggable True
                        vbox:
                            spacing 36
                            for cid in clues:
                                textbutton CLUES[cid]["title"]:
                                    action SetScreenVariable("current", cid)

        # ---------- 详情页 ----------
        else:
            # 道具、线索、法术的表结构一样, 只是描述的键不同（desc / note）
            if page == "items":
                $ entry = ITEMS[current]
                $ body = entry["desc"]
            elif page == "spells":
                $ entry = SPELLS[current]
                $ body = entry["desc"]
            else:
                $ entry = CLUES[current]
                $ body = clue_note(current)

            textbutton "返回":
                xpos 40
                ypos 30
                action SetScreenVariable("current", None)

            # 祷文这种长文字也可能超出底边, 一样放进滚动框
            viewport:
                xpos 40
                ypos 120
                xsize 880
                ysize 840
                scrollbars "vertical"
                mousewheel True
                draggable True
                vbox:
                    spacing 24

                    text entry["title"]:
                        xsize 850
                    # 标题下一条暗金细线, 和状态栏底下那条一样
                    add Solid("#3a3226") xsize 850 ysize 3

                    # 法术多两样：分类和环级（暗一点）, 以及战斗里怎么用（放在说明前面）
                    if "school" in entry:
                        text "{} · {} 环".format(entry["school"], entry["level"]) color "#9a8a6a":
                            xsize 850

                    # 线索多一行：性质和来源（暗一点）, 比如“原文 · 洞穴口的石壁”。两个都可选, 有哪个显示哪个
                    $ clue_tags = [entry[k] for k in ("kind", "source") if k in entry]
                    if clue_tags:
                        text " · ".join(clue_tags) color "#9a8a6a":
                            xsize 850

                    if "rules" in entry:
                        text entry["rules"]:
                            xsize 850

                    text body:
                        xsize 850

                    # 道具上写着的原文（婆婆的单子、方子）, 放在说明下面, 颜色暖一点
                    if page == "items" and "text" in entry:
                        text entry["text"] color "#c9b48a":
                            xsize 850

                    # 追加笔记：别人补充的说法, 按拿到的先后列在正文下面（systems/clues.rpy 的 NOTE_ADDS）
                    if page == "notes":
                        for note_cid, note_who in note_adds:
                            if note_cid == current:
                                text NOTE_ADDS[note_cid][note_who] color "#c9b48a":
                                    xsize 850

                    # 抄下来的原文（比如祷文）或道具上写着的字, 淡金色
                    if "text" in entry:
                        text entry["text"] color "#e8c170":
                            xsize 850

                    if pick:
                        textbutton "就用这个" action Return(current)
