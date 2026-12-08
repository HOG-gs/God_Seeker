# 第一章 ④：第二天早上。贝克林来报信（外乡人天没亮就进山了）→ 她看出你要去追他 → 收拾行囊 → 告别 → 点地图上的“村口”出发。
# 内容以 Claude Docs「第一章：丰收节」的「④ 正文草稿」为准（作者已润色）。
# 早上没有音乐, 只有海浪和海鸥（作者已定方向）。
# 写的 visited 标记：morning.rations / morning.wood  自己拿了干粮 / 木柴
# 标了“待润色”的是 Claude 补的, 文档里没有。

# ---------- 报信 ----------
label morning_wake:
    # 从这里起, 村子里换地点也不放音乐（area_music 看这个标记）
    $ visited.add("village.morning")
    # 接③的梦：敲门声把你叫醒。早上的海浪和海鸥
    $ play_ambience(AMB_WAVES_PEBBLE, volume=0.5)
    $ renpy.music.play(AMB_GULL, channel="audio")
    nvl clear
    # 宿醉没醒（作者要的“喝酒没醒的感觉”）, 作者已润色 2026-11-21：
    "你的脑袋昏沉沉的，昨晚的酒还没醒透。"
    "你开了门。天才刚亮，贝克林穿着民兵的皮夹克，腰间挂着短棍，头发还是乱的。"
    "“呼——”你打了个哈欠，揉了揉眼睛，“怎么这么早？我不是说下午才走吗？”"
    "“太阳都晒屁股了。”她从你身边挤进屋，“跟你说个事。昨晚那个外乡人，天没亮就来找我了。”"
    # 半夜被螃蟹夹过（sidequests.rpy）。待润色：
    if "crab.pinched" in visited:
        "她瞥了一眼你红肿的手指：“昨晚跟谁干架了？”"
        "“……螃蟹。”"
        "她愣了一拍，笑得差点从凳子上滑下去。"
    "“找你干嘛？”"
    # ---- 改稿（25），旧稿注释在下面 ----
    # [改稿前] "“总之就是各种问林子里的路什么的，问得可细了。”她在桌边坐下，“我就给他指了小溪那条路。他谢我的时候，管我叫‘同路人’，怪里怪气的。”"
    # [改稿前] "“然后呢？”"
    # [改稿前] "“然后就进山了。渔夫们不是说这几天谁都不准进林子嘛，他倒好。”"
    "“他先问小溪往哪儿过。我说沿溪走，他又追了一句：‘过了水，还看得见那座山吗？’我困得眼睛都睁不开，他倒精神。我给他指了方向，他冲我一点头：‘多谢，同路人。’”"
    "“同路人？”"
    "“我还得回来轮班呢。谁跟他同路。”"
    "她把椅子往桌边一勾。你已经掀开了行囊。"
    # 她不说“我以前也没见过他，哪来什么同路”, 那句留给第二章重逢

    # ---------- 下定决心 ----------
    nvl clear
    # 一听到消息就醒了（作者已润色 2026-11-21）：
    "你一下子清醒了。"
    "你没接话，顺手就开始往行囊里塞东西。"
    "昨晚那一声巨响、发烫的吊坠、一字不差接上古调的外乡人……这家伙真的把你的歌当真了。"
    "贝克林看着你，眉头慢慢拧了起来：“……你该不会要去追他吧？”"
    # 她自己看出来, 你也没否认（作者已定；第二章她开口就是“你不是追那个外乡人去了吗”）
    "你没否认，只是不住地收拾东西。"
    "“就知道。”她叹了口气，“我今天轮班，走不开。”"
    "“反正我今天本来就要走。”"
    "“说好的下午呢？怎么这么快？”"
    "你已经把东西装得差不多了。"

# ---------- 收拾行囊：干粮和木柴在这里真正放进背包 ----------
# 山洞里篝火休息要干粮, 火把熄了要木柴
label morning_pack:
    menu:
        "还要带上什么？"

        "收拾行囊" if "morning.rations" not in visited:
            $ visited.add("morning.rations")
            "你把换洗衣服往底下一塞，干粮和火绒放在最上面，伸手就能摸到。"
            $ gain_item("rations")
            jump morning_pack

        "去灶边拿几根柴" if "morning.wood" not in visited:
            $ visited.add("morning.wood")
            "灶边还码着你走前劈好的柴，干透了。你挑了几根直的，捆成一把。"
            $ gain_item("wood")
            jump morning_pack

        "出门":
            # 没拿的贝克林塞给你：不卡人, 但玩家看得到拿了什么
            $ missing = {}
            if "morning.rations" not in visited:
                $ missing["rations"] = 1
            if "morning.wood" not in visited:
                $ missing["wood"] = 1
            # ---- 改稿（24），旧稿注释在下面 ----
            # [改稿前] if missing:
                # [改稿前] "“你就这么空着手进山？”贝克林把东西一股脑塞进你怀里。"
                # [改稿前] $ gain_items(missing)
            # 24：按少了什么说话
            if len(missing) == 2:
                "“你就这么空着手进山？”她把干粮和柴一道塞过来。"
            elif "rations" in missing:
                "“柴倒没忘。走饿了，你打算啃哪根？”她把干粮搁在柴捆上。"
            elif "wood" in missing:
                "“拿着。昨晚落过露，林子里的柴可没这么好点。”她递来一小捆干柴。"
            if missing:
                $ gain_items(missing)

# ---------- 告别 ----------
label morning_farewell:
    nvl clear
    "贝克林靠在门框上看着你把琴背好。"
    "“自己小心点。林子里有带崽的野猪，别被拱了。”"
    "“知道了。”"
    "“还有，当心昨天的落石！”"
    "“好好好，拜拜拜拜。”"
    "你挥了挥手，向村口走去。"
    "她也挥了挥手，朝码头那边跑去了。"

    # 出发前也能去大树下供奉（作者已定，2026-11-22；afternoon.rpy 的 altar_morning）
    # 2026-12-06 作者：去过码头还能再去大树下（反过来也一样）。原来只能三选一, 旧稿注释在下面
    # [改稿前] menu:
    # [改稿前]     "直接去村口":
    # [改稿前]         pass
    # [改稿前]     "先去大树下一趟":
    # [改稿前]         call move_to("village_tree")
    # [改稿前]         call altar_morning
    # [改稿前]     "先去码头一趟" if "crab.seen" in visited:
    # [改稿前]         call move_to("village_dock")
    # [改稿前]         call crab_morning
label morning_errands:
    menu:
        "去村口" if "morning.tree" in visited or "morning.dock" in visited:
            pass
        "直接去村口" if "morning.tree" not in visited and "morning.dock" not in visited:
            pass
        "先去大树下一趟" if "morning.tree" not in visited:
            $ visited.add("morning.tree")
            call move_to("village_tree")
            call altar_morning
            jump morning_errands
        # 珍珠给水手看, 或者他问你“看见没”（骨架六）
        "先去码头一趟" if "crab.seen" in visited and "morning.dock" not in visited:
            $ visited.add("morning.dock")
            call move_to("village_dock")
            call crab_morning
            jump morning_errands

    # 各条支线的早上（骨架：第二天早上各条线收尾）。待润色：
    if "lute.taught" in visited:
        "路过码头边，渔夫家的大儿子正抱着琴练手，拨错了一个音，抬头看见你，不好意思地挥了挥手。"
    if "dice.exposed" in visited:
        "经过烤鱼摊，大婶二话不说往你怀里塞了一串还热乎的烤鱼：“我家那死鬼把钱拿回来了！拿着，路上垫垫肚子！”"
        $ gain_item("grilled_fish")

    # 自己点地图上的“村口”出发, 进⑤丛林（story/jungle/jungle.rpy）
    call move_to("village_gate")
    # 下午没去哈根家：他在村口等你, 把盾塞给你（兜底, 作者已定）
    if not has_item("small_shield"):
        "村口大树底下，老哈根拄着拐站在晨雾里。"
        "“下午怎么没来？铜锣还是民兵扛走的。”他把一面小圆盾递过来，“又要出发了吧？这个收着，我以前用的，抗造。很多时候就靠它救命。”"
        call hagen_shield
    jump jungle_start

# 村口：进⑤丛林
label gate_enter:
    jump jungle_start

label jungle_todo:
    $ map_locked = False
    $ stop_ambience()
    nvl clear
    "（第一章到这里还没写完：⑤ 丛林待续。）"
    return
