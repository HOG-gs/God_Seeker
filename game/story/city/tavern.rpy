# 酒馆：和贝克林重逢。第一个 NPC 交涉的实例（话题表、看见就开口、她的想法）。
# 现在还没有中心城的地图节点, 先从调试菜单的“测试：贝克林重逢”进来, 演完回到原来的地点。
# 内容以 Claude Docs「第二章：酒馆重逢」为准（作者在那里润色）；设计见 docs/spec/02-systems.md 第 13 节。
# 进程：A 认出对方 → B 她先开口 → C 她为什么来 → E 这一趟去哪了 → F 她不信 → D 你说我能行吗 → G 收尾
# 写的 visited 标记：
#   tavern.reunion.done                 重逢已完成
#   tavern.a.insight                    A 或 C 段洞悉过了（看出她在嘴硬）
#   tavern.b.unwrapped / tavern.b.instrument   打开布包给她看 / 说是乐器
#   tavern.c.*                          C 段问过的话题；tavern.c.hook 是“查点东西, 跟山洞有关”
#   tavern.f.evidence / tavern.f.persuade / tavern.f.song / tavern.f.giveup   用哪种办法证明的
#   becklin.saw_pendant                 她看见吊坠在你唱歌时发光（全游戏第一次有别人看见）
#   becklin.offer_money                 说过要帮她凑报名的钱
#   becklin.d.rules / .own / .cover / .stone / .insight   D 段说了哪一句, 第五章可能引用
#   talked.becklin_on_*                 E 段讲过的话题（talk_notes 记的）
# 标了“待润色”的是 Claude 补的, 文档里没有。两人一直互损, 不往恋爱写。

# F 段她开口怀疑时, 按讲过的话题列举（顺序照话题表）
define BECKLIN_DOUBT = {
    "becklin_on_forerunner": "外厅里的死人",
    "becklin_on_prayer": "石壁上的字",
    "becklin_on_stone": "墓里的骑士",
    "becklin_on_oath": "墓上的格言",
    "becklin_on_hooks": "空着的铁钩",
    "becklin_on_priest": "守到死的祭司",
    "becklin_on_skeleton": "会动的骨头",
}

# F 段拿出来算数的证据
define REUNION_EVIDENCE = ("knight_oath", "knight_stone", "crown_order", "stone_greatsword", "shroud")

label becklin_reunion:
    # 演出中锁住地图, 免得点走（和内厅结局一样）
    $ map_locked = True
    nvl clear

    # ---------- A 认出对方（固定） ----------
    # ---- 改稿（40，和下面新稿重复的半句），旧稿注释在下面 ----
    # [改稿前] "酒馆里人声嘈杂。你刚在角落坐下，就有人一巴掌拍在你肩上。"
    "酒馆里人声嘈杂。"
    # ---- 改稿（40），旧稿注释在下面 ----
    # [改稿前] "你被吓了一跳。自从进城以来，你不知道为什么一直被各种奇怪的目光锁定，让你颇感不适。这一下险些把你的魂抽出来，你立刻转身愤怒地看向身后，是哪个不长眼的家伙。"
    # [改稿前] "“伊斯平？你不是追那个外乡人去了吗？怎么跑到城里来了？”看到你憋红的脸和扬起的拳头，身后的女性一脸不解地看着你。"
    # [改稿前] "是贝克林。她晒黑了一点，看样子正努力憋住让自己不笑出来。"
    # [改稿前] "“贝克林，你吓老子一跳。”"
    # [改稿前] "贝克林搬过椅子坐在你对面，终于压抑不住爆笑起来。她笑得直拍桌子，邻桌的人都回头看了一眼。你这才发现自己的拳头还举在半空，赶紧放了下来。"
    "你刚坐下，肩上就挨了一巴掌。你猛地回身，拳头刚抬到一半——"
    "“伊斯平？你不是追那个外乡人去了吗？怎么跑到城里来了？”"
    "“贝克林。”你把手放下。她盯着你的拳头看了一眼。“你们现在都这么跟人打招呼？”"
    "“你先动的手。”你把旁边那张凳子踢给她。"
    # ---- 改稿（40，前面不再大笑），旧稿注释在下面 ----
    # [改稿前] "“你刚才那张脸，”她喘着气，“跟村口那条被抢了鱼的老狗一模一样。”"
    "“你刚才那张脸，”她憋着笑，“跟村口那条被抢了鱼的老狗一模一样。”"

    menu:
        "“这话该我问你。你不在村里守着，跑这儿干什么？”":
            "“我守护村子没有功劳也有苦劳，出来享受享受咋了？”"
        "“说来话长。”":
            "“那就慢慢说，看你收获不少，今天这顿你请了。”"
        "“……你不会是跟着我来的吧？”":
            "“别开玩笑了，我跟你做什么。我出来一趟可不容易。”"

    "“民兵队长知道你跑了吗？”"
    "“额，我正经请了个长假，以正当理由，没什么大不了的。谁还在乎得了那边的事情。”"
    # 自动检定洞悉：不用玩家点, 到这里就掷, 结果照常显示。过了多一句, D 段多一个回答
    call do_check("insight", 12, can_reroll=False)
    if _return["result"] == "success":
        $ visited.add("tavern.a.insight")
        "她笑的时候，手指在桌沿上敲个不停。她其实挺在乎。"

    # ---------- B 她先开口（看见就开口） ----------
    if has_item("stone_greatsword"):
        "她的目光落在你背后那个长长的布包上。“你背的什么？乐器？那个大言不惭，说着真正的水准无需乐器体现的家伙去哪了？”"
        menu:
            "打开给她看":
                $ visited.add("tavern.b.unwrapped")
                "你解开裹尸布。一柄比她还高的巨剑横在桌上，剑身干净得像新的一样，剑格上的纹章已经磨得看不清了。贝克林的笑一下子没了。"
                "她站起来想挥一下，剑尖“咚”地砸在地板上，邻桌的人全看过来。“这剑好看是好看，……但这玩意儿是给人用的吗？”"
            "“乐器。”":
                $ visited.add("tavern.b.instrument")
                "“行，乐器。”她盯着布包看了好一会儿，“什么乐器要裹这么严实？”"
    if has_item("pilgrim_staff"):
        "“等等，这手杖……”她伸手摸了摸杖头褪色的布条，“是那个问路的人的？”"
        # 直接接 E 段的“外乡人”话题, 不用玩家挑；记成讲过, E 段就不会再讲一遍
        call becklin_on_forerunner
        $ visited.add("talked.becklin_on_forerunner")

    # ---------- C 她为什么来 ----------
    nvl clear
    "“你追着那个人跑了以后，我思来想去了一下，做出了一些决定。”她把杯子转来转去。"
    "“节庆那晚我不是说了吗，我不想一辈子守着这个村子。结果你又先跑了。”"
    "“所以你就跟着跑了？”"
    "“我是自己跑的。”她纠正你，“我也想看看，那些商队口中的大城市，和那些威武的骑士。”"

# C 段分“话头”：每个话头先问一句, 她回答以后, 紧接着只给跟这句话有关的追问, 外加“说点别的吧”回到总菜单。
# 这样追问总是接在它要接的那句话后面, 不会和别的话题混在一起。话头没问完, 总菜单里留一句“再说说……”可以回去接着问。
# 选项文字仍然要写完整：从总菜单回到话头时, 中间可能隔了别的话题。

# 第一轮：只聊她为什么出来
label reunion_c_menu:
    menu:
        "“真的请长假？队长能放你走？”" if "tavern.c.leave" not in visited:
            call reunion_c_leave
            jump reunion_c_menu

        "“然后呢？看到了啥？”":
            $ visited.add("tavern.c.found")
            "“我跟你说，我这几天发现了好多事。”她凑近了一点。"
            jump reunion_c_found

        "“先不说这些了。”":
            jump reunion_e

label reunion_c_leave:
    $ visited.add("tavern.c.leave")
    "她眼神飘了一下：“……能啊。他骂了我一顿，最后还塞给我一套旧装备。”"
    # A 段洞悉过了, 这里多一句；没过的话再自动检定一次
    if "tavern.a.insight" not in visited:
        call do_check("insight", 12, can_reroll=False)
        if _return["result"] == "success":
            $ visited.add("tavern.a.insight")
    if "tavern.a.insight" in visited:
        "她在嘴硬。"
    return

# 总菜单：她的发现。三个话头：骑士、吃住、图书馆
label reunion_c_found:
    python:
        knights_left = not {"tavern.c.knights", "tavern.c.ancients", "tavern.c.festival", "tavern.c.join"} <= visited
        living_left = not {"tavern.c.lodging", "tavern.c.docks", "tavern.c.food"} <= visited
        library_left = not {"tavern.c.library", "tavern.c.hook"} <= visited
        # 图书馆：她讲执剑祭时已经提过“图书馆的典吏”, 这时伊斯平就顺着她的话问, 不再问“城里有没有图书馆”
        if "tavern.c.festival" in visited:
            library_q = "“你刚才说的图书馆，是什么样的地方？”"
        else:
            library_q = "“城里应该有图书馆吧，毕竟是传闻里全大陆最大的城市？”"
    # 都问完了就直接往下走
    if not (knights_left or living_left or library_left or "tavern.c.leave" not in visited):
        jump reunion_e
    menu:
        "“你说发现了好多事，都有什么？”" if "tavern.c.knights" not in visited:
            jump reunion_c_knights
        "“再说说骑士的事。”" if "tavern.c.knights" in visited and knights_left:
            jump reunion_c_knights_menu

        "“这几天住哪？”" if "tavern.c.lodging" not in visited:
            jump reunion_c_living
        "“再说说你这几天怎么过的。”" if "tavern.c.lodging" in visited and living_left:
            jump reunion_c_living_menu

        "[library_q]" if "tavern.c.library" not in visited:
            jump reunion_c_library
        "“我想去图书馆查点东西，跟那个山洞有关。”" if "tavern.c.library" in visited and "tavern.c.hook" not in visited:
            call reunion_c_hook
            jump reunion_c_found

        "“真的请长假？队长能放你走？”" if "tavern.c.leave" not in visited:
            call reunion_c_leave
            jump reunion_c_found

        "“先不说这些了。”":
            jump reunion_e

# ---------- 话头：骑士 ----------
label reunion_c_knights:
    $ visited.add("tavern.c.knights")
    "“骑士都住在上城，每天都骑着大马走来走去，平民在路上见了还得让路。我在路边让了一回，那人连看都没看我一眼。”"

label reunion_c_knights_menu:
    # 话头问完了就回总菜单, 不留一个只有“说点别的吧”的菜单
    if {"tavern.c.ancients", "tavern.c.festival", "tavern.c.join"} <= visited and ("becklin.offer_money" in visited or not has_item("coins")):
        jump reunion_c_found
    menu:
        "“上城还住着什么人？”" if "tavern.c.ancients" not in visited:
            $ visited.add("tavern.c.ancients")
            "“古老者。城里人都这么叫他们，说是建城的时候就在的几家老骑士。城里的规矩都是他们定的，写在一本叫‘大典’的书里。”她撇撇嘴，“我一个字都没看过。”"
            jump reunion_c_knights_menu

        "“那你呢？平民也能当骑士？”" if "tavern.c.festival" not in visited:
            $ visited.add("tavern.c.festival")
            "她眼睛一下亮了：“能！我听说，每年执剑祭有一场比武，谁赢了就能当场受封，不管你是不是贵族。”"
            "她又泄了口气：“可报名要户籍，得去图书馆的典吏那里登记；武器甲胄还得自己准备。好在队长塞给我的那套旧的，凑合着能用。”"
            $ gain_clue("sword_festival")
            jump reunion_c_knights_menu

        "“那个执剑祭的比武，你想参加？”" if "tavern.c.festival" in visited and "tavern.c.join" not in visited:
            $ visited.add("tavern.c.join")
            "她没马上回答。“……想。可队长那套旧皮甲，上了场怕是撑不过三招。报名要交钱，我钱袋里只剩几个铜子了。先看看再说。”"
            jump reunion_c_knights_menu

        "“要不要我帮你凑点报名的钱？”" if "tavern.c.join" in visited and "becklin.offer_money" not in visited and has_item("coins"):
            $ visited.add("becklin.offer_money")
            "“你自己都快没饭吃了。”她嘴上不饶人，可你看得出她记住了。"
            jump reunion_c_knights_menu

        "“说点别的吧。”":
            jump reunion_c_found

# ---------- 话头：吃住 ----------
label reunion_c_living:
    $ visited.add("tavern.c.lodging")
    "“下城码头边上的大通铺，一晚两个铜子。”"

label reunion_c_living_menu:
    if {"tavern.c.docks", "tavern.c.food"} <= visited:
        jump reunion_c_found
    menu:
        # 码头的传闻：玩家不一定去过码头, 所以从她睡觉的地方聊过去
        "“通铺睡得怎么样？”" if "tavern.c.docks" not in visited:
            $ visited.add("tavern.c.docks")
            # 待润色：
            "“两个铜子一晚，你说能怎么样？”她翻了个白眼，“隔壁那人打呼噜跟打雷一样。”"
            "“而且码头那边最近不太平。通铺里的船工说，放下去的渔网总是消失，甚至在晚上神不知鬼不觉沉了几艘船。”她缩了缩脖子，“我在村子待了这么多年也没有碰到过这种怪事，我反正夜里不去河边。”"
            jump reunion_c_living_menu

        # 待润色（原来是“你这几天吃什么？”, 接在住哪后面改成这样问）：
        "“那吃饭怎么办？”" if "tavern.c.food" not in visited:
            $ visited.add("tavern.c.food")
            "“下城有个施粥处，每天可以免费去那里领粥，那里的人对我挺好。我不剩几个钱了，所以基本天天都去。”"
            jump reunion_c_living_menu

        "“说点别的吧。”":
            jump reunion_c_found

# ---------- 话头：图书馆 ----------
label reunion_c_library:
    $ visited.add("tavern.c.library")
    if "tavern.c.festival" in visited:
        # 待润色：
        "“就是典吏办事的地方。我去打听报名的时候在门口瞄了一眼，整整一面墙的书。”她看你，“你要读书？就你？”"
    else:
        "“有，就是典吏办事的地方。我去打听报名的时候在门口瞄了一眼，整整一面墙的书。”她看你，“你要读书？就你？”"
    menu:
        "“我想去图书馆查点东西，跟那个山洞有关。”":
            call reunion_c_hook
        "“说点别的吧。”":
            pass
    jump reunion_c_found

label reunion_c_hook:
    $ visited.add("tavern.c.hook")
    # 待润色：
    "她眼睛一亮：“对了，你还没说你这一趟呢！等会儿可得给我好好讲讲。”"
    return

    # ---------- E 这一趟去哪了（从笔记里挑着讲） ----------
label reunion_e:
    nvl clear
    if "tavern.c.hook" in visited:
        "“好了，该你了。”她把杯子推到一边，“那个外乡人追到了没有？那个山洞到底怎么回事？”"
    else:
        "“那你呢？那个外乡人追到了没有？怎么一转眼就到城里来了？”"
    "“我确实找到了那个山洞，”你说，“不过我也没想到，这居然是真的。”"
    "“你真去了？那个故事？”她半信半疑。"

label reunion_e_menu:
    # 手里能讲的都讲完了, 她就开始怀疑（进 F）
    if not topics_left("becklin"):
        jump reunion_f
    menu:
        "{color=#e8c170}【笔记】{/color}从笔记里挑一件说":
            call talk_notes("becklin")
            if _return:
                "“然后呢？”"
            jump reunion_e_menu

        "“先不说这些了。”":
            "“行吧，留着下次说。”"

    # ---------- F 她不信（三种证明） ----------
label reunion_f:
    nvl clear
    # 讲过的事越多, 她列举的就越多
    $ doubt_list = "、".join([BECKLIN_DOUBT[lbl] for lbl in topics_told("becklin") if lbl in BECKLIN_DOUBT])
    if doubt_list:
        "“等等。”她眯起眼睛，“[doubt_list]……你又编故事吧？你小时候就爱这么吓唬村里的小孩。”"
    else:
        # 待润色：
        "“等等。”她眯起眼睛，“那个山洞？你又编故事吧？你小时候就爱这么吓唬村里的小孩。”"

label reunion_f_menu:
    $ tag_persuade = check_tag("persuasion", 13)
    $ tag_perform = check_tag("performance", 10)
    menu:
        # 拿错了可以再拿
        "拿出证据":
            call screen belongings(pick=True)
            $ picked = _return
            if not isinstance(picked, str):
                jump reunion_f_menu
            if picked in REUNION_EVIDENCE:
                $ visited.add("tavern.f.evidence")
                "她盯着看了很久，笑容一点点收起来：“……你真去了。”"
                "然后她又笑了：“那你还活着回来，运气是真好。”"
                jump reunion_d
            "“这能说明什么？你在路边捡的吧。”"
            jump reunion_f_menu

        "“我怎么可能骗人呢？就跟那首歌一样，大家都以为是假的，结果是真的！” [tag_persuade]" if "tavern.f.persuade_tried" not in visited:
            $ visited.add("tavern.f.persuade_tried")
            call do_check("persuasion", 13)
            if _return["result"] == "success":
                $ visited.add("tavern.f.persuade")
                "她盯着你看了一会儿：“……行吧，算你说得像真的。”"
                jump reunion_d
            "“故事讲得不错，下次加点龙。”"
            jump reunion_f_menu

        "敲着桌子，把那首老歌哼给她听 [tag_perform]" if "tavern.f.song" not in visited:
            $ visited.add("tavern.f.song")
            "你用指节敲着桌沿打拍子，把那首老歌哼了起来。"
            "“又来了，”她翻了个白眼，“你从小到大就会这一首。”"
            # 表演检定只决定哼得好不好；不论好坏, 吊坠都会亮
            call do_check("performance", 10)
            if _return["result"] == "success":
                "邻桌有人跟着你的拍子敲起了桌子。"
            else:
                "你跑调跑得她笑出了声。"
            "哼到第二句，你胸口的吊坠亮了。很微弱，邻桌的人谁也没注意到，只有她看见了。"
            "“……它怎么在发光？”她从小就认得这个吊坠。"
            "你停下来，光也跟着暗了。"
            "她沉默了好一会儿，然后一拳捶在你肩上：“下次编故事，记得带上这个。”"
            $ visited.add("becklin.saw_pendant")
            jump reunion_d

        # 都没成也不卡住：她笑你一句, 接着往下走
        "“算了，信不信由你。”":
            $ visited.add("tavern.f.giveup")
            # 待润色：
            "“行行行，你说什么都对。”她憋着笑，冲你举了举杯。"
            jump reunion_d

    # ---------- D 你说我能行吗（关键选择：第一次影响她的想法） ----------
label reunion_d:
    nvl clear
    "笑闹过后，酒馆里安静了一点。她望着窗外上城的方向，好一会儿没说话。"
    "她难得这么认真：“伊斯平，你说我能行吗？”"
    # 关键选择用特别的颜色；选完提示“贝克林记住了你的话”
    # TODO（作者写第一个实例）：她的想法（规矩 / 自己的路）和默契。下面先用 visited 记下说了哪一句
    # TODO：游历·市井（问过上城才有）、游历·抄书两个回答, 等游历系统做了再加
    menu:
        "{color=#c9a7e0}“先赢下比武大会，进了骑士团再说。”{/color}":
            $ visited.add("becklin.d.rules")
            "“说得轻巧，你连木剑都拿不稳。”"

        "{color=#c9a7e0}“当骑士一定要那些老爷点头吗？”{/color}":
            $ visited.add("becklin.d.own")
            "她愣了一下，笑出声：“那我给自己封一个？‘贝克林大人’，听着还不赖。”"

        "{color=#c9a7e0}“等你当上骑士，记得罩着我。”{/color}":
            $ visited.add("becklin.d.cover")
            "她一拳捶在你肩上：“先把上次的酒钱还我。”"

        "{color=#e8c170}【已知】{/color}{color=#c9a7e0}“我见过一个真正的骑士。他等到了最后。”{/color}" if "inner.met" in visited:
            $ visited.add("becklin.d.stone")
            "她听得入神，过了一会儿：“……所以你是被一具骷髅说教了？”"

        "{color=#c9a7e0}“你在乎的，对吧？民兵队长那句话。”{/color}" if "tavern.a.insight" in visited:
            $ visited.add("becklin.d.insight")
            "她瞪你一眼，又低头笑了：“……就你话多。”"
    $ renpy.notify("贝克林记住了你的话。")

    # ---------- G 收尾（固定） ----------
    nvl clear
    "酒杯见了底。贝克林站起来，把凳子推回桌下。"
    "“明天一早我去校场练剑。你要是没事，来找我。”"
    menu:
        "“一定去。”":
            "“别又睡到中午。”"
        "“看心情。”":
            "“那我就当你会来。”"
    "她走到门口，又回过头：“这次别又一个人跑了。”"
    # 校场：中城的城防军校场, 平民练剑的地方, 新人卫兵奥伦也在那里（竞技场在上城内墙边, 平时不开）

    $ visited.add("tavern.reunion.done")
    # TODO（作者写第一个实例）：默契, 这场聊完不论怎么答都涨
    $ map_locked = False
    nvl clear
    jump expression MAP_NODES[current_node]["hub"]
