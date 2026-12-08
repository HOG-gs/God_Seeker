# 第一章 ①：丰收节开场。回家拿琴 → 贝克林拖你去广场 → 敲锣 → 唱丰收之歌 → 山里一声闷响 → 哄笑。
# 内容以 Claude Docs「第一章：丰收节」为准（作者在那里润色）。歌词在 systems/clues.rpy 的 SONG_*。
# 写法照山洞开场（mouth_intro）：先读几行字, 地图淡入, 点地图上的家进去。
# 写的 visited 标记：
#   home.pack.seen / home.look          家里看过行囊 / 四处看过
#   fest.fish                           广场上去过烤鱼摊
#   fest.axe / fest.axe.won             玩过投斧 / 自己扔中了（熏鱼干输赢都拿得到）
#   fest.dice / .won / .lost / .cheat / .caught   玩过赌骰子 / 赢了 / 输了 / 出过千 / 出千被抓（③夜聊可以提）
#   check.hint.seen                     看过“带骰子的选项要做检定”那行小字
#   fest.open.kids / .elders / .fishers 开唱前冲谁打的招呼（②里对应的人先来找你）
#   fest.saw_strangers                  唱古调时察觉到角落里认真听的陌生人（②外乡人那场用）
#   fest.song.good                      起头弹对了 / 表演检定成功, 最后一句也唱得好
#   fest.pendant_flash                  闷响时察觉到吊坠闪了一下
#   fest.stranger.book / .name / .rumble  追问外乡人时问过哪几个；fest.stranger.odd 洞悉看出他有点不自然
# 预感（divine_sight）：开头关着, 检定选项只显示技能名；闷响之后打开。
# ③ 对饮夜聊在 night.rpy, ④ 第二天早上在 morning.rpy。待做：⑤ 丛林。
# 标了“待润色”的是 Claude 补的, 文档里没有。

label village_intro:
    scene black
    # 渔村是一张新地图：只留家这一个节点。吊坠一开始就带着, 不弹提示（和 mouth_intro 一样）
    # 进村先到大树下, 再回家（作者 2026-11-23：进村 → 祭坛 → 归家）
    # 开场改成自家门口（2026-11-29）：一开始只有家, 地图等大婶走了才出现（home_auntie）
    # [改稿前] $ revealed = {"village_tree"}
    $ revealed = {"village_home"}
    $ current_node = None
    # 还没点进任何地点时, 状态栏显示的地名（默认是山洞 Demo 的“洞前”, state.rpy）
    $ current_place = "渔村"
    $ inventory["pendant"] = 1
    # 开局带着 10 枚金币（作者已定）。和吊坠一样不弹提示, 赌骰子时用得上
    $ inventory["coins"] = 10
    # 开局穿戴的装备也在随身物品里（equipped 记着它们装在哪一栏, systems/equipment.rpy）
    # 小圆盾不在开局：下午哈根家给, 装备教学也在那里（作者已定，2026-11-22；afternoon.rpy 的 hagen_shield）
    $ inventory["longsword"] = 1
    $ inventory["travel_armor"] = 1
    $ equipped["offhand"] = None
    # 预感关着：神还没在看你, 检定选项上只有技能名。闷响之后才打开（festival_rumble）
    $ divine_sight = False
    # 灵感也先不显示：重掷要到⑤丛林才教（作者已定）
    $ insp_shown = False
    # 村子里有天光和篝火, 不算黑暗（黑暗会让察觉检定劣势、左栏压暗）。
    # 以后接到山洞时, 进洞前要把 torch_lit 改回 False, mouth_intro 再点火把
    $ torch_lit = True

    # 开场一样一样地出来（学 Roadwarden）：引子（正史）→ 章节标题 → 音乐 → 状态栏 → 几句入场 → 地图。
    # 新加的入场几句和章节标题作者已润色 2026-11-21
    # ---- 改稿（引子挪到第二章），旧稿注释在下面 ----
    # [改稿前] call prologue
    # 作者 2026-12-01：正史引子挪到第二章进城时（prologue.rpy）, 第一章开头换成歌的末句当题词
    # 扉页：老年伊斯平的邀请函（作者 2026-12-07）, 再接题词。两段都是《月光》
    call invitation
    call epigraph
    $ renpy.pause(1.0, hard=True)
    # 章节标题：像伊斯平晚年写的回忆录, 一章一个“地方 · 那件事”（作者 2026-11-23）。
    # 下面一行小字的落款和引子的“——《大典》新卷·序”对照：那边是正史, 这边是他自己的记录。
    # 落款的书名是 Claude 的占位, 待作者定
    # ---- 改稿（作者 2026-11-29：去掉“伊斯平手记”落款），旧稿注释在下面 ----
    # [改稿前] show expression Text("{size=30}{color=#9a8f7e}第一章{/color}{/size}\n\n{size=60}渔村 · 丰收节{/size}\n\n\n{size=26}{color=#9a8f7e}——伊斯平手记{/color}{/size}", text_align=0.5, color="#e8c170") as chapter_title at truecenter
    show expression Text("{size=30}{color=#9a8f7e}第一章{/color}{/size}\n\n{size=60}渔村 · 丰收节{/size}", text_align=0.5, color="#e8c170") as chapter_title at truecenter
    with Dissolve(1.5)
    # 2026-12-02：2 秒改 3 秒, 跟题词的节奏一起放慢
    $ renpy.pause(3.0)
    hide chapter_title
    with Dissolve(1.0)
    # 题词的夜曲一直放到这里, 标题淡出后才慢慢收掉, 静一下再进节庆曲（2026-12-02）
    $ music_hush(fade=3.0)
    $ renpy.pause(2.5, hard=True)

    # ---- 改稿（白天不放节庆曲, 2026-12-02），旧稿注释在下面 ----
    # [改稿前] $ play_music(MUSIC_FESTIVAL, fade=4.0)
    # [改稿前] $ renpy.pause(1.0, hard=True)
    # [改稿前] show screen status_bar
    # 白天曲 + 家门口的海浪（systems/audio.rpy 的 area_music）
    $ area_music("village_home", fade=4.0)
    $ renpy.pause(1.0, hard=True)
    show screen status_bar
    with Dissolve(1.0)

    # 原来的入场四句（作者已润色 2026-11-21）先留着, 新开场定稿后再删：
    # "海风里混着烤鱼和麦酒的味道。"
    # "你站在村口的坡上，望着底下的渔村。几年没回来，屋顶好像都矮了一截。"
    # "广场那边已经搭起了木台，有人在往篝火堆上添柴。远远地，你好像听见有人在调一把走了音的琴。"
    # "你是今天下午才回到村子的。离节庆开场还有一会儿，先回家放下东西罢。"
    # 新开场（作者给的骨架, Claude 润色, 待作者润色 2026-11-23）：进村 → 大树下
    "你是今天下午才回到村子的。"
    # ---- 改稿（02），旧稿注释在下面 ----
    # [改稿前] "进村的路上，海风里已经混着烤鱼和麦酒的味道。广场那边搭起了木台，远远地，有人在调一把走了音的琴。"
    # [改稿前] "村口那棵大树还在老地方。树底下围着几个人，手里都拎着东西。"
    # [改稿前] "是去送丰收节的供品。年年如此。"
    # [改稿前] "好不容易回来一趟，也去拜一拜罢。"
    # ---- 改稿（开场改成自家门口, 作者 2026-11-29），旧稿注释在下面 ----
    # [改稿前] "进村的路上，海风里已经混着烤鱼和麦酒的味道。广场那边有人拨了三下琴，第三下歪得厉害。你正想听他再拨一回，一个孩子捧着条小鱼干从你胳膊底下钻了过去。到了村口的大树底下，他还得排队。你把行囊换了个肩，也跟了过去。"

    # [改稿前] # 地图第一次出现：和提示同时淡入（照 mouth_intro）。先回家, 从家里再去民兵空地（作者定的顺序，2026-11-23）
    # [改稿前] show screen left_panel
    # [改稿前] with Dissolve(1.0)
    # [改稿前] # 全游戏第一次点地图：提示只在这里说一次（作者已定）
    # [改稿前] $ visited.add("hint.map")
    # [改稿前] "{size=-6}{color=#9a8f7e}（点击一下左侧地图上闪亮的点）{/color}{/size}{nw}"
    # [改稿前] window show
    # [改稿前] call screen left_panel(choosing=True)
    # [改稿前] show screen left_panel
    # [改稿前] $ enter_location("village_tree")
    # [改稿前] nvl clear
    # [改稿前] jump tree_enter
    # 门口：学 Roadwarden 的营门, 开场只有这一小块地方, 左栏先空着（以后放门口的插图）。
    # 这里要交代三件事：几年没回来、海边的渔村、今天是丰收节。不讲村子的来历（拆进各人的回答里）
    $ enter_location("village_home")
    jump home_door

# ---------- 自家门口（开场, 2026-11-29） ----------
# 门口 → 屋里 → 推窗 → 大婶来敲门（顺路送烤鱼）→ 地图出现, 出门随便逛。
# 【待写】的句子是空架子, 等作者写；“在门口站一会儿”用的是原来入场四句（作者 2026-11-21 润色过）
label home_door:
    # ---- 作者写（2026-12-02）：房子是村里人盖的, 百家饭；不说为什么没有爹娘, 留给大树下的身世 ----
    # [改稿前] "【待写：你站在自家门前。几年没回来，海边这个渔村……】"
    "你站在自家门前，两年没回来了。准确地说，是大家的“家”：你十来岁的时候，村里人一根木头一根木头搭起来的小屋。在这之前，你没有自己的房子，今天睡这家，明天睡那家，吃的也是百家饭。"
    "这是村里最小的屋子，但你非常喜欢这里。"
    # 丰收节：Claude 草稿, 作者改过（2026-12-02）
    # [改稿前] "【待写：今天是丰收节（一句，从远处的动静里带出来）】"
    "今天是丰收节。每年秋天鱼汛一过，全村人就在广场上点起篝火，吃喝唱跳一整夜，谁都不清楚这规矩是从哪一辈传下来的。"
    "广场那边叮叮当当地敲个不停，有人扯着嗓子喊：“往左！再往左点！”"

label home_door_menu:
    menu:
        "在门口站一会儿" if "home.door.stood" not in visited:
            $ visited.add("home.door.stood")
            "海风里混着烤鱼和麦酒的味道。"
            # ---- 改稿（作者润色 2026-12-02，文档「第一章开头：家门口到大婶（现稿）」），旧稿注释在下面 ----
            # [改稿前] "广场那边已经搭起了木台，有人在往篝火堆上添柴。远远地，你好像听见有人在调一把走了音的琴。"
            "你从广场那边走来，那里已经搭起了木台，有人在往篝火堆上添柴。远远地，你好像听见有人在调一把琴，真难听。"
            jump home_door_menu

        "用肩膀顶开门":
            jump home_enter

# ---------- 回家 ----------
label home_enter:
    if "day.home" not in visited:
        # 作者润色过（2026-11-28）, “扔行囊”那句并了进来
        "家里的门还是那样，要用肩膀顶一下才推得开。屋里一股潮气，桌上落了层灰，窗台上那排海螺壳甚至还是你小时候摆的。不过地板干干净净，也没有奇怪的小生物在这里筑巢，应该是一直有人在帮忙打扫。你把行囊往床脚一扔，伸了个懒腰。"
        # 第一次回家：放下行囊, 听见民兵空地的号子, 地图上出现民兵空地（afternoon.rpy）
        call day_home_first
    else:
        # 吊坠丢了还没察觉的话, 走到这里才发现（afternoon.rpy 的 day_arrive）
        call day_arrive
        # 待润色：
        "你用肩膀顶开门。屋里还是那股潮气，安静得很。"

label home_menu:
    menu:
        "你要做什么？"

        # 看看身上的东西：第一次打开背包, 吊坠的来历（作者 2026-11-23；afternoon.rpy 的 home_self）
        "看看身上的东西" if "home.self" not in visited:
            call home_self
            jump home_menu

        # 推开窗以后大婶就来敲门（2026-11-29）
        "推开窗户" if "home.window" not in visited:
            call home_window
            if "tree.auntie" not in visited:
                call home_auntie
            jump home_menu

        # 大婶还没来就想出门：一开门正撞见她（2026-11-29）
        "出门看看" if "tree.auntie" not in visited:
            call home_auntie(at_door=True)
            jump home_menu

        "打开行囊" if "home.pack.seen" not in visited:
            $ visited.add("home.pack.seen")
            "行囊里是这几年走南闯北攒下的家当：几件换洗衣服、一小包干粮、火绒……还有你的鲁特琴。带回来的东西还没有走的时候多……"
            jump home_menu

        # 下午到此为止：回家在床边坐下才进晚上（作者已定，2026-11-22；2026-11-23 改成这个说法, 括号里写明会等到晚上）。
        # 2026-11-24：不切磋也能等到天黑（新流程里切磋可以不打；吊坠没丢的话, 埃尔多那条线就不出现）。
        # 原来是“切磋完才有”：if "spar.done" in visited and "day.dusk" not in visited
        # 2026-11-29：大婶来过、地图出来了才有（"tree.auntie"）
        "在床边坐一会儿（会等到晚上）" if "day.dusk" not in visited and "tree.auntie" in visited:
            jump day_dusk

        # 出门：右栏提示去点左边的地图（作者 2026-11-23）。天黑后地图锁着, 由敲门那段带你走
        "离开家门" if "day.dusk" not in visited and "tree.auntie" in visited:
            jump home_leave

        # 天黑以后才拿琴（2026-11-22 改：下午先逛村子）。拿完背包就能打开了（gain_item 设 bag_unlocked）
        "拿上鲁特琴" if "day.dusk" in visited:
            # ---- 改稿（17），旧稿注释在下面 ----
            # [改稿前] "今晚是要唱歌的。你把鲁特琴从行囊里抽出来，拨了两下，拧紧了一根松了的弦。"
            "今晚是渔夫家老大带唱。你把鲁特琴从行囊里抽出来，拨了两下。两年没回来，总得去给他和一段。"
            $ gain_item("lute")
            # 装进乐器栏：从此表演检定多加一次熟练
            $ equip("lute")
            jump home_knock

        "四处看看" if "home.look" not in visited:
            $ visited.add("home.look")
            # 九岁那年的藏宝图（作者已润色, 文字照 Claude Docs「第一章：丰收节」）
            "一切都和你走的时候差不多，只是小了一点。床底下那只木箱子还在。你抽出来拍了拍灰，最上面压着一张折了又折的纸。"
            "是你们九岁那年画的藏宝图。最下面一道波浪线是海，往上是一片歪歪扭扭的树。树林中间有一棵弯着腰的树，旁边画着一块石头，石头上头飘着几个音符。最上面是山，山脚下一个大叉，旁边是贝克林的字：“宝藏！！！”"
            "叉旁边还有一行小字，是你后来补上去的：“不在。”你笑了一下，把它折好塞进了行囊。"
            $ gain_item("treasure_map")
            jump home_menu

# 离开家门：右栏只留一行提示, 等玩家点地图上的地点。点回家里就当没出门。
# 大婶来之前是“出门看看”, 来过以后“离开家门”天黑前一直都在, 所以家里的菜单不会一项都没有（菜单空了 Ren'Py 会直接往下走, 掉进 home_knock）
# 从任何地点出门：和 home_leave 一样, 右栏只留一行提示, 等玩家点地图。点回当前地点就回到它的菜单（MAP_NODES 的 hub）。
# 回家走 home_enter, 别的地点走各自的入口 label
label leave_here:
    nvl clear
    "{size=-6}{color=#9a8f7e}（点击左侧地图，选择要去的地方）{/color}{/size}{nw}"
    window show
    call screen left_panel(choosing=True)
    $ _dest = _return
    show screen left_panel
    nvl clear
    if _dest == current_node:
        $ renpy.jump(MAP_NODES[_dest]["hub"])
    $ enter_location(_dest)
    $ renpy.jump(MAP_NODES[_dest]["label"])

label home_leave:
    nvl clear
    "{size=-6}{color=#9a8f7e}（点击左侧地图，选择要去的地方）{/color}{/size}{nw}"
    window show
    call screen left_panel(choosing=True)
    $ _dest = _return
    show screen left_panel
    nvl clear
    if _dest == "village_home":
        jump home_menu
    $ enter_location(_dest)
    $ renpy.jump(MAP_NODES[_dest]["label"])

label home_knock:
    # 从这里到唱完都是连着的演出, 锁住地图免得点走
    $ map_locked = True
    # 钓了一下午鱼王：贝克林是在码头找到你的, 陪你回家拿琴, 不再敲门（sidequests.rpy 的 fish_dusk）。待润色：
    if "fish.done" in visited:
        "贝克林站在门口直跺脚：“快点快点，柴堆都要点着了！”"
        call move_to("village_fire")
        jump square_intro
    # 敲门：音乐先暂停（不是停掉, 后面从原处接着放）；敲门声隔一会儿敲一次, 玩家不点就一直敲。
    # "<silence 1.5>" 是 Ren'Py 播放列表里的一段静音, 两次敲门之间空 1.5 秒
    $ renpy.music.set_pause(True, channel="music")
    $ renpy.music.play(["audio/sfx/door_knock.ogg", "<silence 1.5>"], channel="sound", loop=True)
    "琴弦还没拧稳，门板就被拍得咚咚响。"
    # 玩家点了才走到这里：敲门声停下
    $ renpy.music.stop(channel="sound", fadeout=0.2)
    # 篝火改成开唱前才点（作者已定，2026-11-20）, 这句跟着改, 作者已润色 2026-11-21：
    "“快点快点，要点篝火了！”"
    "是贝克林。她一把拽住你的袖子就把人往门外拖。"
    # 开始介绍她：音乐从刚才暂停的地方接着放, 音量慢慢回来
    $ renpy.music.set_volume(0.0, channel="music")
    $ renpy.music.set_pause(False, channel="music")
    $ renpy.music.set_volume(1.0, delay=2.0, channel="music")
    # 白天不放节庆曲（2026-12-02）：下午放的白天曲 day_dusk 已经收掉了, 节庆曲在这里第一次响
    $ play_music(MUSIC_FESTIVAL, fade=2.0)
    # 贝克林的入场介绍和“死哪儿去了”那几句, 2026-11-22 挪到下午民兵空地（afternoon.rpy 的 militia_first）。
    # 这里改成下午已经见过面的口气。待润色：
    if "spar.done" in visited:
        "“下午睡了一觉？脸上还压着席子印呢。”"
        "“养精蓄锐。待会儿还得给老大伴奏。”"
        "“唱砸了，别说认识我。”"
    else:
        "跑到巷口，她才回过头，借着各家门前的灯笼上下打量你。"
        call becklin_looks
        "“回来了一下午，也不来空地找我。非得我上门逮人。”"
        call becklin_catchup
    # 自己点地图走去广场（作者已定：渔村里换地点都让玩家手动点）
    call move_to("village_fire")
    jump square_intro

# ---------- 广场 ----------
label square_intro:
    "广场正中的柴堆垒得比人还高，还没点火，木头味混着烤鱼的油烟在人群里散开。码头尽头堆着今年最后一网鱼，孩子们在大人腿缝间钻来钻去。远处，黑压压的林子连着山脊，山顶只剩最后一线暗红的夕阳。"
    "你已经两年没在家过节了。"
    if "fish.landed" in visited:
        "柴堆边架起一口大铁锅。大婶正抡着刀刮鳞，冲你喊了一嗓子：“今晚主菜是你那条鱼王！”"
    if "fish.wet" in visited:
        "大婶扫了你一眼就乐了：“下午掉海里了吧？衣角还在滴水呢！”"
    # 下午一直没找到吊坠：埃尔多自己找上门来（作者已定；afternoon.rpy 的 eldo_dusk）。保证唱歌前拿回来
    if "pendant.lost" in visited and "pendant.back" not in visited:
        call eldo_dusk

# 小菜单：可以都点, 也可以直接往篝火去
label square_menu:
    menu:
        "你要做什么？"

        # 晚上烤鱼摊一直在（作者 2026-11-28）。下午在大树下她已经塞过你烤鱼（tree_auntie, 一定会见到）, 晚上就不送了。待润色：
        "去烤鱼摊边转转" if "fest.fish.night" not in visited:
            $ visited.add("fest.fish.night")
            "摊前已经排起了长队。大婶忙得头也不抬，拿油铲子朝你虚点了一下：“下午那串吃完了？今晚没你的份，老实排队去！”"
            jump square_menu

        # 节庆小游戏。各玩一次, “算了”可以回头再来（检定说明 2026-11-23 挪到下午第一个带骰子的选项, check_hint 只说一次）
        "去民兵的投斧摊看看" if "fest.axe" not in visited:
            jump fest_axe

        "去旁边水手和渔夫的桌子看看掷骰子" if "fest.dice" not in visited:
            jump fest_dice

        # 鲜鱼猜谜（骨架四, sidequests.rpy）
        "去鲜鱼猜谜的摊子看看" if "fish.riddle" not in visited:
            call fish_riddle
            jump square_menu

        "往篝火那边去":
            jump square_gong

# ---------- 节庆小游戏 ----------
# 教属性检定：两样游戏用不同的属性（投斧是力量, 赌骰子是感知、魅力或敏捷）。都不给重掷（重掷在丛林才教）。
# 文字照 Claude Docs「第一章：丰收节」的广场小游戏, 标了“作者已润色 2026-11-21”的是 Claude 补的。

# 第一次碰到带骰子的选项时, 先用一行小字说清楚检定是什么, 只说一次
label check_hint:
    if "check.hint.seen" not in visited:
        $ visited.add("check.hint.seen")
        "{size=-6}{color=#9a8f7e}（带骰子的选项要做检定：掷一个二十面骰，再加上你相应的本事。）{/color}{/size}"
    return

label fest_axe:
    "广场边上，几个民兵拿干草捆垫着块木靶。斧头钉进红圈，就能领走一包熏鱼干。"
    "“贝克林，不来一手？”有人吆喝。她顺手把你往前一推：“来来来，以前常玩的，让我瞧瞧你在外头荒废没有。”"
    call check_hint
    $ tag_axe = check_tag("athletics", 12)
    menu:
        "接过斧头扔一把试试 [tag_axe]":
            $ visited.add("fest.axe")
            call do_check("athletics", 12, can_reroll=False)
            if _return["result"] == "success":
                $ visited.add("fest.axe.won")
                "斧头在空中翻了两圈，“咚”地钉进红圈边沿。民兵们吹起了口哨。"
                "贝克林抱起胳膊：“手法还跟以前一样烂，运气倒见长。”"
            else:
                "斧头砸在靶面上弹了回来，差点削着脚尖。"
                "贝克林笑得直不起腰：“还是我来吧。”她接过斧头，抬手一甩便稳稳钉进红心，顺手把熏鱼干抛进你怀里，“算我替你赢的。”"
            # 输赢都拿得到：⑤丛林里引开母野猪要用
            $ gain_item("smoked_fish")

        "算了":
            pass
    jump square_menu

# 赌注：一把 2 枚金币。出千被抓就赔双倍（“老规矩”）。开局有 10 枚（village_intro）
define DICE_BET = 2

init python:
    # 输钱：不够就把剩下的都输掉, 输光为止（lose_item 不够时什么也不做, 所以先算好）
    def pay_coins(n):
        n = min(n, inventory.get("coins", 0))
        if n > 0:
            lose_item("coins", n)

label fest_dice:
    "旁边的木桌围了一圈水手和渔夫。缺了门牙的水手冲你招手：“来来来伊斯平，老规矩，出千双倍。”"
    if "fish.snapped" in visited:
        "“哟，下午断线那位！”他冲桌上的人挤眼，“鱼王跑了，钱可别再往里搭。”"
    # 骰子疑云（sidequests.rpy）：下午做过的事改变这张桌子
    call dice_night
    if _return:
        jump square_menu
    if not has_item("coins", DICE_BET):
        "你摸了摸钱袋，空的。还是算了。"
        jump square_menu
    call check_hint
    $ tag_insight = check_tag("insight", 12)
    $ tag_deception = check_tag("deception", 12)
    $ tag_cheat = check_tag("sleight_of_hand", 12)
    # 2026-12-07 作者：骰子没揭穿（他还在用灌铅骰子）, 这张桌子怎么都赢不了。检定过了也输, 只是输法不同：
    # 看出来了、唬住了、出千成了, 他照样掷出六。【输法的句子 Claude 补的, 待润色】
    $ dice_cursed = dice_rigged() and "dice.exposed" not in visited
    # 结果记在 fest.dice.won / fest.dice.lost / fest.dice.caught（出千被抓）, ③夜聊可以提
    # 下面每个分支的文字都是 Claude 补的, 作者已润色 2026-11-21
    menu:
        "盯着他的脸再加注 [tag_insight]":
            $ visited.add("fest.dice")
            call do_check("insight", 12, can_reroll=False)
            if _return["result"] == "success" and dice_cursed:
                $ visited.add("fest.dice.lost")
                "他加注的时候，嘴角抽了一下。是在虚张声势。你跟了注。他手腕一抖，掷出来是个六。"
                "{think}……明明是在唬人，怎么偏偏又让他掷出来了？{/think}"
                call dice_lost
                $ pay_coins(DICE_BET)
            elif _return["result"] == "success":
                $ visited.add("fest.dice.won")
                "他加注的时候，嘴角抽了一下。是在虚张声势。你跟了注，他果然输了。"
                call dice_won
                $ gain_item("coins", DICE_BET)
            else:
                $ visited.add("fest.dice.lost")
                "你看不出什么名堂，硬着头皮跟了注。他咧开缺了门牙的嘴笑了：“承让，伊斯平。”"
                call dice_lost
                $ pay_coins(DICE_BET)

        "自己虚张声势 [tag_deception]":
            $ visited.add("fest.dice")
            call do_check("deception", 12, can_reroll=False)
            if _return["result"] == "success" and dice_cursed:
                $ visited.add("fest.dice.lost")
                "你慢悠悠地把注加了一倍，脸上一点表情都没有。缺牙水手眼皮都没抬一下，跟了。他手腕一抖，掷出来是个六。"
                "{think}这家伙今晚的手气，好得有点邪门。{/think}"
                call dice_lost
                $ pay_coins(DICE_BET)
            elif _return["result"] == "success":
                $ visited.add("fest.dice.won")
                "你慢悠悠地把注加了一倍，脸上一点表情都没有。缺牙水手犹豫了半天，把骰子一推：“妈的，不玩了，算你狠。”"
                call dice_won
                $ gain_item("coins", DICE_BET)
            else:
                $ visited.add("fest.dice.lost")
                "你刚开口吹，旁边的渔夫就笑出了声：“诶诶诶，又要玩那套，这次不行，伊斯平！”"
                call dice_lost
                $ pay_coins(DICE_BET)

        # 出千：成了照常赢；被抓就按老规矩赔双倍
        "趁人不注意出千 [tag_cheat]":
            $ visited.add("fest.dice")
            $ visited.add("fest.dice.cheat")
            call do_check("sleight_of_hand", 12, can_reroll=False)
            if _return["result"] == "success" and dice_cursed:
                $ visited.add("fest.dice.lost")
                "你借着端酒的工夫，把骰子在掌心里翻了个面。掷出来，正好是个六。"
                "缺牙水手嘿嘿一笑，手腕一抖，也是个六。“平手算庄家的，老规矩！”"
                "{think}出千都赢不了他？今晚是撞了什么邪。{/think}"
                call dice_lost
                $ pay_coins(DICE_BET)
            elif _return["result"] == "success":
                $ visited.add("fest.dice.won")
                "你借着端酒的工夫，把骰子在掌心里翻了个面。掷出来，正好是个六。"
                $ gain_item("coins", DICE_BET)
                # 出千成功：贝克林看得真切, 拉着你赶紧跑（作者已定）
                "贝克林一把拽住你的胳膊，把你从人堆里拖了出去。"
                "“你这家伙倒是没生疏，趁他们没发现赶紧跑！”"
            else:
                $ visited.add("fest.dice.lost")
                $ visited.add("fest.dice.caught")
                "骰子从你袖口里滚了出来，在桌上转了两圈。"
                "满桌的人一起拍桌子：“出千！双倍！”"
                $ pay_coins(DICE_BET * 2)

        # 不检定, 全凭运气：告诉玩家不是什么事都要检定
        "老老实实掷骰子":
            $ visited.add("fest.dice")
            "你把骰子往桌上一扔。"
            # 他在出千：老老实实掷几乎必输（作者已定，2026-11-22）
            # 2026-12-07 作者：没揭穿就一定输。旧写法注释在下面
            # [改稿前] if renpy.random.random() < (0.1 if dice_rigged() else 0.5):
            if not dice_cursed and renpy.random.random() < 0.5:
                $ visited.add("fest.dice.won")
                "掷了个大的。缺牙水手骂骂咧咧地认了账。"
                call dice_won
                $ gain_item("coins", DICE_BET)
            else:
                $ visited.add("fest.dice.lost")
                "掷了个一点。满桌的人笑成一片。"
                call dice_lost
                $ pay_coins(DICE_BET)

        "算了":
            pass
    jump square_menu

# 赢了：水手的哀嚎；输了：水手叫你常来（作者已定, 文字作者已润色 2026-11-21）
label dice_won:
    "缺牙水手抱着脑袋哀嚎：“我这一晚上的酒钱啊！”"
    return

label dice_lost:
    "缺牙水手笑得见牙不见眼：“以后常来玩啊伊斯平，咱们几个的酒钱就全靠你了！”"
    return

label square_gong:
    # 敲锣：作者觉得太突兀（2026-11-20）。先给一句铺垫, 音乐慢慢压下去, 锣声也放轻；锣声过了, 叫好声起来时从原处接着放
    # 点篝火：给今年走了的人照路（作者已定，2026-11-20）。渔村丧葬习俗的一部分, 村里人只当老规矩, 不说路通到哪里。
    # 第一章安息结局收尾那颗星接的就是这句（cave/inner.rpy inner_finale）。村长的话作者已定, 其余作者已润色 2026-11-21：
    "天色暗了下来。村长举着火把走到柴堆前，广场上慢慢静了。"
    "“给今年走了的人照个亮，让他们找得到路。”"
    "火把一碰，干柴噼啪作响，火苗一路窜了上去。火星子越飘越高，散进了夜空里。"
    # 下午润喉茶没配成：婆婆把茶送到广场（作者已定, 2026-11-25；herb.rpy 的 herb_night）
    call herb_night
    # 作者已润色 2026-11-21：
    "篝火边，村长提起了锣槌。"
    # 下午从哈根阁楼上取下来的那面（afternoon.rpy 的 hagen_gong）。待润色：
    if "hagen.gong" in visited:
        "那面锣，就是下午从哈根的阁楼上取下来的。"
    $ renpy.music.set_volume(0.0, delay=1.0, channel="music")
    $ renpy.pause(1.0, hard=True)
    $ renpy.music.set_pause(True, channel="music")
    $ renpy.music.play("audio/sfx/gong.ogg", channel="audio", fadein=0.3, relative_volume=0.6)
    "铛——铛——"
    "村长站上了篝火边的木台：“时辰到了！该唱丰收之歌了！”"
    $ renpy.music.set_volume(0.0, channel="music")
    $ renpy.music.set_pause(False, channel="music")
    $ renpy.music.set_volume(1.0, delay=2.0, channel="music")
    # ---- 改稿（17），旧稿注释在下面 ----
    # [改稿前] "台下一片叫好。这几年替你领唱的是渔夫家的大儿子，他刚清了清嗓子，就有人喊：“今年伊斯平回来了，让他唱！”"
    # [改稿前] "“伊斯平！伊斯平！”"
    # [改稿前] # 下午教他弹过琴：这句换掉（骨架五）。待润色：
    # [改稿前] if "lute.taught" in visited:
        # [改稿前] "渔夫家的大儿子如释重负：“可算回来了！唱我是不唱了……琴我倒想接着学。”"
    # [改稿前] else:
        # [改稿前] "渔夫家的大儿子如释重负：“可算回来了！我这嗓子，再唱一年估计是把鱼都吓跑了。”"
    # [改稿前] "背后有人推了你一把。“愣着干嘛，”贝克林说，“今晚的酒钱就指望你了。”"
    "渔夫家的大儿子已经坐好了，伸脚给你把旁边的矮凳勾出来。你刚坐下，人堆里就有人喊：“伊斯平！难得回来，你起个头啊！”"
    "你看了他一眼。他把凳子往后挪了挪：“听见没？这回可轮着我坐着挑你的毛病了。”"
    # 润喉茶（婆婆的草药小屋, herb.rpy）：上台前喝一份, 下一次表演检定优势（作者 2026-11-26 定）。“使用道具”还没做, 先在这里问。待润色：
    if has_item("throat_tea") and not tea_drunk:
        menu:
            "上台前，先喝一口润喉茶":
                $ lose_item("throat_tea")
                $ tea_drunk = True
                "你拧开小罐，一口灌下去。微甜，凉丝丝的顺着喉咙滑下去，嗓子一下子清亮了。"
            "直接上台":
                pass
    # ---- 改稿（17），旧稿注释在下面 ----
    # [改稿前] "你跳上了木台。"
    # 起唱时机：下午跟他聊过怎么唱、或者教过他指法, 他用手势提醒你（17）
    if "lute.how" in visited or "lute.taught" in visited:
        "你手刚搭上弦，他伸手往下压了压。柴堆噼啪一响，他才冲你点头。"
    else:
        "他听了一会儿人群的响动，凑过来小声说：“现在。”"

    # 开唱前的选择：无检定, 记下冲谁打的招呼
    menu:
        "冲孩子们挤挤眼：“这首歌里有骑士，还有宝藏。”":
            $ visited.add("fest.open.kids")
            "孩子们尖叫着挤到最前面。"

        "向篝火边的老人们欠身：“这首歌，还是您们看着我唱大的。”":
            $ visited.add("fest.open.elders")
            "老人们笑得合不拢嘴。"

        "冲渔民们点点头：“愿这首歌让诸位来年丰收。”":
            $ visited.add("fest.open.fishers")
            "贝克林一根鱼骨头扔上台来：“别假情假意了，你几年才回一次家！”"
            "台下跟着起哄：“就是，就是！赶紧唱！”"

    jump festival_song

# ---------- 唱歌 ----------
# 歌词一段一页, 颜色和正文分开。歌词在 clues.rpy 的 SONG_*
define LYRIC_COLOR = "#c9b48a"
# 唱歌时文字自己往下走, 玩家只管听音乐（作者已定）。每行末尾的 {w=秒数}{nw}：停这么久就自动翻到下一行；
# 点一下可以提前（不是锁死, 重玩的人不会被拖住）。歌词停得久一点, 台下的反应短一点。秒数凭感觉, 试玩再调
define LYRIC_WAIT = 7.0
define LINE_WAIT = 3.5

label festival_song:
    # 起头：演奏挪到唱歌的开始（作者已定）。弹对了, 录音从你弹完的地方接上, 整首歌就这么唱下去；
    # 不想弹也可以直接开唱（表演检定）。这一下的结果决定最后一句唱得好不好（fest.song.good）。
    # 这是全游戏第二次检定（第一次在广场小游戏）, 预感还关着, 选项上只有技能名；不给重掷
    nvl clear
    "你抱起鲁特琴，拨了拨弦。台下慢慢静了下来，等你起头。"

label festival_song_open:
    # 下午的润喉茶里放了缬草（臭根）：唱歌犯困, 表演劣势（规格「草药图鉴」④）。只管直接开唱这条路, 弹琴起头是小游戏, 不受影响
    $ song_sleepy = "tea.valerian" in visited
    if song_sleepy and "tea.valerian.yawn" not in visited:
        $ visited.add("tea.valerian.yawn")
        # 待润色：
        "下午那碗茶的后劲涌了上来。你眼皮发沉，差点当着全村人的面打个哈欠。"
    $ tag_perform = check_tag("performance", 12, dis=song_sleepy)
    menu:
        "弹出丰收之歌的开头":
            call perform("harvest")
            # 点了“不弹了”：回到这两个选项
            if _return["result"] == "cancel":
                jump festival_song_open

        "直接开唱 [tag_perform]":
            $ visited.add("song.via.voice")
            call do_check("performance", 12, can_reroll=False, dis=song_sleepy)
            # 掷骰这条路没有经过 perform, 歌从头放
            $ play_music(MUSIC_SONG)

    # 问题表 18：成败、弹琴还是直接唱、有没有伴奏分开写（原来成功也会读到“喉咙发紧”, 直接唱也会读到“指尖”）
    if _return["result"] == "success":
        $ visited.add("fest.song.good")
        # 作者的意思, Claude 润色（待作者看）；直接开唱那句待润色
        if "song.via.voice" in visited:
            "第一个音一出口，台下先是几个人跟着哼，接着全场都慢慢地齐唱起来。"
        else:
            "第一个音从你指尖弹了出来。台下先是几个人跟着哼，接着全场都慢慢地齐唱起来。"
    else:
        # 作者已润色 2026-11-21：
        "第一个音喉咙有点发紧。你干咳一声，硬着头皮唱了下去。"
    # 下午帮他调好了琴：他在旁边伴奏（骨架五）。待润色：
    # ---- 改稿（17），旧稿注释在下面 ----
    # [改稿前] if "lute.tuned" in visited:
        # [改稿前] "渔夫家的大儿子抱着调好的琴坐在台边，跟着你拨起了和弦。"
    if "lute.tuned" in visited:
        "渔夫家的大儿子抱着调好的琴坐在台边，跟着你拨起了和弦。"
    else:
        # 待润色（17：没调好琴, 他领台下接副歌）
        "渔夫家的大儿子没琴可弹，干脆站起身，扯开嗓子领着台下接起了副歌。"

    nvl clear
    "{color=[LYRIC_COLOR]}[SONG_STORY]{/color}{w=[LYRIC_WAIT]}{nw}"
    "“伊斯平，又是这首从小唱到大的儿歌啊？”台下有人起哄。你当没听见。{w=[LINE_WAIT]}{nw}"

    nvl clear
    "{color=[LYRIC_COLOR]}[SONG_KNIGHT]{/color}{w=[LYRIC_WAIT]}{nw}"
    "{color=[LYRIC_COLOR]}[SONG_CHORUS]{/color}{w=[LYRIC_WAIT]}{nw}"
    "“骑士啊骑士——”孩子们唱得比你还响。{w=[LINE_WAIT]}{nw}"

    nvl clear
    "{color=[LYRIC_COLOR]}[SONG_ROUTE]{/color}{w=[LYRIC_WAIT]}{nw}"
    "篝火边的老人们跟着哼起来，手在膝盖上打着拍子。{w=[LINE_WAIT]}{nw}"

    # 古调只唱前两句就被打断
    nvl clear
    $ ancient_open = "\n".join(SONG_ANCIENT.split("\n")[:2])
    "{color=[LYRIC_COLOR]}[ancient_open]{/color}{w=[LYRIC_WAIT]}{nw}"
    "你的调子沉了下来。词变得拗口，调子又慢又长，像从很深的地方传上来的。{w=[LINE_WAIT]}{nw}"
    "大人们低头喝酒，孩子们开始互相推搡。你早就习惯了。{w=[LINE_WAIT]}{nw}"

    # 自动检定：察觉。过了才看到角落里认真听的陌生人（先行者第一次露面）。结果那一行也自动翻过去
    call do_check("perception", 12, can_reroll=False, auto_wait=2.5)
    if _return["result"] == "success":
        $ visited.add("fest.saw_strangers")
        "但你一向爱看台下的脸。角落里有些个陌生的旅人，他们听得很真切，很仔细，像是第一次听到这首歌。其中一个人的嘴唇甚至动了一下，好像在跟着你念。{w=[LYRIC_WAIT]}{nw}"

    "“又是这段！”有人喊，“直接唱副歌！”{w=[LINE_WAIT]}{nw}"
    "“副歌！副歌！”孩子们跟着起哄。{w=[LINE_WAIT]}{nw}"
    "你笑着摇摇头，调子一转，回到了副歌。全场一起唱了起来。{w=[LINE_WAIT]}{nw}"

    nvl clear
    "{color=[LYRIC_COLOR]}[SONG_CHORUS]{/color}{w=[LYRIC_WAIT]}{nw}"
    # 到这里停下来等玩家：下面是检定选项
    "副歌唱完，大家都知道该收尾了，广场慢慢安静下来。"

    # 最后一句唱得好不好, 看开头起头的结果（festival_song_open）, 这里不再检定
    if "fest.song.good" in visited:
        "你把气息压得很低，最后一句就像是贴着每个人的耳朵唱的。"
        "{color=[LYRIC_COLOR]}[SONG_END]{/color}"
        "篝火噼啪一响。片刻的安静之后，掌声和口哨声一下子炸了开来。"
        # 掌声给了你灵感。现在灵感默认是 3（state.rpy）, 第一章的起始灵感以后再定
        # 2026-12-07 作者：灵感挪到山洞开始才有, 掌声不再给灵感（原来也没封顶）。旧写法注释在下面
        # [改稿前] $ inspiration += 1
        # [改稿前] $ renpy.notify("获得 1 点灵感")
        pass
    else:
        "{color=[LYRIC_COLOR]}[SONG_END]{/color}"
        "最后一个字，你的嗓子劈了。"
        "台下笑成一片。“还是你唱得好！”有人一边笑一边喊。"

    jump festival_rumble

# ---------- 闷响 ----------
label festival_rumble:
    # 那一声之前先静下来（和山洞里最重的那几句一样）
    $ music_hush()
    nvl clear
    "就在这时候——"
    $ play_sfx("rumble.ogg")
    "山里传来一声闷响。"
    "那声音很低，仿佛什么东西炸开，接着一阵响动从脚底下传上来的。"
    $ play_sfx("birds_fly.ogg")
    "桌上的酒杯轻轻一颤，酒面荡开一圈波纹。林子里的鸟一下子全飞了起来，黑压压地掠过山顶。"
    "广场静了一刹那。"
    "你的胸口一热。衣服底下，那枚吊坠烫得像刚从火边拿开。"

    call do_check("perception", 12, can_reroll=False)
    if _return["result"] == "success":
        $ visited.add("fest.pendant_flash")
        "你低头看了一眼。领口的缝隙里，好像有一点光闪了一下。"

    # ---------- 哄笑 ----------
    nvl clear
    $ play_music(MUSIC_FESTIVAL, fade=3.0)
    "“骑士醒啦！”不知道谁喊了一嗓子。"
    "全场哄堂大笑。有人吹口哨，有人拍桌子，孩子们尖叫着又唱起了副歌。"
    "节庆又热闹起来了。你也跟着笑，只是手不知不觉地按在了胸口上。"
    $ gain_clue("harvest_song")
    # 神第一次把目光投过来：从此检定选项上有预感（作者已定：旅程从这里正式开始）
    $ divine_sight = True

    jump festival_after

# ---------- 唱完以后：小孩 → 家长 → 老人 → 外乡人 → 贝克林拉你去喝酒 ----------
# 顺序是作者定的, 一条线走下来, 不开放自由逛。老人和外乡人的台词骨架是作者的, 其余待润色。
# 写的 visited 标记：fest.kid.scare / fest.kid.promise（小孩那两个选项）、fest.met_stranger
label festival_after:
    nvl clear
    "你跳下木台。"
    "广场上乱成一团，都在议论刚才那一声。有人说是打雷，有人说是山里落了石头，还有人起哄说你唱得太难听，把山都气笑了。"

    # 小孩先来问。两个选项作者已定
    # ---- 改稿（19），旧稿注释在下面 ----
    # [改稿前] "一个小孩直接冲到你跟前，眼睛亮晶晶的：“伊斯平哥哥，是骑士醒了吗？我们明天去山里找宝藏好不好？”"
    "一个小孩直接冲到你跟前，眼睛亮晶晶的：“伊斯平哥哥，骑士醒了？明天咱们就去找他！”"
    menu:
        "“我小时候找过，没有宝藏。山里危险，回去好好睡觉。”":
            $ visited.add("fest.kid.scare")
            "小孩的嘴撅得老高。"

        "“等伊斯平哥哥下次回来，给你们带真正的宝藏。”":
            $ visited.add("fest.kid.promise")
            "小孩欢呼一声，好像宝藏已经揣在怀里了。"

    # 顺口问骑士, 贝克林哼一声：给她的骑士梦埋伏笔（③夜聊说）。文字照原来广场小孩那段
    "“那你上次说的骑士的故事，是真的吗？”"
    "“当然是真的。他们的盔甲和武器，可比村子里民兵的好多了。”"
    "贝克林在旁边哼了一声：“别听这个家伙胡扯了，他都骗你几次了，还不长记性。”"
    # ---- 改稿（19），旧稿注释在下面 ----
    # [改稿前] "小孩的娘从人堆里挤过来，一把拉住他的胳膊。"
    # [改稿前] "“渔夫们说了，那是山里落石。过两天他们去看看小溪有没有被堵上。”她瞪了孩子一眼，“这几天谁都不准进林子，听见没有！”"
    # [改稿前] # 贝克林去拿酒, 所以她没见过外乡人（第二章她说“我也没见过他”）
    # [改稿前] "贝克林冲你比了个喝酒的手势，挤进人群里拿酒去了。"

    # [改稿前] # 老人：台词骨架是作者的
    # [改稿前] nvl clear
    # [改稿前] "篝火边的老人朝你招了招手。"
    # [改稿前] "“小伊斯平，你还记得吗？十几年前那个诗人来的时候，林子里也响过这么一声。你当时可喜欢他了，这首歌都是他教的。”"
    # [改稿前] "“我一直觉得，节庆唱歌这个习俗得留着。年年丰收，我看也是多亏当时那个诗人教的这首歌。”"
    "小孩的娘从人堆里挤过来，一把拉住他的胳膊：“找什么找。渔夫说是落石。过两天还得看看溪口堵没堵。你给我离林子远点！”"

    # 19：老人听见“落石”才插嘴；诗人启蒙（原来在大树下, 03）挪到这里
    nvl clear
    "篝火边的老人听见“落石”，把耳朵侧过来。“上回你们也说落石。小伊斯平，那回来唱歌的老头，你还记得吧？”"
    "{think}你那时挤在人堆最前头。老头一曲唱完，你就想，以后自己也要这么唱一回。{/think}"
    "你隔着衣服摸了摸吊坠。“他来的时候，也响过这么一下？”"
    # 贝克林去拿酒, 所以她没见过外乡人（第二章她说“我也没见过他”）
    "老人点了下头，把拐杖往里挪，给你腾了个位置。贝克林晃了晃空杯，挤出去拿酒。"
    "“你当时可喜欢他了，这首歌都是他教的。我一直觉得，节庆唱歌这个习俗得留着。年年丰收，我看也是多亏当时那个诗人教的这首歌。”"
    # 老人那句改了（作者, 2026-11-20）：伊斯平的反驳跟着改成“一首歌的功劳”（Claude 改, 待作者看）
    "“行了行了爷爷，我小时候的糗事就别提了。”你赶紧打断他，“再说，渔村的大家每年这么卖力气，丰收怎么就成了一首歌的功劳？”"
    "老人用拐杖敲了敲地：“你啊，就是出门出多了，连传统都忘了！”"
    "你无奈地笑笑，跟他告了别，起身去找贝克林。"

    # 外乡人：先行者唯一一次正面出场。外貌要和山洞对上：
    #   手杖（磨得发亮、杖头缠着褪色布条, mouth_staff）、腰间带鞘的匕首、挂袋里的纸（hall_body）
    nvl clear
    $ visited.add("fest.met_stranger")
    "身后有人轻轻清了清嗓子。"
    "是个外乡人。灰色斗篷洗得发白，下摆溅满泥点。他拄着一根磨得发亮的手杖，杖头缠着几圈褪色布条；腰间悬着带鞘的匕首，旁边的挂袋鼓鼓囊囊，边角露出一截纸页。"
    if "fest.saw_strangers" in visited:
        "你认得他。刚才唱到古调时，台下没几个人听，他偏偏站在暗处跟着动了嘴唇。"
    "“唱得不错。”他说，“不过后面古调那段，怎么只唱了两句就停了？”"
    "“后头没人爱听。”"
    "“我爱听。”他笑了一下，“能把后面几句唱给我听听吗？”"
    "你清了清嗓子，从第三句唱起。"
    "才吐出第一个字，他已经低声接了下去，一字不差："
    "{color=[LYRIC_COLOR]}光之所至，暗乃退却，世始有形。{/color}"
    "你停住了。这首歌，照理只有你们村子会唱。"
    "“……你也懂这首歌？”"
    "“不会唱。”他伸手把挂袋里露出的纸角往里按了按，“很多年前，在旧书上见过这几句，没想到真能在这儿听人唱出来。”"
    "他看着你，又补了一句：“你唱得很好。”"

# 追问外乡人（作者已定, 2026-11-20；文字作者已润色）：三个问题各问一次, 随时可以走。
# 他问什么答什么, 只是不提自己是谁派来的；不反问伊斯平路线。文字照 Claude Docs「第一章：丰收节」的「外乡人追问」
label fest_stranger_menu:
    menu:
        "“你在哪本书上看到的？”" if "fest.stranger.book" not in visited:
            $ visited.add("fest.stranger.book")
            "“记不太清了。好些年前在别人家里翻到的，书皮都掉了。”他笑笑，“也就记住了这几句。”"
            # 游历：抄过书的人起一点疑心（不点破）
            if origin == "scribe":
                "你抄过书。能把几句拗口的古调一字不差背下来的人，多半不是随手‘翻到’的。"
            jump fest_stranger_menu

        "“还没请教，怎么称呼？”" if "fest.stranger.name" not in visited:
            $ visited.add("fest.stranger.name")
            "“维亚托。”他说，“你呢？”"
            "“伊斯平。”"
            "“伊斯平。”他点点头，“好名字。”"
            # 线索「外乡人」聊完才给；名字先悄悄记着, 拿到线索时一起显示
            $ add_note("stranger", "name")
            jump fest_stranger_menu

        "“刚刚山里的那声巨响，你听见了吗？”" if "fest.stranger.rumble" not in visited:
            $ visited.add("fest.stranger.rumble")
            "“听见了。”他往山那边看了一眼，“我走过不少地方了，这种响动，八成是落石，要不就是哪里的山崖塌了。这阵子雨水多。”"
            # 自动检定：洞悉。只影响心里话（作者已定）
            call do_check("insight", 12, can_reroll=False)
            if _return["result"] == "success":
                $ visited.add("fest.stranger.odd")
                "他嘴上说着是落石，眼睛却一直往山那边看。"
            else:
                "听起来挺有道理，你也没多想。"
            jump fest_stranger_menu

        "“那你来这儿……”":
            pass

    "“我就爱四处走走。听说这一带过节管饭，顺道来蹭一顿。”他冲你点点头，“多谢你的歌，同路人。”"
    "他拄着手杖走进人群，快看不见影儿的时候，又回头往山那边望了一眼。"
    $ gain_clue("stranger")

    # 贝克林拉你去喝酒：老地方是荆棘堡（2026-11-24 从码头尽头的旧船挪过来, 作者）
    nvl clear
    "“发什么呆呢？”贝克林端着两大杯酒回来了，“那人谁啊？”"
    # 问过名字就说得出来
    if "fest.stranger.name" in visited:
        "“叫维亚托，一个外乡人。”"
    else:
        "“不认识，一个外乡人。”"
    "“行了行了，别跟人聊了，酒都要臭了。走，老地方。”"
    $ visited.add("night.keep")
    call move_to("village_keep")
    jump drink_enter

# ---------- 地图上的“广场” ----------
# 下午自己点进来：正在搭台（afternoon.rpy 的 square_day）。晚上是 move_to 走过来、接 square_intro, 不经过这里
label fire_enter:
    jump square_day

label fire_menu:
    jump square_day_menu

label festival_todo:
    $ map_locked = False
    nvl clear
    "（第一章到这里还没写完：④ 第二天早上待续。）"
    return
