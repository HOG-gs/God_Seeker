# 第一章 ⑤：丛林。从村口进林子 → 林子口 → 会唱歌的石头 → 溪边的脚印 → 拦路的母野猪 → 迷路的林子 → 山的影子 → ⑥洞口（mouth_intro）。
# 内容以 Claude Docs「第一章：丰收节」的「⑤ 正文草稿」为准（作者已润色, 2026-11-20）。
# 标了“占位”的地方文档里没有, 是代码跑起来必须有的, 等和作者一起定（godseeker-spec「要一起定的事」）。
# 音乐：丛林用什么还没定, 这里一律不换（area_music 对 jungle_ 节点直接跳过）。
# 写的 visited 标记：
#   jungle.via_song / jungle.via_map / jungle.via_tracks   在林子口怎么找的路
#   jungle.stone.listen / jungle.stone.play                在石头那里试过哪一种；jungle.tone 听出了低音（迷路区第一关用）
#   jungle.boar.<结果>   sneak / scared / fish / backed / won / lost / fled
#   jungle.maze.pass.1/2/3  迷路区过了哪几关
# 读写的变量：jungle_maze_loops（回到石头几次）、jungle_maze_peeked（这一轮打听过哪几关）、divine_sight、hp、exhaustion

default jungle_maze_loops = 0
default jungle_maze_peeked = set()

# 从村口进来：渔村的点消失, 地图换成丛林（作者已定）
label jungle_start:
    $ map_locked = True
    # 进了林子就没有海浪了, 换成林子里的鸟叫（作者已定）
    $ play_ambience(AMB_FOREST, volume=0.35)
    $ revealed = {"jungle_edge"}
    $ current_node = None
    $ enter_location("jungle_edge")
    nvl clear

# ---------- ① 林子口 ----------
label jungle_edge:
    "村口的石堆上还挂着昨晚的彩带。你背对着大海，往林子里走。这一次，何时才能归来呢？"
    "昨夜下过一阵雨，路上的泥还软着。一串新脚印沿着小溪那条路往里去，步子不大，每一步旁边还有一个圆圆的小坑。"
    "——手杖。是他。"

    menu:
        "{color=#e8c170}【已知】{/color}“找那棵弯腰的老树，它朝北边望。”" if has_clue("harvest_song"):
            $ visited.add("jungle.via_song")
            "你哼着歌词往北走。"
            "这棵树看样子活得好好的，就是比小时候更弯了，树梢几乎要碰到地上。你们当年在树干上刻的两道痕还在，一高一矮。"
            call move_to("jungle_stone")
            jump jungle_stone

        # 下午在荆棘堡塔顶望见过它（afternoon.rpy 的 keep_look_forest, 作者 2026-11-24）。【待润色】
        "{color=#e8c170}【已知】{/color}“在荆棘堡塔顶望见过，那棵歪得最厉害的树。”" if "keep.look.forest" in visited:
            $ visited.add("jungle.via_tower")
            "你认准了那棵树歪过去的方向，拐上了左边的小径。"
            call move_to("jungle_stone")
            jump jungle_stone

        "{color=#e8c170}【已知】{/color}“藏宝图上，弯腰的老树在石头左边。”" if has_item("treasure_map"):
            $ visited.add("jungle.via_map")
            "你拐进左边的小径，直接往石头那边去。"
            call move_to("jungle_stone")
            jump jungle_stone

        "跟着脚印走":
            $ visited.add("jungle.via_tracks")
            # 路过石头时让玩家自己选停不停（作者已定, 2026-11-20）：不停的话拿不到“跟着唱”, 迷路区第一关更难
            "你路过那块会唱歌的石头，风从石缝里呜呜地吹过。"
            menu:
                # 选项文字作者已润色 2026-11-21
                "停下来听听":
                    call move_to("jungle_stone")
                    jump jungle_stone
                "不管它，接着追":
                    "而你没有停下。"
                    call move_to("jungle_stream")
                    jump jungle_stream

# ---------- ② 会唱歌的石头 ----------
label jungle_stone:
    "山壁上过去有道窄缝，风吹过的时候，会发出呜～呜～的声音，于是村里的小孩管它叫“会唱歌的石头”。"
    "九岁那年，你不信邪地对着它唱了一下午。"
    if "jungle.via_map" in visited:
        "小时候画的是对的，只是从来没走到底。"

label jungle_stone_menu:
    $ tag_listen = check_tag("performance", 12)
    menu:
        # 听声音用表演（作者已定）
        "闭上眼睛听一听 [tag_listen]" if "jungle.stone.listen" not in visited:
            $ visited.add("jungle.stone.listen")
            call do_check("performance", 12)
            if _return["result"] == "success":
                "哨声底下，好像比以前多了一个低音，一直拖着。你伸手在缝前试了试：风是从缝里往外冒的，又湿又冷。"
                jump jungle_stone_tone
            "风声和小时候一样，啥也听不出来。"
            # 原来放在成功后面, 作者说成功了也出现不对（2026-11-20）, 挪到没听出来这里（待作者看）
            "“太蠢了，伊斯平！”"
            jump jungle_stone_next

        # 演奏小游戏第三档“靠耳朵学”还没做, 先用表演检定占位（文档）
        "弹出哨声里的那个音 [tag_listen]" if "jungle.stone.play" not in visited:
            $ visited.add("jungle.stone.play")
            call perform("stone", by_ear=True)
            if _return["result"] == "success":
                "琴弦和风声对上的一瞬间，那个低音变得清清楚楚。“就是这个！”"
                jump jungle_stone_tone
            # 作者已定
            "琴声和风声怎么也对不上。"
            jump jungle_stone_next

        "不听了，去追脚印":
            "你只好回到脚印边上。"
            call move_to("jungle_stream")
            jump jungle_stream

# 一种没成功：另一种还没试就回到选项, 两种都试过就去溪边
label jungle_stone_next:
    if "jungle.stone.listen" in visited and "jungle.stone.play" in visited:
        "你只好回到脚印边上。"
        call move_to("jungle_stream")
        jump jungle_stream
    jump jungle_stone_menu

# 听出低音以后：跟着唱。两种成功都接这里
label jungle_stone_tone:
    $ visited.add("jungle.tone")
    # 歌词用引号和歌词颜色标出来（作者已定）
    "{color=[LYRIC_COLOR]}“听见石头在唱歌，你就跟着唱……”{/color}你念叨着，突然笑出了声。原来如此，原来是这样的！过去大家都错了。跟着石头的声音，而不是跟着他唱！我之后一定要把这个告诉贝克林，哈哈哈。"
    "你又把手伸过去。不对。小时候这道缝只在有大风吹过的时候响，风是往里灌的。"
    "而现在风是从里头往外冒的，带着一股潮乎乎的土腥味，这非常奇怪。"
    "山里头通着什么地方？"
    "你把耳朵贴到石头上。那个低音似乎是从山的更深处顺着岩石一路传过来的。而且越靠北边越响。"
    "你沿着山脚往北走。每走一段，就停下来，压低嗓子哼那个低音。"
    "{color=[LYRIC_COLOR]}“听见石头在唱歌，你就跟着唱。”{/color}"
    "你们当年要是多走几步就好了。"
    "没走多远，哗哗的水声就盖过了那个低音。前面是那条小溪。"
    call move_to("jungle_stream")
    jump jungle_stream

# ---------- ③ 溪边的脚印 ----------
label jungle_stream:
    # 溪边：水声（作者已定）
    $ play_ambience(AMB_STREAM, volume=0.5)
    "溪水涨了，漫过了平时的踏脚石。脚印到这里就断了。"
    $ tag_inv = check_tag("investigation", 12)
    $ tag_sur = check_tag("survival", 12)
    menu:
        "找他在哪里走过的溪水 [tag_inv]":
            call do_check("investigation", 12)
            $ stream_ok = _return["result"] == "success"
        "看看周围的枝条和泥 [tag_sur]":
            call do_check("survival", 12)
            $ stream_ok = _return["result"] == "success"
        # 游历·山野：不用检定, 小加成（作者已定）
        # 原来的字太长超出界面, 缩短了（作者要求）
        "【游历·山野】顺着水流往上，找一下水相对较浅的地方" if origin == "wilds":
            $ stream_ok = True

    if stream_ok:
        "上游几步远的地方，有一根新折的枝条，断口还是白的；对岸的泥里又有那个圆坑。看样子就是这里了。"
    else:
        # 只是多累一点, 照样往前。力竭时给一句描写（作者已定）
        # ---- 改稿（27），旧稿注释在下面 ----
        # [改稿前] "你沿着溪边绕了好大一圈才找到。这让你感觉好累。"
        "你沿岸找了好一阵。好不容易踩上对岸，右脚靴子里已经灌满了水。你坐下来拧袜子，再系好鞋带，太阳都从树缝那头挪过去了。"
        $ gain_exhaustion()
    "你走过溪水，脚印突然变了：新的脚印步子很大，而且只有脚尖，圆坑也不见了。"

# ---------- ④ 拦路的母野猪（第一次战斗） ----------
label jungle_boar:
    nvl clear
    # 过了溪, 水声远了, 回到林子
    $ play_ambience(AMB_FOREST, volume=0.35)
    "你顺着那串慌乱的脚印往前走。路边的灌木东倒西歪，有几丛被连根拱了出来，翻开的泥还是湿的。"
    "地上的蹄印又小又密，一串一串的，叠着一个大的。"
    "——林子里有带崽的野猪，别被拱了。"
    "你停下脚步。周身的林子里忽然安静了下来。"
    # 林子一安静, 音乐和鸟叫都停（作者已定）
    $ music_hush(fade=2.0)
    $ stop_ambience(fade=2.0)
    "前面的草丛里，传来一阵细细的、哼哼唧唧的声音。"
    # 野猪登场到做出选择之前都没有音乐（作者已定）, 真打起来才放战斗曲（jungle_boar_fight）
    "灌木丛哗啦一响。一头母野猪横在路上，身后缩着三四只条纹猪崽。它嘴里喘着粗气，前蹄在地上一下一下地刨。"
    "可恶，贝克林那张乌鸦嘴。"

    $ street = origin == "street"
    $ tag_sneak = check_tag("stealth", 12, adv=street)
    $ tag_scare = check_tag("intimidation", 12)
    $ tag_mock = check_tag("performance", 12)
    $ tag_back = check_tag("survival", 10)
    menu:
        # 游历·市井有优势（作者已定）
        "尝试从灌木丛中绕开它 [tag_sneak]":
            call do_check("stealth", 12, adv=street)
            if _return["result"] == "success":
                $ visited.add("jungle.boar.sneak")
                "你猫着腰从灌木后面绕过去。"
                if street:
                    # 市井的额外描述（作者已定）
                    "在码头躲巡夜人的那点本事，到了林子里也一样好使。"
                jump jungle_after_boar
            "脚下一根枝条咔嚓一声。"
            # 开打, 它先手（作者已定）
            call jungle_boar_fight(enemy_first=True)
            jump jungle_after_boar

        # 虚张声势：用威吓（作者已定）。失败就直接开打
        "尝试虚张声势吓走它 [tag_scare]":
            call do_check("intimidation", 12)
            if _return["result"] == "success":
                $ visited.add("jungle.boar.scared")
                # 威吓成功、失败的两句（作者已润色 2026-11-21）
                "你猛地张开双臂，大吼一声。它往后一缩，带着猪崽钻进了林子。"
                jump jungle_after_boar
            "它没被唬住，反而愤怒地向你冲来了。"
            call jungle_boar_fight()
            jump jungle_after_boar

        # 唱一段恶毒语调（作者已定加这个选项；以后也可以换成弹奏）。失败就直接开打
        "唱一段恶毒语调 [tag_mock]":
            call do_check("performance", 12)
            if _return["result"] == "success":
                $ visited.add("jungle.boar.scared")
                "它的耳朵一点点贴了下去，带着猪崽钻进了林子。"
                jump jungle_after_boar
            "你的歌反而把它的火拱上来了。"
            call jungle_boar_fight()
            jump jungle_after_boar

        "{color=#e8c170}【物品】{/color}把熏鱼干扔到远处" if has_item("smoked_fish"):
            $ lose_item("smoked_fish")
            $ visited.add("jungle.boar.fish")
            "味道太冲了。野猪的鼻子动了两下，带着一串猪崽拱过去了。"
            jump jungle_after_boar

        # 荆棘堡地窖里的陈年灯油（afternoon.rpy 的 keep_oilroom）, 用掉一份。和熏鱼干一个靠味道、一个靠火。【待润色】
        "{color=#e8c170}【物品】{/color}往火把上浇一点灯油" if has_item("lamp_oil"):
            $ lose_item("lamp_oil")
            $ visited.add("jungle.boar.oil")
            "你掏出火把，拔开罐塞往火把头上一浇，拿火石一打——呼地一下，火苗窜起半人高，黑烟裹着那股冲鼻子的味道往前一扑。"
            "野猪嗷地叫了一声，掉头就跑，猪崽们一个跟着一个滚进了灌木丛。"
            jump jungle_after_boar

        "【游历·山野】别跑，侧着身子慢慢往后退 [tag_back]" if origin == "wilds":
            call do_check("survival", 10)
            if _return["result"] == "success":
                $ visited.add("jungle.boar.backed")
                "它盯着你看了一会儿，喷了口气，带着猪崽跑开了。"
                jump jungle_after_boar
            call jungle_boar_fight()
            jump jungle_after_boar

        # 你先手（作者已定）。先给一句先手的描写再进战斗（作者已定）
        "拔剑，趁它还没有察觉到你":
            "你悄悄拔出长剑，趁它还没回过头，直接扑了上去。"
            call jungle_boar_fight(free_round=True)
            jump jungle_after_boar

# 和母野猪打一场。打输了不会游戏结束（作者已定）：受了伤, 它拱翻你以后带着猪崽走了, 生命最低留 1
label jungle_boar_fight(enemy_first=False, free_round=False):
    $ play_music(MUSIC_BATTLE, fade=1.0)
    call battle("wild_sow", enemy_first=enemy_first, free_round=free_round)
    if _return == "win":
        $ visited.add("jungle.boar.won")
    elif _return == "flee":
        $ visited.add("jungle.boar.fled")
        # 作者已定
        "你转身就跑，绕了一大圈才甩开它。"
    else:
        $ visited.add("jungle.boar.lost")
        # 倒下时 BGM 暂停、放了倒下的音乐（player_down）：停掉那段, 接着放原来的
        $ renpy.sound.stop()
        $ renpy.music.set_pause(False, channel="music")
        $ hp = max(hp, 1)
        # 作者已定
        "等你回过神来，野猪已经带着猪崽走了。你撑着剑站起来，浑身都疼。"
    return

# 野猪的事了结：先给描写, 告诉玩家可以接着走了, 再点地图（作者已定：打完不要直接切地图）
label jungle_after_boar:
    $ play_music(MUSIC_JUNGLE, fade=3.0)
    $ play_ambience(AMB_FOREST, volume=0.35)
    "林子慢慢有了鸟叫，而那慌乱的脚印还在前面。"
    # 选了就直接走到林子深处, 不用再点地图（作者已定）
    menu:
        "顺着脚印接着往前走":
            pass
    $ revealed.add("jungle_maze")
    $ enter_location("jungle_maze")
    nvl clear
    jump jungle_maze

# ---------- ⑤½ 迷路的林子（解谜） ----------
# 规则（作者已定）：三关, 跟着唱 → 低下头 → 别张望。任何一关走错都回到会唱歌的石头；过了的关再走时自动通过。
# 进来以后预感消失（divine_sight 关掉, 检定只显示技能名）, 也不能重掷。每关两个带检定的选项：
#   “打听”不换位置, 成功给一句真正有用的提示, 每关每一轮只能试一次；陷阱不论成败都回到石头。正确选项始终不带检定。
# 回到石头：第二次起力竭 +1, 整个迷路区最多 +2；提示一次比一次明显, 第四次起正确选项前面加【已知·那首老歌】。
label jungle_maze:
    $ divine_sight = False
    # 进来的第一句看遭遇结果（作者已定）
    if "jungle.boar.won" in visited:
        "野猪逃远了。"
    elif "jungle.boar.lost" in visited:
        "你一瘸一拐地往前走。野猪早就没了影子。"
    elif "jungle.boar.fled" in visited:
        "你喘着气停下来。野猪没有追上来。"
    elif "jungle.boar.sneak" in visited:
        "身后野猪的哼哼声越来越远。"
    elif "jungle.boar.scared" in visited:
        "野猪跑远了。"
    else:
        "野猪走远了。"
    "你顺着脚印又走了一段，林子静得出奇。"
    "你的胸口一紧。四周还是那片林子，却好像哪里发生了变化。"

# 第一关：声音从四面八方来（跟着唱）
label jungle_maze_1:
    if "jungle.maze.pass.1" in visited:
        # 已经过了的关只给一句（作者已定）
        "你停下来哼那个低音，石头又应和了你。"
        jump jungle_maze_2
    if "jungle.tone" in visited:
        "林子里的风声忽然多了起来。那个低音还在，可是左边有，右边也有，身后好像也有。怎么感觉哪里都有！"
    else:
        "林子里的风声忽然多了起来，底下还夹着一阵低沉的嗡嗡声，左边有，右边也有，身后好像也有。怎么感觉哪里都有！"
label jungle_maze_1_menu:
    $ tag_north = check_tag("survival", 12)
    $ tag_peek = check_tag("performance", 12)
    $ known = "{color=#e8c170}【已知·那首老歌】{/color}“听见石头在唱歌，你就跟着唱。”" if jungle_maze_loops >= 4 else ""
    $ hum_opt = "停下来，自己哼那个低音，听听哪边的石头会回应" if "jungle.tone" in visited else "停下来，试着跟着风里的低音哼，听听哪边的石头会回应"
    menu:
        "朝声音最响的地方走":
            jump jungle_maze_lost
        "辨认方向，一直往北走 [tag_north]":
            call do_check("survival", 12, can_reroll=False)
            # ---- 改稿（26），旧稿注释在下面 ----
            # [改稿前] if _return["result"] == "success":
                # [改稿前] "你认准了北，走得很笃定。"
            # [改稿前] else:
                # [改稿前] "你大致朝北走了下去。"
            # 26：成功的人多知道一件事——方向没错, 还是绕回来了
            if _return["result"] == "success":
                "你在树皮上划了道横痕，一路认着北走。片刻之后，前面又是一道横痕。你摸了摸，断口还是湿的。一路上你没转过身。"
            else:
                "你绕过一丛倒木，再抬头已经看不清天光。方才该往哪边，你拿不准了。"
            jump jungle_maze_lost
        "跟着外乡人的脚印":
            "“他也在这儿转过？”"
            jump jungle_maze_lost
        "[known][hum_opt]":
            $ visited.add("jungle.maze.pass.1")
            jump jungle_maze_2
        "闭上眼睛，分辨哪个声音是真的 [tag_peek]" if 1 not in jungle_maze_peeked:
            $ jungle_maze_peeked.add(1)
            call do_check("performance", 12, can_reroll=False)
            if _return["result"] == "success":
                "只有一个声音会跟着你的呼吸变快变慢，其余的都只是干扰。"
            else:
                "听起来都一样。"
            jump jungle_maze_1_menu

# 第二关：山的影子（低下头）
label jungle_maze_2:
    if "jungle.maze.pass.2" in visited:
        "你低着头，顺着影子的边走了过去。"
        jump jungle_maze_3
    "前面的树渐渐稀了，一片影子斜斜地铺在地上，是山的影子。而影子的另一头，有人用石头垒了一个小小的路标；顺着路标看向目之所及之处，林子边上，有什么东西亮了一下。"
label jungle_maze_2_menu:
    $ tag_shine = check_tag("perception", 12)
    $ tag_peek = check_tag("investigation", 12)
    $ known = "{color=#e8c170}【已知·那首老歌】{/color}“看见山的影子，低下头……”" if jungle_maze_loops >= 4 else ""
    menu:
        "去看那个石头路标":
            jump jungle_maze_lost
        "去看看是什么在发亮 [tag_shine]":
            call do_check("perception", 12, can_reroll=False)
            if _return["result"] == "success":
                "是一片湿叶子在反光，它后面还有一片，再后面又一片……你顺着它们往里走。"
            else:
                "走近了，什么也没找到。"
            jump jungle_maze_lost
        "回头确认一下来时的路":
            jump jungle_maze_lost
        "[known]低下头，只看脚下，沿着影子的边边走":
            $ visited.add("jungle.maze.pass.2")
            jump jungle_maze_3
        "站在原地，细看一眼那堆路标 [tag_peek]" if 2 not in jungle_maze_peeked:
            $ jungle_maze_peeked.add(2)
            call do_check("investigation", 12, can_reroll=False)
            if _return["result"] == "success":
                "石头上一点苔藓都没有，像是刚刚才垒起来的。奇怪，这里又没有别人。"
            else:
                "是一堆普通的石头。"
            jump jungle_maze_2_menu

# 第三关：身后有人在唱（别张望）。唱歌的是诗人的声音（作者已定）
label jungle_maze_3:
    "身后传来哼歌的声音。"
    "那个声音你认得。小时候你躲在渔网后面，听过很多遍。"
label jungle_maze_3_menu:
    $ tag_find = check_tag("perception", 12)
    $ tag_peek = check_tag("insight", 12)
    $ known = "{color=#e8c170}【已知·那首老歌】{/color}“……别张望。”" if jungle_maze_loops >= 4 else ""
    menu:
        "回头看":
            jump jungle_maze_lost
        "循着歌声，向着声音去，辨清他在哪儿 [tag_find]":
            call do_check("perception", 12, can_reroll=False)
            if _return["result"] == "success":
                "就在你左后方，几步远。你不由自主地偏了偏头——"
            else:
                "声音好像在四面八方。"
            jump jungle_maze_lost
        "跟着一起唱":
            jump jungle_maze_lost
        "[known]不回头，接着往前走":
            $ visited.add("jungle.maze.pass.3")
            jump jungle_maze_exit
        "不动，只细听那个调子 [tag_peek]" if 3 not in jungle_maze_peeked:
            $ jungle_maze_peeked.add(3)
            call do_check("insight", 12, can_reroll=False)
            if _return["result"] == "success":
                "这声音好像有点不对劲，怎么都跑调了。"
            else:
                "就是他。一定是他。"
            jump jungle_maze_3_menu

# 走错了：回到会唱歌的石头, 再点地图走回来
label jungle_maze_lost:
    $ jungle_maze_loops += 1
    $ jungle_maze_peeked = set()
    nvl clear
    $ enter_location("jungle_stone")
    if jungle_maze_loops == 1:
        "呜——呜——。你停住了。……又是这块石头。"
    elif jungle_maze_loops == 2:
        "“又一次，伊斯平。”石头还在那里。"
    else:
        "“再一次，伊斯平，石头在追着你跑吗？”"
    # 力竭：第二次和第四次回来各 +1, 最多 +2（作者已定）
    if jungle_maze_loops in (2, 4):
        # 力竭时给一句描写（作者已定；这句 Claude 写的, 作者已润色 2026-11-21）
        "腿越走越沉，你感觉越来越累了。"
        $ gain_exhaustion()
    # 提示一次比一次明显（作者已定）
    if jungle_maze_loops == 2:
        "{color=[VOICE_COLOR]}伊斯平，你在找什么？{/color}"
    elif jungle_maze_loops == 3:
        "发挥你的特长，伊斯平！"
    elif jungle_maze_loops >= 4:
        "唱那首歌，伊斯平！"
    call move_to("jungle_maze")
    jump jungle_maze_1

label jungle_maze_exit:
    "你没有回头。歌声在身后越来越远，最后只剩下风声。"
    "脚下的泥地上，又出现了那串脚印。只是这一次，它笔直地往前去。"
    call move_to("jungle_cliff")
    jump jungle_cliff

# ---------- ⑤ 山的影子 ----------
label jungle_cliff:
    "又走了一会，胸口一松。你说不清是什么，你感觉轻松很多。"
    # 预感从这里恢复（作者已定）
    $ divine_sight = True
    "林子尽头，山壁压在头顶上，把太阳挡住了一半，你站在山的影子里。就是这里。九岁那年，你和贝克林找到天黑，却只看见一面光秃秃的山壁。"
    "而如今，山壁上裂开了一道口子。周围的碎石还是新的，断口整整齐齐，但口子很矮，要弯下腰才进得去。"
    "{color=[LYRIC_COLOR]}“看见山的影子，低下头，别张望。”{/color}"
    "你低下头。"

    # 接⑥洞口（mouth_intro 里 from_village() 的那一版）。
    # 进洞前把火把熄掉、地图换成山洞（mouth_intro 会点火把）
    nvl clear
    $ stop_ambience(fade=2.0)
    $ map_locked = False
    $ torch_lit = False
    $ revealed = {"cave_mouth"}
    $ current_node = None
    $ current_place = "洞前"
    jump mouth_intro
