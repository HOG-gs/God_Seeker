# 草药小屋的配药界面：取药 → 配比 → 火候（样子是作者 2026-11-28 定的示意图, 每一步都显示被动检定的成败）。
# 流程在 story/village/herb.rpy 的 label herb_brew：三个 screen 用 call screen 依次打开, 配比可以回药架再拿。
# 数据在 systems/herbs.rpy：HERBS 草药表、HERB_SHELF 药架顺序、brew_hand 手上的、brew_plan 这一锅用几份。
# 写法照随身物品（belongings.rpy）：盖住右栏, 左边地图不动。
# 颜色：标题和数字是暗金 #e8c170, 卡片底 #332a1f, 红绳那层 #3a2420, 婆婆的话 #c9b48a, 失败灰 #9a8f7e。
# 界面上的文字（婆婆那句、火候没过那句、按钮）是 Claude 的草稿, 待润色。

# ---------- 小零件 ----------

# 一样东西的 +/-（减号用半角“-”：像素字体里没有“−”这个字, 会显示成方框）：直接改字典里这一项。上限 10（规格：甘草最多 10 份）, 下限 0
# 用法：use herb_count(brew_hand, "licorice")；配比里换成 brew_plan, 上限是手上有几份
screen herb_count(store_dict, hid, top=10):
    $ n = store_dict.get(hid, 0)
    hbox:
        spacing 12
        textbutton "-":
            text_size 28
            sensitive n > 0
            action SetDict(store_dict, hid, n - 1)
        text str(n):
            size 28
            color "#e8c170"
            min_width 36
            text_align 0.5
        textbutton "+":
            text_size 28
            sensitive n < top
            action SetDict(store_dict, hid, n + 1)

# 药架上的一张卡：特征 → 认药结果 → +/−
# vpgrid 要求每格一样大, 所以卡片定死尺寸, +/− 贴着底边
screen herb_card(hid):
    $ herb = HERBS[hid]
    frame:
        xsize 200
        ysize 330
        padding (12, 10)
        background Solid("#3a2420" if herb.get("red") else "#332a1f")
        fixed:
            vbox:
                spacing 6
                if herb.get("red"):
                    text "红绳" size 24 color "#d9776a"
                text herb["look"] size 24 color "#cbbfa6"
            vbox:
                yalign 1.0
                spacing 4
                # 自然被动：过了写正名, 没过写“？”
                # 标签和名字分两行：卡片窄, 写在一行会从“失败”中间折断
                if herb_known(hid):
                    text herb_check_label("nature", True) size 24
                    text herb["title"] size 24
                else:
                    text herb_check_label("nature", False) size 24
                    text "？" size 24
                use herb_count(brew_hand, hid)

# ---------- ① 取药 ----------
# 返回 True：拿好了, 去配比
screen herb_shelf():
    modal True
    zorder 80
    # 盖在上面的小窗：None 没有 / "note" 婆婆的单子 / "book" 《草药通识》
    default popup = None

    frame:
        padding (0, 0)
        xpos 960
        ypos 75
        xsize 960
        ysize 1005
        background Solid("#2a231a")

        text "① 取药" color "#e8c170" xpos 40 ypos 30
        hbox:
            xalign 1.0
            xoffset -40
            ypos 30
            spacing 36
            textbutton "单子" action SetScreenVariable("popup", "note")
            textbutton "《草药通识》" action SetScreenVariable("popup", "book")

        # 从红绳那层拿了东西：婆婆说一句, 不拦你（第二十三节“配药时的几句”①）
        if any(brew_hand.get(h, 0) for h in HERB_SHELF if HERBS[h].get("red")):
            text "“哎，那层的东西，拿的时候长点心。”" size 24 color "#c9b48a" xpos 40 ypos 95 xsize 880

        vpgrid:
            cols 4
            spacing 12
            xpos 40
            ypos 140
            xsize 880
            ysize 680
            scrollbars "vertical"
            mousewheel True
            draggable True
            for hid in HERB_SHELF:
                use herb_card(hid)

        # 桌上：蜂蜜（底料, 不用认）
        hbox:
            xpos 40
            ypos 840
            spacing 20
            text "桌上：" size 28 color "#9a8f7e" yalign 0.5
            for hid in HERB_TABLE:
                text HERBS[hid]["title"] size 28 yalign 0.5
                use herb_count(brew_hand, hid)

        textbutton "拿好了，开始配":
            xalign 1.0
            xoffset -40
            ypos 900
            action Return(True)

    # 小窗打开时, 点小窗外面也能合上
    if popup:
        button:
            xpos 960
            ypos 75
            xsize 960
            ysize 1005
            background Solid("#00000088")
            action SetScreenVariable("popup", None)

    if popup == "note":
        frame:
            xpos 1000
            ypos 200
            xsize 880
            padding (32, 28)
            background Solid("#1f1a13")
            vbox:
                spacing 20
                text ITEMS["herb_note"]["title"] color "#e8c170"
                text ITEMS["herb_note"]["desc"] size 28 color "#9a8f7e"
                text ITEMS["herb_note"]["text"] color "#c9b48a"
                textbutton "合上" action SetScreenVariable("popup", None)

    elif popup == "book":
        frame:
            xpos 980
            ypos 110
            xsize 920
            ysize 940
            padding (32, 24)
            background Solid("#1f1a13")
            vbox:
                spacing 16
                hbox:
                    xfill True
                    text "《草药通识》" color "#e8c170"
                    textbutton "合上":
                        xalign 1.0
                        action SetScreenVariable("popup", None)
                text "婆婆翻烂了的书。每页一种草，旁边用小字记着村里的叫法。" size 24 color "#9a8f7e"
                viewport:
                    ysize 760
                    scrollbars "vertical"
                    mousewheel True
                    draggable True
                    vbox:
                        spacing 28
                        for hid in HERB_BOOK:
                            vbox:
                                spacing 4
                                text "{}　村里叫“{}”".format(HERBS[hid]["title"], HERBS[hid]["folk"]) size 28 color "#e8c170"
                                text HERBS[hid]["look"] size 24 color "#cbbfa6" xsize 820
                                if HERBS[hid].get("risk"):
                                    text "当心：" + HERBS[hid]["risk"] size 24 color "#d9776a" xsize 820

# ---------- ② 配比 ----------
# remember：医药被动过没过（过了直接想起份数）
# 返回 "shelf" 回药架再拿 / "fire" 去生火
screen herb_ratio(remember):
    modal True
    zorder 80
    $ taken = [h for h in HERB_SHELF + HERB_TABLE if brew_hand.get(h, 0) > 0]

    frame:
        padding (0, 0)
        xpos 960
        ypos 75
        xsize 960
        ysize 1005
        background Solid("#2a231a")

        vbox:
            xpos 40
            ypos 30
            xsize 880
            spacing 24

            text "② 配比" color "#e8c170"

            # 医药被动（DC 12）：过了是你想起来的；没过只能看单子和书自己推（第二十三节②）
            if remember:
                text herb_check_label("medicine", True) + "你想起来了：甜棍子两份，耗子耳朵一份。" size 28
            else:
                text herb_check_label("medicine", False) + "甜棍子放几份？" size 28

            text "每样放几份？" size 28 color "#9a8f7e"

            if not taken:
                text "你手上什么也没拿。" size 28
            else:
                vbox:
                    spacing 12
                    for hid in taken:
                        hbox:
                            xfill True
                            text herb_label(hid) size 28 yalign 0.5
                            hbox:
                                xalign 1.0
                                use herb_count(brew_plan, hid, brew_hand[hid])

            text "手上不够的话，可以回药架再拿。" size 24 color "#9a8f7e"

        hbox:
            xpos 40
            xsize 880
            ypos 900
            textbutton "回药架" action Return("shelf")
            textbutton "去生火":
                xalign 1.0
                action Return("fire")

# ---------- ③ 火候 ----------
# hints：医药被动过没过（过了, 到该放的阶段出一句心声）
# 每个阶段可以把配好的东西放进锅里, 或者“再等等”；第 7 阶段“熬好了”结束, 返回 True
screen herb_fire(hints):
    modal True
    zorder 80
    $ waiting = [h for h in HERB_SHELF + HERB_TABLE if brew_plan.get(h, 0) > 0 and h not in brew_pot]
    $ in_pot = [h for h in HERB_SHELF + HERB_TABLE if h in brew_pot]

    frame:
        padding (0, 0)
        xpos 960
        ypos 75
        xsize 960
        ysize 1005
        background Solid("#2a231a")

        vbox:
            xpos 40
            ypos 30
            xsize 880
            spacing 24

            hbox:
                xfill True
                text "③ 火候" color "#e8c170"
                text "第 {} / 7 阶段".format(brew_now) size 28 color "#9a8f7e" xalign 1.0 yalign 0.5

            # 七格进度：走过的亮
            hbox:
                spacing 8
                for i in range(1, 8):
                    add Solid("#e8c170" if i <= brew_now else "#5a4c38") xsize 118 ysize 10

            text POT_STAGES[brew_now - 1]

            # 医药被动（DC 12）：过了, 到该放的阶段出心声（POT_HINTS）；没过, 第一阶段说一句, 之后全凭自己看
            if hints:
                if brew_now in POT_HINTS:
                    text herb_check_label("medicine", True) + POT_HINTS[brew_now] size 28 color "#8fd0a0"
            elif brew_now == 1:
                text herb_check_label("medicine", False) + "什么时候该放什么，你记不太清了。" size 28

            text "锅里：" + ("、".join("{} ×{}（第 {} 阶段放的）".format(herb_label(h), brew_pot[h], brew_stage[h]) for h in in_pot) if in_pot else "还只有水。") size 24 color "#cbbfa6"

            if waiting:
                text "往锅里放：" size 28 color "#9a8f7e"
                vbox:
                    spacing 8
                    for hid in waiting:
                        textbutton "{} ×{}".format(herb_label(hid), brew_plan[hid]):
                            text_size 28
                            action Function(herb_put, hid)

        hbox:
            xpos 40
            xsize 880
            ypos 900
            if brew_now < 7:
                textbutton "再等等":
                    xalign 1.0
                    action SetVariable("brew_now", brew_now + 1)
            else:
                textbutton "熬好了":
                    xalign 1.0
                    action Return(True)
