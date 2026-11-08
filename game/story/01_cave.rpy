# 第一个场景：山洞入口

label cave_intro:
    scene black

    "洞口灌出的风又湿又冷, 你不由得打了个寒战。"
    "渔村节庆的篝火和歌声仿佛还在昨天。你拢紧了斗篷。"
    "你叫伊斯平, 是一名吟游诗人。"
    "有人穷尽一生, 只为讲好一个属于自己的故事。"
    "而你想要的更多：你要找到世界上更多的故事, 再把它们传唱到更远的地方去。"
    # 地图第一次出现：和提示同时淡入, 玩家一眼就知道它能点。之后一直挂着
    show screen left_panel
    with dissolve
    "(点击左侧地图的互动点以继续前行){nw}"
    window show
    
    call screen left_panel(choosing=True)
    show screen left_panel
    $ current_node = "cave_mouth"
    $ current_place = "洞穴口"
    "你虽然接手过一些任务, 但是像今天这样的, 还是第一次。你活动了一下握盾的手, 但愿身手还没有生疏。"
    "“但愿那个传说是真的……”你低声念叨着, 迈步走进黑暗。"

    # 开场独白结束, 翻页进入岩厅
    nvl clear

    # 进洞后的总览：玩家能看到的东西都在这里提一句, 菜单里的大类和它一一对应。
    "火把照亮了一片不大的岩厅。"
    "洞口立着一块半人高的石碑, 碑脚积着苔藓。"
    "石壁上布满刻痕, 几道黑色的裂纹从更深处爬出来。"
    "地上有一堆熄灭的篝火, 旁边倒着一根木杖。"
    "头顶不时传来翅膀扑动的声音, 水珠一滴一滴落下。"
    "再往前, 通道没入一片你的火光照不到的黑暗。"

# 每次调查完都回到这里, 所以总览描述不放在这个 label 里, 只说一句提示。
label cave_menu:
    menu:
        "你要做什么？"

        # 大类一直显示, 玩家可以反复回来看；换地点直接点左边地图（菜单出现时地图才能点）
        # 翻页规则：每个选项进去的第一行都是 nvl clear；同一个选项的结果文字在一页里累积
        # 临时测试入口, 提交前删掉
        "(测试)打残骨":
            nvl clear
            call battle("tainted_bones")
            "战斗结果：[_return]"
            jump cave_menu

        "石碑":
            nvl clear
            jump cave_stele

        "石壁":
            nvl clear
            jump cave_wall

        "往洞穴深处走":
            nvl clear
            "你握紧火把, 走进更深的黑暗。"
            # 洞穴通道第一次出现在地图上
            $ revealed.add("cave_path")
            $ current_node = "cave_path"
            $ current_place = "洞穴通道"
            jump cave_path

        "转身离开山洞":
            nvl clear
            jump cave_leave


# ---------- 石碑 ----------
# 选项不消失：第一次看给完整描述和线索, 再看只给一句回顾。

label cave_stele:
    menu:
        "你走到石碑前。"

        "端详碑上的图案":
            nvl clear
            if "stele_symbol" in visited:
                if has_clue("lightbearer_symbol"):
                    "那个被称作“驭光者”的图案。那道光芒依旧向上托举着, 上方的龙形模糊不清。"
                else:
                    "那道向上托举的光芒还在, 上方的龙形依旧模糊不清。"
            else:
                $ visited.add("stele_symbol")
                "碑面上方刻着一道喷发的光芒, 向上托举着什么。"
                "你的目光顺着光芒往上, 是一个被磨得不成样子的图案, 隐约是一条龙的形状。"

            # 历史或宗教还有一个能试, 才进入回想；否则直接回石碑菜单
            if (not has_clue("lightbearer_symbol") and "stele_recall_failed" not in visited) or (not has_clue("pilgrim_shrine") and "stele_faith_failed" not in visited):
                jump cave_stele_symbol
            else:
                jump cave_stele

        "拨开碑脚的苔藓":
            nvl clear

            if "stele_base" in visited:
                "苔藓下面只剩下几道钱币压出的印子。"
            else:
                $ visited.add("stele_base")
                "苔藓下面压着几枚锈蚀的铜币。"
                "嘿嘿嘿，还有意外收获。"
                "那是几枚陈旧的钱币，甚至有些锈迹已经与苔藓黏在了一起。你废了一点力气才全部拿出来。"
                "它们实在是太过陈旧，你只能从圆形的外表辨认出来它们作为钱币的身份。很显然，在这个时代是完全没有任何用了。"
                "真可惜！"
                $ gain_item("old_coins", 3)
            jump cave_stele

        "先不看了":
            nvl clear
            jump cave_menu

label cave_stele_symbol:
    $ tag_history = check_tag("history", 12)
    $ tag_religion = check_tag("religion", 12)


    menu:
        # 两个检定各管各的：历史读出称号, 宗教读出用途；各自成功或失败后消失
        "回想在哪里见过它 [tag_history]" if not has_clue("lightbearer_symbol") and "stele_recall_failed" not in visited:
            nvl clear
            call do_check("history", 12)
            $ check = _return
            if check["result"] == "success":
                '你想起了曾经读过的一本古籍残页, 书上称它为"驭光者"'
                "或许这个图案和这个名字有什么关联？"
                $ gain_clue("lightbearer_symbol")
                if check["natural"] == 20:
                    "你想起了一个书页角落的名字, 艾{w}恩{w}葛朗德"
            elif check["result"] == "cost":
                '"光", 在你的脑中一闪而过'
                $ visited.add("stele_recall_failed")
            else:
                "绞尽脑汁, 但是你什么也没想起来"
                $ visited.add("stele_recall_failed")
            jump cave_stele

        "琢磨这块碑是做什么用的 [tag_religion]" if not has_clue("pilgrim_shrine") and "stele_faith_failed" not in visited:
            nvl clear
            call do_check("religion", 12)
            $ check = _return
            if check["result"] == "success":
                "图案刻的高度, 正好是一个跪着的人抬头能看到的位置。"
                "似乎被用作进行某种仪式。"
                $ gain_clue("pilgrim_shrine")
                if check["natural"] == 20:
                    "灵光一现, 你得到了一个名字, 艾{w}恩{w}葛朗德"
            elif check["result"] == "cost":
                "碑前那块地面看起来比别处平整得多。"
                $ visited.add("stele_faith_failed")
            else:
                "你对古人的仪式所知太少, 看不出什么名堂"
                $ visited.add("stele_faith_failed")
            jump cave_stele
        "不去想了":
            nvl clear
            jump cave_stele


# ---------- 石壁 ----------
# 目前只有刻痕；裂纹、水痕、向上爬之后再加。

label cave_wall:
    if "wall_near" not in visited:
        $ visited.add("wall_near")
        "石面粗糙潮湿, 一道道水痕从高处淌下来。"
        "齐胸的高度刻满了划痕, 几道黑色的裂纹从洞穴深处爬过来, 钻进划痕之间。"

    menu:
        "你站在石壁前。"

        "尝试辨认墙上的刻痕":
            nvl clear
            jump cave_carving

        "先不看了":
            nvl clear
            jump cave_menu


# 刻痕分两步：
#   第一步：察觉、调查都能读出祷文第一句, 读法不同（察觉靠火光斜照, 调查靠推敲笔画）。
#           两个选项各试一次, 互不影响：先成功的那个读出祷文；
#           已经读出祷文后再试另一个, 给它自己角度的补充信息（察觉看到新刻痕, 调查看出很多人刻过）。
#   第二步：读出了文字、又认得石碑上的“驭光者”图案, 才解锁“已知”选项, 发现两者有关。
# 祷文 PRAYER_1 定义在 systems/clues.rpy, 线索日志也要用它。

label cave_carving:
    if "carving" not in visited:
        $ visited.add("carving")
        "划痕深浅不一, 有些已经被水磨平了, 乍看像是随手乱刻的。"
    elif has_clue("prayer_first"):
        "划痕没有任何变化, 你现在已经能背诵出来了。"
    else:
        "还是那片杂乱的划痕。"

# 选项结果回到这里, 不再重复入口描写
label cave_carving_menu:
    $ tag_perception = check_tag("perception", 12)
    $ tag_investigation = check_tag("investigation", 12)

    menu:
        # 每个技能只试一次, 成败都记下；灵感重掷就是第二次机会
        "察看划痕有没有规律 [tag_perception]" if "carving_look" not in visited:
            nvl clear
            $ visited.add("carving_look")
            call do_check("perception", 12, partial=False)
            $ check = _return
            if check["result"] == "success":
                if not has_clue("prayer_first"):
                    # 先读出祷文
                    "你把火把斜举到石壁一侧。光贴着石面照过去, 深一些的笔画投下了细细的影子。"
                    "杂乱的划痕里, 浮出了一行字。"
                    "[PRAYER_1]"
                    "你把这句话默念了几遍, 记住了。"
                    $ gain_clue("prayer_first")
                    if check["natural"] == 20:
                        "有几道笔画的边缘还很锋利, 石屑都没被水冲掉。有人不久前来过, 顺着旧刻痕描了一遍。"
                        # 篝火那边也能得到同一条线索, gain_clue 自己会查重
                        $ gain_clue("forerunner")
                else:
                    # 已经读出祷文：察觉的补充角度是新刻痕
                    "你已经认得这行字了, 这回把火把凑近, 看的是刻痕本身。"
                    "有几道笔画的边缘还很锋利, 石屑都没被水冲掉。有人不久前来过, 顺着旧刻痕描了一遍。"
                    $ gain_clue("forerunner")
                    if check["natural"] == 20:
                        "描过的笔画底下沾着一点煤灰, 似乎和地上那堆篝火的颜色一样。"
            else:
                "划痕太多太乱, 你看得眼睛发酸, 也没看出什么。"
            jump cave_carving_menu

        "试着读出这些字 [tag_investigation]" if "carving_read" not in visited:
            nvl clear
            $ visited.add("carving_read")
            call do_check("investigation", 12)
            $ check = _return
            if check["result"] == "success":
                if not has_clue("prayer_first"):
                    # 先读出祷文
                    "你顺着划痕的间距一笔一笔拼下去。这不是乱刻的, 是一行用古体写下的字。"
                    "[PRAYER_1]"
                    "你把这句话默念了几遍, 记住了。"
                    $ gain_clue("prayer_first")
                    if check["natural"] == 20:
                        "同样的字句在墙上重复了很多遍, 笔迹各不相同。不止一个人在这里刻下过它。"
                else:
                    # 已经读出祷文：调查的补充角度是刻的人很多
                    "你已经认得这行字了, 这回你尝试顺着整面墙比对下去。"
                    "事实上，同样的字句在墙上重复了很多遍, 笔迹各不相同。看样子，不止一个人在这里刻下过它。"
                    if check["natural"] == 20:
                        "越往下的刻痕越旧, 而越往上的越新, 这一面墙似乎有些年月了。"
                        "传说或许是真的？可恶，我还以为我是第一个，或者至少是第二个！"
            elif check["result"] == "cost":
                "你拼出了几个字, 却连不成句子。"
            else:
                "这些划痕在你眼里始终只是划痕。"
            jump cave_carving_menu

        # 线索解锁：读出了字句, 又认得石碑上的“驭光者”图案
        "{color=#e8c170}【已知】{/color}对照石碑上那个“驭光者”的图案, 再读一遍" if has_clue("prayer_first") and has_clue("lightbearer_symbol") and not has_clue("prayer_lightbearer"):
            nvl clear
            "你忽然注意到, 这行字的开头, 刻着和石碑上一样的那道光芒。"
            "其实，这段文字，和刚刚那个图案有一些联系？"
            $ gain_clue("prayer_lightbearer")
            jump cave_carving_menu

        "不看了":
            nvl clear
            jump cave_wall


# ---------- 洞穴通道 ----------
# 四种走法都通向外厅。唱歌留在通道里, 其他三种走完就离开这里。
# 蝙蝠被惊动后记在 visited 里, 外厅冲突再用它决定残骨是否提前苏醒。

label cave_path:

    if "path_passed" in visited:
        "通道里很安静。"
    elif "bats_disturbed" in visited:
        "蝙蝠在通道里乱飞, 翅膀不停擦过你的火把, 挡住了去路。"
    else:
        "你向着洞穴深处望去, 一片漆黑。"
        "火光照到头顶, 密密麻麻的蝙蝠倒挂在石缝里, 缩着不敢靠近。"

    $ tag_performance = check_tag("performance", 12)
    $ tag_athletics = check_tag("athletics", 12)
    $ tag_stealth = check_tag("stealth", 12)

    # 蝙蝠只会被惊动一次：没惊动时直接走就安全（火把让它们不敢靠近）；
    # 唱歌惊动之后, 只能跑过去或者潜行。走过一次以后就不用再选了。
    menu:
        "你要做什么？"

        "试着对里面唱歌 [tag_performance]" if "path_sang" not in visited:
            nvl clear
            $ visited.add("path_sang")
            jump cave_path_sing

        "举着火把走进去" if "path_passed" not in visited and "bats_disturbed" not in visited:
            nvl clear
            "你举着火把, 贴着石壁往里走。头顶的蝙蝠动了动, 并没有理会你。"
            jump cave_path_end

        "一股脑冲进去 [tag_athletics]" if "path_passed" not in visited and "bats_disturbed" in visited:
            nvl clear
            call do_check("athletics", 12)
            $ check = _return

            if check["result"] == "fail":
                "笨手笨脚！"
                "你脚下一滑, 肩膀重重撞在石壁上。"
                $ hp -= 3
                # 摔了一跤, 这导致之后的战斗处于后手
                $ bones_first = True
            else:
                "你鼓起劲不断向前，直到空间缓缓变大，光亮出现。"
            # 不管成没成功, 蝙蝠都跟着你涌进了外厅
            "蝙蝠群追着你的火光, 你们一同涌向深处。"
            $ bones_state = "awake"
            jump cave_path_end

        "试着伏下身子, 慢慢摸进去 [tag_stealth]" if "path_passed" not in visited and "bats_disturbed" in visited:
            nvl clear
            call do_check("stealth", 12)
            $ check = _return
            if check["result"] == "fail":
                "伊斯平，小心！"
                "一块碎石从你手边滚了下去，又或者你猜到了树枝, 蝙蝠群尖叫着朝深处涌去。"
                $ bones_state = "awake"
                $ bones_first = True
            else:
                "你伏低身子,一小步一小步，贴着地面从洞穴中摸了过去。"
            jump cave_path_end

        # 蝙蝠乱飞时也可以先不过去, 回岩厅；以后再来还是要跑或者潜行
        "先不过去了, 退回岩厅" if "path_passed" not in visited and "bats_disturbed" in visited:
            nvl clear
            $ current_node = "cave_mouth"
            $ current_place = "洞穴口"
            "你护着火把退了回去。"
            "退缩也改变不了什么了，伊斯平。"
            jump cave_menu

        "继续往里走" if "path_passed" in visited:
            nvl clear
            jump cave_path_end

# 唱歌：成功就能接着唱, 失败或自己停下就结束；第一次成功时拿到线索。
# 不管怎么结束, 蝙蝠都已经被歌声惊动了。
#这里尝试加入吐槽视角，代表帕拉丁(版权原因)正在看着

label cave_path_sing:
    # 灵感重掷只留给第一次；后面失败了就唱到这里
    call do_check("performance", 12, can_reroll=path_sing_count == 0, partial=False)
    $ check = _return
    if check["result"] != "success":
        "你的歌声嘈杂，太难听了伊斯平！看样子有什么生物被你惊动了！"
        jump cave_path_sing_end

    $ path_sing_count += 1

    if path_sing_count == 1:
        "嘿，嘿，哟，嘿！"
        "你开始对着空洞洞的前方哼着毫无意义的前奏。"
        "你的歌声顺着通道滑进黑暗, 回声却在左侧拐了个弯。"
        "唔姆，唔姆。左边的墙好像有点不对劲啊，伊斯平。"

        $ gain_clue("left_echo")
        $ sing_prompt = "还要继续歌唱吗？"

    elif path_sing_count == 2:
        "你是对你的歌喉很自信吗？已经唱到主歌了。"
        $ sing_prompt = "还要继续唱吗？"

    elif path_sing_count == 3:
        "嘿，吼，呼呼，"
        "已经到副歌了，你忘了你是来做什么的吗？"
        $ sing_prompt = "要伴随着歌声开始跳舞吗?"
    else:
        "你将学到的吟游诗人技艺全力施展，已经没有生物可以阻止你了。"
        # 正式版：这里可以放一个成就
        jump cave_path_sing_end

    menu:
        "[sing_prompt]"

        "继续 [tag_performance]":
            nvl clear
            jump cave_path_sing

        "到此为止":
            "伊斯平，蝙蝠可分不清噪音和乐音啊。"
            nvl clear

label cave_path_sing_end:
    "头顶忽然炸开一阵翅膀拍打的声音, 蝙蝠群惊飞起来, 朝更深处涌去。"
    $ visited.add("bats_disturbed")
    # 已经走过通道、残骨还跪着：蝙蝠直接涌进外厅, 把它吵醒
    if "path_passed" in visited and bones_state == "dormant":
        $ bones_state = "awake"
        "你听到深处传来一阵骨头碰撞的声响。"
    jump cave_path

label cave_path_end:
    $ visited.add("path_passed")
    "你深吸一口气, 走了进去。"
    "（未完待续：外厅）"
    return


# ---------- 离开：直接结束游戏 ----------

label cave_leave:
    menu:
        "真的要就这样离开吗？"

        "还真是":
            nvl clear
            "你在洞口站了很久, 最后还是转过身去。"
            "也许有些传说, 就该一直只是传说。"
            "【结局：未曾踏入】"
            return

        "还是算了":
            nvl clear
            jump cave_menu
