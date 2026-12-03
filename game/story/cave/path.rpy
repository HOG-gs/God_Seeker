# 洞穴通道：蝙蝠、唱歌、四种走法。
# 地图节点：cave_path，入口 label：path_enter。
# 通向：外厅（hall_enter）；也能退回洞穴口（mouth_menu）。
# 写的 visited 标记：path.passed、path.bats.disturbed、path.sing.tried
# 写的变量：bones_state、bones_first、path_sing_count、hp、torch_lit
# 给出的线索：left_echo

# ---------- 洞穴通道 ----------
# 四种走法都通向外厅。唱歌留在通道里, 其他三种走完就离开这里。
# 蝙蝠被惊动后记在 visited 里, 外厅冲突再用它决定残骨是否提前苏醒。

label path_enter:

    if "path.passed" in visited:
        "通道里很安静。"
    elif "path.bats.disturbed" in visited:
        if torch_lit:
            "蝙蝠在通道里乱飞，翅膀不停擦过你的火把，挡住了去路。"
        else:
            "你什么也看不见，只听到蝙蝠在黑暗里乱飞，翅膀不时擦过你的脸。"
    elif torch_lit:
        "你向着洞穴深处望去，一片漆黑。火光照到头顶，密密麻麻的蝙蝠倒挂在石缝里，缩着不敢靠近。"
    else:
        "你向着洞穴深处望去，什么都看不见。只能感到头顶传来细碎的动静。"

    $ tag_performance = check_tag("performance", 12)
    # 摸黑往前冲也得看路
    $ tag_athletics = check_tag("athletics", 12, sight=True)
    $ tag_stealth = check_tag("stealth", 12)

    # 蝙蝠只会被惊动一次：没惊动时直接走就安全（火把让它们不敢靠近）；
    # 唱歌惊动之后, 只能跑过去或者潜行。走过一次以后就不用再选了。
    # 没有火把时不能大摇大摆走过去, 但还可以唱歌或者点左栏的“黑暗”把火把点上, 不会卡住。
    menu:
        "你要做什么？"

        "试着对里面唱歌 [tag_performance]" if "path.sing.tried" not in visited:
            $ visited.add("path.sing.tried")
            jump path_sing

        "举着火把走进去" if torch_lit and "path.passed" not in visited and "path.bats.disturbed" not in visited:
            "你举着火把，贴着石壁往里走。头顶的蝙蝠动了动，并没有理会你。"
            jump path_end

        "一股脑冲进去 [tag_athletics]" if "path.passed" not in visited and "path.bats.disturbed" in visited:
            call do_check("athletics", 12, partial=False, sight=True)
            $ check = _return

            if check["result"] == "fail":
                "笨手笨脚！"
                "你脚下一滑，肩膀重重撞在石壁上。"
                # 冲突外的伤最多扣到 1, 不会在这里倒下
                $ hp = max(hp - 3, 1)
                $ play_sfx("map_hurt.mp3")
                # 摔了一跤, 这导致之后的战斗处于后手
                $ bones_first = True
            else:
                "你鼓起劲不断向前，直到空间缓缓变大，光亮出现。"
            # 不管成没成功, 蝙蝠都跟着你涌进了外厅
            if torch_lit:
                "蝙蝠群追着你的火光，你们一同涌向深处。"
            else:
                "蝙蝠群在黑暗里裹着你，你们一同涌向深处。"
            # 骨堆还在沉睡才会被吵醒；已经打碎、劝回去的（比如先走侧道、从封印门那边来过外厅）不会再站起来
            if bones_state == "dormant":
                $ bones_state = "awake"
            jump path_end

        "试着伏下身子，慢慢摸进去 [tag_stealth]" if "path.passed" not in visited and "path.bats.disturbed" in visited:
            call do_check("stealth", 12, partial=False)
            $ check = _return
            if check["result"] == "fail":
                "伊斯平，小心！"
                "一块碎石从你手边滚了下去，又或者你踩到了树枝，蝙蝠群尖叫着朝深处涌去。"
                if bones_state == "dormant":
                    $ bones_state = "awake"
                $ bones_first = True
            else:
                "你伏低身子，一小步一小步，贴着地面从洞穴中摸了过去。"
            jump path_end

        # 蝙蝠乱飞时也可以先不过去, 回岩厅；以后再来还是要跑或者潜行
        "先不过去了，退回岩厅" if "path.passed" not in visited and "path.bats.disturbed" in visited:
            $ enter_location("cave_mouth")
            if torch_lit:
                "你护着火把退了回去。"
            else:
                "你摸着石壁退了回去。"
            "退缩也改变不了什么了，伊斯平。"
            jump mouth_menu

        "继续往里走" if "path.passed" in visited:
            jump path_end

        # 隐藏侧道：唱歌听出左边的回声才有。蝙蝠乱飞时也能推（草稿里选的 A）
        "顺着回声去推左边的墙" if has_clue("left_echo") and "path.side.opened" not in visited:
            $ visited.add("path.side.opened")
            $ play_sfx("door_open.mp3")
            "你摸到左边的石壁上有一道笔直的缝。用肩膀一顶，一块石板嗡嗡地向里转开了。"
            "后面是一条只容一人通过的窄道，弯弯曲曲地往上去了。"
            # ---- 改稿（30），旧稿注释在下面 ----
            # [改稿前] "运气真好！"
            "石板在你肩头往里让了一寸。一股凉风贴着脸钻出来。你朝那道缝轻轻哼了个音——对，刚才拐了弯的，就是这一声。"
            jump side_up

        "走进左边的侧道" if "path.side.opened" in visited:
            jump side_up

        # 不用地图的人也能回去；蝙蝠乱飞、还没走过时用上面那个“先不过去了”
        "往回走，回到岩厅" if not ("path.passed" not in visited and "path.bats.disturbed" in visited):
            $ enter_location("cave_mouth")
            jump mouth_menu

# 唱歌：成功就能接着唱, 失败或自己停下就结束；第一次成功时拿到线索。
# 不管怎么结束, 蝙蝠都已经被歌声惊动了。
#这里尝试加入吐槽视角，代表帕拉丁(版权原因)正在看着

label path_sing:
    # 唱歌时音乐停下：洞里只剩伊斯平的歌声（继续唱时再停一次也没关系）
    $ music_hush()
    # 灵感重掷只留给第一次；后面失败了就唱到这里
    call do_check("performance", 12, can_reroll=path_sing_count == 0, partial=False)
    $ check = _return
    if check["result"] != "success":
        "你的歌声嘈杂，太难听了伊斯平！看样子有什么生物被你惊动了！"
        jump path_sing_end

    $ path_sing_count += 1

    if path_sing_count == 1:
        "嘿，嘿，哟，嘿！"
        "你开始对着空洞洞的前方哼着毫无意义的前奏。你的歌声顺着通道滑进黑暗，回声却在左侧拐了个弯。"
        "唔姆，唔姆。左边的墙好像有点不对劲啊，伊斯平。"

        $ gain_clue("left_echo")
        $ sing_prompt = "还要继续歌唱吗？"

    elif path_sing_count == 2:
        "你是对你的歌喉很自信吗？已经唱到主歌了。"
        $ sing_prompt = "还要继续唱吗？"

    elif path_sing_count == 3:
        "嘿，吼，呼呼！"
        "已经到副歌了，你忘了你是来做什么的吗？"
        $ sing_prompt = "要伴随着歌声开始跳舞吗？"
    else:
        "你将学到的吟游诗人技艺全力施展，已经没有生物可以阻止你了。"
        # 正式版：这里可以放一个成就
        jump path_sing_end

    menu:
        "[sing_prompt]"

        "继续 [tag_performance]":
            jump path_sing

        "到此为止":
            "伊斯平，蝙蝠可分不清噪音和乐音啊。"
            nvl clear

label path_sing_end:
    $ play_sfx("bats.mp3")
    "头顶忽然炸开一阵翅膀拍打的声音，蝙蝠群惊飞起来，朝更深处涌去。"
    $ visited.add("path.bats.disturbed")
    if torch_lit:
        "翅膀迎面扑来，火苗被扇得东倒西歪。你赶紧侧身去护。"
        call do_check("acrobatics", 12, can_reroll=False, partial=False)
        $ check = _return
        if check["result"] == "success":
            "火苗缩了缩，但还好没有被蝙蝠影响到。"
        else:
            $ torch_lit = False
            "噗的一声，火把灭了。"
            "好极了，伊斯平。"
            call hint_dark
    # 已经走过通道、残骨还跪着：蝙蝠直接涌进外厅, 把它吵醒
    if "path.passed" in visited and bones_state == "dormant":
        $ bones_state = "awake"
        "你听到深处传来一阵骨头碰撞的声响。"
    # 唱完、蝙蝠闹完：洞穴曲慢慢回来
    $ music_resume()
    jump path_enter

label path_end:
    $ visited.add("path.passed")
    "你深吸一口气，走了进去。"
    $ enter_location("cave_hall")
    jump hall_enter
