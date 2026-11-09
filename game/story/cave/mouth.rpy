# 洞穴口（岩厅）：开场、石碑、石壁刻痕、离开山洞。
# 地图节点：cave_mouth，入口 label：mouth_menu（开场 mouth_intro 走完后落到这里）。
# 通向：洞穴通道（path_enter）。
# 写的 visited 标记：mouth.stele.looked / history_failed / religion_failed，mouth.moss.searched，
#   mouth.wall.seen，mouth.carving.seen / perception_tried / investigation_tried
# 给出的线索：lightbearer_symbol、pilgrim_shrine、prayer_first、prayer_lightbearer、forerunner
# 给出的道具：old_coins

label mouth_intro:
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
    $ enter_location("cave_mouth")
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
label mouth_menu:
    menu:
        "你要做什么？"

        # 大类一直显示, 玩家可以反复回来看；换地点直接点左边地图（菜单出现时地图才能点）
        # 翻页规则：选完自动翻页（见 map_menu）；同一个选项的结果文字在一页里累积
        "石碑":
            jump mouth_stele

        "石壁":
            jump mouth_wall

        "往洞穴深处走":
            "你握紧火把, 走进更深的黑暗。"
            # 进入通道, 它也随之出现在地图上
            $ enter_location("cave_path")
            jump path_enter

        "转身离开山洞":
            jump mouth_leave


# ---------- 石碑 ----------
# 选项不消失：第一次看给完整描述和线索, 再看只给一句回顾。

label mouth_stele:
    menu:
        "你走到石碑前。"

        "端详碑上的图案":
            if "mouth.stele.looked" in visited:
                if has_clue("lightbearer_symbol"):
                    "那个被称作“驭光者”的图案。那道光芒依旧向上托举着, 上方的龙形模糊不清。"
                else:
                    "那道向上托举的光芒还在, 上方的龙形依旧模糊不清。"
            else:
                $ visited.add("mouth.stele.looked")
                "碑面上方刻着一道喷发的光芒, 向上托举着什么。"
                "你的目光顺着光芒往上, 是一个被磨得不成样子的图案, 隐约是一条龙的形状。"

            # 历史或宗教还有一个能试, 才进入回想；否则直接回石碑菜单
            if (not has_clue("lightbearer_symbol") and "mouth.stele.history_failed" not in visited) or (not has_clue("pilgrim_shrine") and "mouth.stele.religion_failed" not in visited):
                jump mouth_stele_symbol
            else:
                jump mouth_stele

        "拨开碑脚的苔藓":

            if "mouth.moss.searched" in visited:
                "苔藓下面只剩下几道钱币压出的印子。"
            else:
                $ visited.add("mouth.moss.searched")
                "苔藓下面压着几枚锈蚀的铜币。"
                "嘿嘿嘿，还有意外收获。"
                "那是几枚陈旧的钱币，甚至有些锈迹已经与苔藓黏在了一起。你废了一点力气才全部拿出来。"
                "它们实在是太过陈旧，你只能从圆形的外表辨认出来它们作为钱币的身份。很显然，在这个时代是完全没有任何用了。"
                "真可惜！"
                $ gain_item("old_coins", 3)
            jump mouth_stele

        "先不看了":
            jump mouth_menu

label mouth_stele_symbol:
    $ tag_history = check_tag("history", 12)
    $ tag_religion = check_tag("religion", 12)


    menu:
        # 两个检定各管各的：历史读出称号, 宗教读出用途；各自成功或失败后消失
        "回想在哪里见过它 [tag_history]" if not has_clue("lightbearer_symbol") and "mouth.stele.history_failed" not in visited:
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
                $ visited.add("mouth.stele.history_failed")
            else:
                "绞尽脑汁, 但是你什么也没想起来"
                $ visited.add("mouth.stele.history_failed")
            jump mouth_stele

        "琢磨这块碑是做什么用的 [tag_religion]" if not has_clue("pilgrim_shrine") and "mouth.stele.religion_failed" not in visited:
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
                $ visited.add("mouth.stele.religion_failed")
            else:
                "你对古人的仪式所知太少, 看不出什么名堂"
                $ visited.add("mouth.stele.religion_failed")
            jump mouth_stele
        "不去想了":
            jump mouth_stele


# ---------- 石壁 ----------
# 目前只有刻痕；裂纹、水痕、向上爬之后再加。

label mouth_wall:
    if "mouth.wall.seen" not in visited:
        $ visited.add("mouth.wall.seen")
        "石面粗糙潮湿, 一道道水痕从高处淌下来。"
        "齐胸的高度刻满了划痕, 几道黑色的裂纹从洞穴深处爬过来, 钻进划痕之间。"

    menu:
        "你站在石壁前。"

        "尝试辨认墙上的刻痕":
            jump mouth_carving

        "先不看了":
            jump mouth_menu


# 刻痕分两步：
#   第一步：察觉、调查都能读出祷文第一句, 读法不同（察觉靠火光斜照, 调查靠推敲笔画）。
#           两个选项各试一次, 互不影响：先成功的那个读出祷文；
#           已经读出祷文后再试另一个, 给它自己角度的补充信息（察觉看到新刻痕, 调查看出很多人刻过）。
#   第二步：读出了文字、又认得石碑上的“驭光者”图案, 才解锁“已知”选项, 发现两者有关。
# 祷文 PRAYER_1 定义在 systems/clues.rpy, 线索日志也要用它。

label mouth_carving:
    if "mouth.carving.seen" not in visited:
        $ visited.add("mouth.carving.seen")
        "划痕深浅不一, 有些已经被水磨平了, 乍看像是随手乱刻的。"
    elif has_clue("prayer_first"):
        "划痕没有任何变化, 你现在已经能背诵出来了。"
    else:
        "还是那片杂乱的划痕。"

# 选项结果回到这里, 不再重复入口描写
label mouth_carving_menu:
    $ tag_perception = check_tag("perception", 12)
    $ tag_investigation = check_tag("investigation", 12)

    menu:
        # 每个技能只试一次, 成败都记下；灵感重掷就是第二次机会
        "察看划痕有没有规律 [tag_perception]" if "mouth.carving.perception_tried" not in visited:
            $ visited.add("mouth.carving.perception_tried")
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
            jump mouth_carving_menu

        "试着读出这些字 [tag_investigation]" if "mouth.carving.investigation_tried" not in visited:
            $ visited.add("mouth.carving.investigation_tried")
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
            jump mouth_carving_menu

        # 线索解锁：读出了字句, 又认得石碑上的“驭光者”图案
        "{color=#e8c170}【已知】{/color}对照石碑上那个“驭光者”的图案, 再读一遍" if has_clue("prayer_first") and has_clue("lightbearer_symbol") and not has_clue("prayer_lightbearer"):
            "你忽然注意到, 这行字的开头, 刻着和石碑上一样的那道光芒。"
            "其实，这段文字，和刚刚那个图案有一些联系？"
            $ gain_clue("prayer_lightbearer")
            jump mouth_carving_menu

        "不看了":
            jump mouth_wall


# ---------- 离开：直接结束游戏 ----------

label mouth_leave:
    menu:
        "真的要就这样离开吗？"

        "还真是":
            "你在洞口站了很久, 最后还是转过身去。"
            "也许有些传说, 就该一直只是传说。"
            "【结局：未曾踏入】"
            return

        "还是算了":
            jump mouth_menu
