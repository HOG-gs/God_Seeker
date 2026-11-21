# 洞穴口（岩厅）：开场、石碑、石壁（含攀爬）、篝火、离开山洞。
# 地图节点：cave_mouth，入口 label：mouth_menu（开场 mouth_intro 走完后落到这里）。
# 通向：洞穴通道（path_enter）、洞顶（top_enter, 爬上去才出现）。
# 写的 visited 标记：mouth.stele.looked / history_failed / religion_failed，mouth.moss.searched，
#   mouth.wall.seen，mouth.carving.seen / perception_tried / investigation_tried，
#   mouth.camp.seen，mouth.fire.searched，mouth.pack.searched / investigation_tried，mouth.ash.survival_tried，
#   mouth.staff.looked / taken，mouth.water.perception_tried / traced
# 读写的变量：torch_lit、light_shown、inspiration、hp
# 给出的线索：lightbearer_symbol、pilgrim_shrine、prayer_first、prayer_lightbearer、forerunner
# 给出的道具：pendant（开场就有）、old_coins、wood、rations、coins、pilgrim_staff

label mouth_intro:
    scene black
    # 顶部状态栏一直挂着（以前在 start 里显示, 现在由各自的开场决定什么时候淡入）
    show screen status_bar
    with dissolve

    # 从渔村一路过来（⑥, 作者已定）：不再重新介绍伊斯平和吊坠, 第一章都交代过了；口子丛林最后已经写过, 这里不重复
    if from_village():
        "洞里灌出来的风又湿又冷。昨晚的篝火和歌声还在耳朵里。"
        "胸口的吊坠又有点发烫，像是催促着你向前。"
    else:
        "洞口灌出的风又湿又冷，你不由得打了个寒战。渔村节庆的篝火和歌声仿佛还在昨天。你拢紧了斗篷。"
        "你叫伊斯平，是一名吟游诗人。有人穷尽一生，只为讲好一个属于自己的故事。而你想要的更多：你要找到世界上更多的故事，再把它们传唱到更远的地方去。"
        "你带着小时候一个老头送给你的奇特吊坠。你一直把它当作护身符带在身上，希望它能给你带来好运。"
    # 吊坠一开始就在随身物品里, 不弹“获得了”的提示
    $ inventory["pendant"] = 1
    # 开局穿戴的装备（第一章从渔村来的话已经有了, 这里再写一次也一样）
    $ inventory["longsword"] = 1
    $ inventory["small_shield"] = 1
    $ inventory["travel_armor"] = 1
    $ bag_unlocked = True
    # 灵感：山洞里一直显示（从渔村来的话, 丛林里第一次重掷时已经打开了）
    $ insp_shown = True
    # 地图第一次出现：和提示同时淡入, 玩家一眼就知道它能点。之后一直挂着
    show screen left_panel
    with dissolve
    # 洞前还是提醒一次点左边（作者已定, 2026-11-20：从渔村过来也要）
    $ visited.add("hint.map")
    "{size=-6}{color=#9a8f7e}（点击左侧地图的互动点以继续前行）{/color}{/size}{nw}"
    window show
    
    call screen left_panel(choosing=True)
    show screen left_panel
    $ enter_location("cave_mouth")
    if from_village():
        # 追人的心情（作者已定）
        "“那家伙就在里面了。”你活动了一下握盾的手，迈步走进黑暗。"
    else:
        "你虽然接手过一些任务，但是像今天这样的，还是第一次。你活动了一下握盾的手，但愿身手还没有生疏。"
        "“希望那个传说是真的……”你低声念叨着，迈步走进黑暗。"

    # 开场独白结束, 翻页进入岩厅
    nvl clear

    # 火把亮起：左边地图变亮, 状态栏同时出现光亮图标
    $ torch_lit = True
    $ light_shown = True
    with dissolve

    # 进洞后的总览：玩家能看到的东西都在这里提一句, 菜单里的大类和它一一对应。
    "火把照亮了一片不大的岩厅。洞口立着一块半人高的石碑，碑脚积着苔藓。石壁上布满刻痕。地上有一堆熄灭的篝火，旁边插着一根手杖。远处不时传来翅膀扑动的声音，水珠一滴一滴落下。再往前，通道没入一片你的火光照不到的黑暗。"

# 每次调查完都回到这里, 所以总览描述不放在这个 label 里, 只说一句提示。
label mouth_menu:
    $ hub_stele = hub_text("mouth.stele")
    $ hub_wall = hub_text("mouth.wall")
    $ hub_camp = hub_text("mouth.camp")

    menu:
        "你要做什么？"

        # 大类一直显示, 玩家可以反复回来看；换地点直接点左边地图（菜单出现时地图才能点）
        # 翻页规则：选完自动翻页（见 map_menu）；同一个选项的结果文字在一页里累积
        "[hub_stele]":
            jump mouth_stele

        "[hub_wall]":
            jump mouth_wall

        "[hub_camp]":
            jump mouth_camp

        "往洞穴深处走":
            if torch_lit:
                "你握紧火把，走进更深的黑暗。"
            else:
                
                "你扶着石壁，尝试摸进更深，更深邃的黑暗。"
            # 进入通道, 它也随之出现在地图上
            $ enter_location("cave_path")
            jump path_enter

        "转身离开山洞":
            jump mouth_leave


# ---------- 石碑 ----------
# 选项不消失：第一次看给完整描述和线索, 再看只给一句回顾。

# 标题只在进来时说一次（{nw} 不用多点一下）；结果回到 _menu, 下面直接接选项, 不翻页。石壁、篝火、手杖同样
label mouth_stele:
    $ visited.add("mouth.stele.visited")
    "你走到石碑前。{nw}"

label mouth_stele_menu:
    menu:
        "端详碑上的图案":
            if "mouth.stele.looked" in visited:
                if has_clue("lightbearer_symbol"):
                    "那个被称作“驭光者”的图案。那道光芒依旧向上托举着，上方的龙形模糊不清。"
                else:
                    "那道向上托举的光芒还在，上方的龙形依旧模糊不清。"
            else:
                $ visited.add("mouth.stele.looked")
                "碑面上方刻着一道喷发的光芒，向上托举着什么。你的目光顺着光芒往上，是一个被磨得不成样子的图案，隐约是一条龙的形状。"

            # 历史或宗教还有一个能试, 才进入回想；否则直接回石碑菜单
            if (not has_clue("lightbearer_symbol") and "mouth.stele.history_failed" not in visited) or (not has_clue("pilgrim_shrine") and "mouth.stele.religion_failed" not in visited):
                jump mouth_stele_symbol
            else:
                jump mouth_stele_menu

        "拨开碑脚的苔藓":

            if "mouth.moss.searched" in visited:
                "苔藓下面只剩下几道钱币压出的印子。"
            else:
                $ visited.add("mouth.moss.searched")
                "苔藓下面压着几枚锈蚀的铜币。"
                "嘿嘿嘿，还有意外收获。"
                "那是几枚陈旧的钱币，甚至有些锈迹已经与苔藓黏在了一起。你费了一点力气才全部拿出来。它们实在是太过陈旧，你只能从圆形的外表辨认出来它们作为钱币的身份。很显然，在这个时代是完全没有任何用了。"
                "真可惜！"
                $ gain_item("old_coins", 3)
            jump mouth_stele_menu

        "先不看了":
            jump mouth_menu

label mouth_stele_symbol:
    $ tag_history = check_tag("history", 12)
    # 看图案刻的高度, 要用眼睛；回想靠的是记忆, 不用
    $ tag_religion = check_tag("religion", 12, sight=True)


    menu:
        # 两个检定各管各的：历史读出称号, 宗教读出用途；各自成功或失败后消失
        "回想在哪里见过它 [tag_history]" if not has_clue("lightbearer_symbol") and "mouth.stele.history_failed" not in visited:
            call do_check("history", 12, partial=True)
            $ check = _return
            if check["result"] == "success":
                "你想起了曾经读过的一本古籍残页，书上称它为“驭光者”。"
                "或许这个图案和这个名字有什么关联？"
                $ gain_clue("lightbearer_symbol")
                if check["natural"] == 20:
                    "你想起了一个书页角落的名字，艾{w}恩{w}葛朗德。"
            elif check["result"] == "cost":
                "“光”，在你的脑中一闪而过。"
                $ visited.add("mouth.stele.history_failed")
            else:
                "绞尽脑汁，但是你什么也没想起来。"
                $ visited.add("mouth.stele.history_failed")
            jump mouth_stele_menu

        "琢磨这块碑是做什么用的 [tag_religion]" if not has_clue("pilgrim_shrine") and "mouth.stele.religion_failed" not in visited:
            call do_check("religion", 12, sight=True, partial=True)
            $ check = _return
            if check["result"] == "success":
                "图案刻的高度，正正好好是一个跪着的人抬头能看到的位置。似乎被用作进行某种仪式。"
                $ gain_clue("pilgrim_shrine")
                if check["natural"] == 20:
                    "灵光一现，你得到了一个名字，艾{w}恩{w}葛朗德。"
            elif check["result"] == "cost":
                "碑前那块地面看起来比别处平整得多。"
                $ visited.add("mouth.stele.religion_failed")
            else:
                "你对古人的仪式所知太少，看不出什么名堂。"
                $ visited.add("mouth.stele.religion_failed")
            jump mouth_stele_menu
        "不去想了":
            jump mouth_stele


# ---------- 石壁 ----------
# 刻痕, 以及顺着水痕发现平台、爬上洞顶。

label mouth_wall:
    $ visited.add("mouth.wall.visited")
    if "mouth.wall.seen" not in visited:
        $ visited.add("mouth.wall.seen")
        "石面粗糙潮湿，一道道水痕从高处淌下来。齐胸的高度刻满了划痕。"

    "你站在石壁前。{nw}"

label mouth_wall_menu:
    $ tag_perception = check_tag("perception", 12)
    $ tag_athletics = check_tag("athletics", 12, sight=True)

    menu:
        "尝试辨认墙上的刻痕":
            jump mouth_carving

        # 察觉成功才看得到平台, 才能爬。只能试一次, 黑暗时看不清, 也不算试过。
        "顺着水痕向上看 [tag_perception]" if "mouth.water.perception_tried" not in visited:
            if not torch_lit:
                "太黑了，你只听得见水滴落下的声音。"
                "如果点起火把的话……"
            else:
                $ visited.add("mouth.water.perception_tried")
                call do_check("perception", 12, partial=False)
                $ check = _return
                if check["result"] == "success":
                    $ visited.add("mouth.water.traced")
                    "水滴把地上砸出了一个浅坑。于是，你顺着石壁上的水痕往上看。在左上方火光快照不到的地方，有一块突出来的黑影。像是个平台。这堵墙凹凸不平，也许能爬上去。"
                    "这值得一试吗？伊斯平。"
                else:

                    "水痕一路往上，没入火光照不到的地方。看不清楚就算了，伊斯平。"
            jump mouth_wall_menu

        "爬上去 [tag_athletics]" if "mouth.water.traced" in visited and "cave_top" not in revealed:
            jump mouth_climb

        "先不看了":
            jump mouth_menu

# 攀爬不能花灵感重掷。失败可以再试, 摔下来有一次特技机会不受伤。
# 这里的伤最多扣到 1, 不会在冲突外倒下。
label mouth_climb:
    call do_check("athletics", 12, can_reroll=False, sight=True, partial=True)
    $ check = _return
    if check["result"] == "fail":
        "你爬到一半，突然脚下一滑，整个人往下掉。"
        call do_check("acrobatics", 10, can_reroll=False, partial=False)
        $ check = _return
        if check["result"] == "success":
            "你在半空扭过身，顺势在落地时滚了一圈。这实在是太帅了，甚至想要唱上两句。"
            "令吾惊叹。"
        else:
            $ hp = max(hp - 3, 1)
            $ play_sfx("map_hurt.mp3")
            "可恶。"
            "我的背！"
            "你结结实实地摔在地上，甚至感觉不到自己的后背了。"
        jump mouth_wall_menu

    if check["result"] == "cost":
        $ hp = max(hp - 1, 1)
        $ play_sfx("map_hurt.mp3")
        "有时候可以不用这么强行。"
        "你总算爬了上去，代价是你的手掌和膝盖都磨出了口子。但是问题不大。"
    else:
        "你扒着石缝一路往上，比想象中轻松。"
        "伊斯平，看样子你的锻炼没有白费！"
    $ enter_location("cave_top")
    jump top_enter


# 刻痕分两步：
#   第一步：察觉、调查都能读出祷文第一句, 读法不同（察觉靠火光斜照, 调查靠推敲笔画）。
#           两个选项各试一次, 互不影响：先成功的那个读出祷文；
#           已经读出祷文后再试另一个, 给它自己角度的补充信息（察觉看到新刻痕, 调查看出很多人刻过）。
#   第二步：读出了文字、又认得石碑上的“驭光者”图案, 才解锁“已知”选项, 发现两者有关。
# 祷文 PRAYER_1 定义在 systems/clues.rpy, 线索日志也要用它。

label mouth_carving:
    if "mouth.carving.seen" not in visited:
        $ visited.add("mouth.carving.seen")
        "划痕深浅不一，有些已经被水磨平了，乍看像是随手乱刻的。"
    elif has_clue("prayer_first"):
        "划痕没有任何变化，你现在已经能背诵出来了。"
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
                    if torch_lit:
                        "你把火把斜举到石壁一侧。光贴着石面照过去，深一些的笔画投下了细细的影子。"
                    else:
                        "你把脸贴近石壁，借着洞口漏进来的一点微光，努力看着这些笔画。"
                    "杂乱的划痕里，浮出了一行字。"
                    "[PRAYER_1]"
                    call mouth_prayer_realize
                    $ gain_clue("prayer_first")
                    if check["natural"] == 20:
                        "有几道笔画的边缘还很锋利，石屑都没被水冲掉。有人不久前来过，顺着旧刻痕描了一遍。"
                        # 篝火那边也能得到同一条线索, gain_clue 自己会查重
                        $ gain_clue("forerunner")
                else:
                    # 已经读出祷文：察觉的补充角度是新刻痕
                    if torch_lit:
                        "你已经认得这行字了，这回把火把凑近，看的是刻痕本身。"
                    else:
                        "你已经认得这行字了，不过你还是用手指顺着摸过去，再凑近看了看。"
                    "有几道笔画的边缘还很锋利，石屑都没被水冲掉。有人不久前来过，顺着旧刻痕描了一遍。"
                    $ gain_clue("forerunner")
                    if check["natural"] == 20:
                        "描过的笔画底下沾着一点煤灰，似乎和地上那堆篝火的颜色一样。"
            else:
                "划痕太多太乱，你看得眼睛发酸，也没看出什么。"
            jump mouth_carving_menu

        "试着读出这些字 [tag_investigation]" if "mouth.carving.investigation_tried" not in visited:
            $ visited.add("mouth.carving.investigation_tried")
            call do_check("investigation", 12, partial=True)
            $ check = _return
            if check["result"] == "success":
                if not has_clue("prayer_first"):
                    # 先读出祷文
                    "你顺着划痕的间距一笔一笔拼下去。这好像是一行用古体写下的字。"
                    "[PRAYER_1]"
                    call mouth_prayer_realize
                    $ gain_clue("prayer_first")
                    if check["natural"] == 20:
                        "同样的字句在墙上重复了很多遍，笔迹各不相同。不止一个人在这里刻下过它。"
                else:
                    # 已经读出祷文：调查的补充角度是刻的人很多
                    "你已经认得这行字了，这回你尝试顺着整面墙比对下去。事实上，同样的字句在墙上重复了很多遍，笔迹各不相同。看样子，不止一个人在这里刻下过它。"
                    if check["natural"] == 20:
                        "越往下的刻痕越旧，而越往上的越新，这一面墙似乎有些年月了。"
                        "传说或许是真的？可恶，我还以为我是第一个，或者至少是第二个！"
            elif check["result"] == "cost":
                "你拼出了几个字，却连不成句子。"
            else:
                "这些划痕在你眼里始终只是划痕。"
            jump mouth_carving_menu

        # 线索解锁：读出了字句, 又认得石碑上的“驭光者”图案
        "{color=#e8c170}【已知】{/color}对照石碑上那个“驭光者”的图案，再读一遍" if has_clue("prayer_first") and has_clue("lightbearer_symbol") and not has_clue("prayer_lightbearer"):
            "你忽然注意到，这行字的开头，刻着和石碑上一样的那道光芒。"
            "其实，这段文字，和刚刚那个图案有一些联系？"
            $ gain_clue("prayer_lightbearer")
            jump mouth_carving_menu

        "不看了":
            jump mouth_wall


# ⑥ 全章最重要的一刻（作者已定）：从渔村过来的, 读出石壁上的字时认出这是那首歌的古调
label mouth_prayer_realize:
    if from_village():
        "你的手停在石壁上。这几句你听过，唱过，昨晚还在台上唱了两句就被赶下来。这是你那首歌的古调。"
        "“……这是我的歌？”"
        if origin == "scribe":
            "这种句式你在旧书残页里见过，可讲神的那几页正好都被撕了。"
    else:
        "你把这句话默念了几遍，记住了。"
    return

# ---------- 篝火 ----------
# 先行者留下的营地：翻火堆、翻包裹、判断身份、判断去向。绷带不在这里, 在进去的那个人身上。
# 木材用途：1 份点火把（systems/light.rpy）, 2 份添柴休息（systems/rest.rpy）。

label mouth_camp:
    $ visited.add("mouth.camp.visited")
    if "mouth.camp.seen" not in visited:
        $ visited.add("mouth.camp.seen")
        "火焰看起来早已烧尽，不过似乎还有能用的柴火。在篝火的旁边，是一根手杖。手杖插入了松软的土地，一个捆好的包裹倚靠在手杖上，将手杖带着倾斜。"

    "你蹲在篝火旁。{nw}"

label mouth_camp_menu:
    $ hub_staff = hub_text("mouth.staff")
    $ tag_investigation = check_tag("investigation", 12)
    $ tag_survival = check_tag("survival", 12)

    menu:
        "翻找火堆":
            if "mouth.fire.searched" in visited:
                "火堆里已经没什么能用的了。除非你只是单纯想在眼睛里撒点灰。"
            else:
                $ visited.add("mouth.fire.searched")
                "你拨开灰，抽出了几根没烧透的木柴。"
                "还算干燥。这人生火的手艺还真不错，可惜人是不知道走哪去了。"
                "物尽其用！"
                $ gain_item("wood", 3)
            jump mouth_camp_menu

        # 拿走之后就不在这里了, 想看可以翻背包
        "[hub_staff]" if "mouth.staff.taken" not in visited:
            jump mouth_staff

        "翻找包裹":
            if "mouth.pack.searched" in visited:
                "包裹什么都不剩了。"
            else:
                # 手杖可能已经被拔走了
                if "mouth.staff.taken" in visited:
                    "你解开绳结。准备将包裹打开。"
                else:
                    "你解开绳结，将包裹和手杖分离。准备将包裹打开。"
                # 选择留在同一页；不打开也没有后果, 以后还能回来
                menu (keep_page=True):
                    "这或许是别人留下的物资。伊斯平，你确定要这么干吗？"

                    "打开它":
                        $ visited.add("mouth.pack.searched")
                        "里面有一包干粮，几件叠好的衣物，还有一些零碎。衣物的底下放着几枚通用钱币。"
                        # 两次 gain_item 中间隔一句话, 否则第二条通知会盖掉第一条
                        $ gain_item("rations")
                        "赚大了！"
                        $ gain_item("coins", 5)
                        "翻别人的东西不太礼貌，不过，谁说这是“别人”的了？或者说，不看怎么知道？"

                    "还是算了":
                        if "mouth.staff.taken" in visited:
                            "你把绳结重新系好，放回原处。"
                        else:
                            "你把绳结重新系好，让包裹靠回手杖上。"

            jump mouth_camp_menu

        # 翻过包裹才出现, 只能试一次
        "看看这些东西能说明什么 [tag_investigation]" if "mouth.pack.searched" in visited and "mouth.pack.investigation_tried" not in visited:
            $ visited.add("mouth.pack.investigation_tried")
            call do_check("investigation", 12, partial=True)
            $ check = _return
            if check["result"] == "success":
                $ visited.add("mouth.pack.rubbing_seen")
                "皮带修补过很多次，衣物叠得整整齐齐。零碎里夹着一张纸，上面拓着几行字。你能看出来，笔画和石壁上的刻痕很像。"
                "伊斯平，你觉得呢？"
            elif check["result"] == "cost":
                "皮带修补过很多次，衣物叠得整整齐齐。至少看得出这家伙经常出远门。"
            else:
                "几件旧衣物和一些零碎，扔在地上都没人要！"
            jump mouth_camp_menu

        # 只能试一次；余温不卡检定, 失败也能摸到
        "查看灰烬和脚印 [tag_survival]" if "mouth.ash.survival_tried" not in visited:
            $ visited.add("mouth.ash.survival_tried")
            call do_check("survival", 12, partial=True)
            $ check = _return
            if check["result"] == "success":
                if from_village():
                    # ⑥（作者已定）：和“只差几小时”对上
                    "灰还是温的，最底下还有一点没灭干净的红。这家伙来了没多久。旁边有一排淡淡的黑色脚印，似乎向深处走去了。"
                else:
                    "你摸了摸灰烬，灰底下还有余温，最多是几个小时前的事。旁边有一排淡淡的黑色脚印，似乎向深处走去了。"

                $ gain_clue("forerunner")
            elif check["result"] == "cost":
                "灰底下还有余温，大概也就是几个小时前的事情？"
            else:
                "你只摸到灰底下还有余温。"
            jump mouth_camp_menu

        # 休息：只有篝火只回灵感（和火把）；配上干粮才治伤、缓解力竭、回环位（systems/rest.rpy）
        "添柴休息，吃点干粮（用掉 2 份木材、1 份干粮）" if has_item("wood", 2) and has_item("rations"):
            $ lose_item("wood", 2)
            $ lose_item("rations")
            "你把木柴架好，重新生起火，靠着石壁坐了下来。火光暖烘烘的。你甚至想就这么来一段。"
            "还是算了罢。"
            "你掏出干粮，就着火啃了几口。硬是硬了点，总算填饱了肚子。"
            call short_rest(fed=True)
            "歇了一阵，你觉得好多了。"
            jump mouth_camp_menu

        "添柴休息（用掉 2 份木材）" if has_item("wood", 2):
            $ lose_item("wood", 2)
            "你把木柴架好，重新生起火，靠着石壁坐了下来。火光暖烘烘的。你甚至想就这么来一段。"
            "还是算了罢。"
            call short_rest
            "歇了一阵，精神是回来了，可肚子还空着，身上的伤也还在。"
            jump mouth_camp_menu

        "先不看了":
            jump mouth_menu


# 手杖：篝火里的小类, 写法同石碑。只有描写, 不给线索和道具。
label mouth_staff:
    $ visited.add("mouth.staff.visited")
    "你站到手杖跟前。{nw}"

label mouth_staff_menu:
    menu:
        "端详杖身":
            if "mouth.staff.looked" in visited:
                "一根饱经风霜的手杖，看样子它和它的主人都经历了很多。"
            else:
                $ visited.add("mouth.staff.looked")
                "木头被手磨得发亮，握的地方甚至都凹下去一小段，正好能放下四根手指。杖头缠着褪色的布条，上面端包着铁，已经磨歪了，这样的设计，显然不是为了战斗。似乎是专门为了僧侣和朝圣者设计的手杖，让他们能在漫长的旅途中稳住脚步。"
                # ⑥（作者已定）：认出昨晚那个外乡人。缩写用“V”是 Claude 选的, 待作者看
                if from_village() and "fest.met_stranger" in visited:
                    "你认得这根手杖。杖头缠着褪色的布条，和昨晚那个外乡人拄的一模一样，这上面好像还有他名字的缩写：一个“V”。"
                    if "fest.stranger.name" in visited:
                        "维亚托。"
                    # 「外乡人」并进「先行者」：节庆上记的名字也一起带过来
                    $ gain_clue("forerunner")
                    if "fest.stranger.name" in visited:
                        $ add_note("forerunner", "name")
                    if has_clue("stranger"):
                        $ clues.remove("stranger")
            jump mouth_staff_menu

        # 拔出来就进背包, 回到篝火后“手杖”这一项不再出现。
        "试着把它拔出来":
            $ visited.add("mouth.staff.taken")
            "你握住杖身，往上一提，带来一些土，轻轻松松就出来了。"
            "舒服。"
            if "mouth.pack.searched" not in visited:
                "靠在上面的包裹滑到了地上。"
            "可惜，伊斯平，这又不是什么传说中的神圣复仇者。"
            $ gain_item("pilgrim_staff")
            jump mouth_camp_menu

        "先不看了":
            jump mouth_camp


# ---------- 离开：直接结束游戏 ----------

label mouth_leave:
    menu:
        "真的要就这样离开吗？"

        "还真是":
            "你在洞口站了很久，最后还是转过身去。"
            "也许有些传说，就该一直只是传说。"
            "【结局：未曾踏入】"
            return

        "还是算了":
            jump mouth_menu
