# 内厅：帕拉丁的神殿, 王冠骑士史东跪在祭坛前。设计见 Claude Docs 的“内厅与史东草稿”。
# 地图节点：cave_inner，入口 label：inner_enter。墓室后墙的暗门推开以后才出现在地图上（tomb.rpy）。
# 通向：墓室。
# 流程：进门前的提醒（没学会初光时）→ 开场问答 → 三档态度（认可时可以提问）→ 离开结局, 或者开战（inner_battle）
#       → 击倒结局 / 安息结局 → 收尾（inner_finale）。战斗规则在 systems/conflict.rpy。
# 写的 visited 标记：inner.met（问答走完了）、inner.ask.<话题>（认可时问过的话题）、
#                    inner.down.<话题>、inner.rest.<话题>（两种结局里问过的话题）
# 读写的变量：stone_named、stone_rude、stone_attitude
# 给出的线索：knight_stone（开场打出“史东”, 又有王冠纹章或骑士的誓词其中一条时, 当场合成）
# 给出的道具：认可时“收下离开”给供龛的陪葬品；stone_greatsword（两种结局）；离开结局拿走 pendant

# 开场打字：怎么称呼他。比对前用 normalize 去掉空格标点；只要打的字里含有这些词就算
define STONE_RESPECT = ["骑士", "大人", "阁下", "先生", "长官"]
define STONE_INSULT = ["骷髅", "怪物", "亡灵", "死人", "骨头", "僵尸", "鬼"]

# 第二题报名字：普通名字随机回一句（【名字】换成玩家打的字）
define STONE_NAME_REPLIES = [
    "“【名字】……是个不错的名字。”",
    "“【名字】。吾记下了。”",
    "“好名字。很久没有人对吾报过名字了。”",
]

# 第二题的彩蛋：《龙枪编年史》的主要角色。打的字里含有其中任何一个写法就算（英文不分大小写）
define STONE_NAME_EGGS = [
    (["奇蒂拉", "kitiara"], "他的手按上了剑柄。“……那个女人的笑里藏着刀。”"),
    (["阿尔瀚娜", "alhana"], "他伸手摸了摸胸口，那里什么也没有。“……那颗星辰的宝石，吾一直戴到了最后。”"),
    (["坦尼斯", "tanis"], "“坦尼斯……那个总是拿不定主意的半精灵。吾欠他一声道别。”"),
    (["卡拉蒙", "caramon"], "“汝的饭量想必不小。看好汝那个穿红袍的兄弟。”"),
    (["雷斯林", "raistlin"], "“……汝的眼睛里不会有沙漏吧？”"),
    (["泰斯", "tasslehoff"], "“……把手从吾的甲缝里拿出来。还有，那不是汝的东西。”"),
    (["罗拉娜", "laurana"], "“罗拉娜……吾还记得那座高塔上的风，和她的眼泪。”"),
    (["燧石", "flint"], "“一个总爱削木头的老矮人。他这辈子都不肯坐船。”"),
    (["金月", "goldmoon"], "“……金月。那根蓝水晶杖，还在汝手里吗？”"),
    (["河风", "riverwind"], "“河风……那个平原人。他会为了她走到世界尽头。”"),
    (["蒂卡", "tika"], "“……汝的煎锅带了吗？”"),
    (["修玛", "huma"], "他单膝跪了下来。“……汝不是他。可吾还是要向这个名字致敬。”"),
]

init python:
    # 第二题报的名字是不是彩蛋角色：是就返回他的那句话, 不是返回 None
    # 中文名只要打的字里含有就算；英文名要整个打对（不然 human 会被当成 Huma）
    def stone_name_egg(told):
        low = told.lower()
        for names, line in STONE_NAME_EGGS:
            for n in names:
                if (n.isascii() and low == n) or (not n.isascii() and n in low):
                    return line
        return None

label inner_enter:
    # 还没学会初光（没去侧殿）：先提醒一句, 可以退回墓室
    if "dawn" not in known_spells and "inner.met" not in visited:
        menu:
            "前方有强大的邪恶气息，你真的准备好了吗？"

            "走进去":
                pass

            "再准备一下":
                $ enter_location("cave_tomb")
                jump tomb_menu

    # 第一次走进来：先看看神殿本身。寒冷、空、死寂；祭坛和断翼神像在你正前方, 他背对着你跪在祭坛前
    if "inner.met" not in visited:
        nvl clear
        "暗门后是一座比外厅还要高的神殿。冷气贴着地面流动，你呼出的气都成了白雾。"
        "两排石柱撑着看不见的穹顶。其中一根拦腰断了，横倒在过道上，积了厚厚一层灰。远处的正门被塌下来的碎石堵死，一丝光也透不进来。"
        "你的正前方是一座祭坛。祭坛上立着展开双翼的神像，一只翅膀断了，落在祭坛脚下，碎成了几块。"
        "这里没有风，没有水声，什么声音都没有。连你的脚步声都像是被吞了进去。"

    # 踏入神殿：光钻进吊坠, 环位回满（学会过神术才有）。第一次进来一定说；以后环位不满时才说
    if known_spells and ("inner.met" not in visited or spell_slots < SPELL_SLOTS_MAX):
        "当你踏入这座殿堂时，你感到一股细微的光钻进了你的吊坠。你的法术力量恢复了。"
        $ spell_slots = SPELL_SLOTS_MAX

    # 进内厅前自动存档一次：在这里倒下就游戏结束, 读最近的自动档回到这里
    $ renpy.force_autosave(block=True)

    # 问答已经走完, 又回来了
    if "inner.met" in visited:
        "他依然站在祭坛前。"
        # 容忍时他说过陪葬品一件也不许带走, 你却回墓室拿了：开局侵蚀
        if "inner.fought" not in visited and stone_attitude == "tolerate" and "tomb.niche.taken" in visited:
            $ stone_attitude = "corrupt"
            "“汝身上有吾墓中之物。……肮脏之人！”"
            "黑暗从他的甲缝里涌了出来。他拔出了巨剑。"
            jump inner_battle
        # 认可或容忍、还没打起来（问答后从地图走开了）：回到让你选走不走的地方
        if "inner.fought" not in visited and stone_attitude == "approve":
            jump inner_approve_menu
        if "inner.fought" not in visited and stone_attitude == "tolerate":
            jump inner_tolerate_menu
        # 打过了（比如战斗里逃跑）：直接进战斗
        jump inner_battle

    # 拿了供龛里的陪葬品：没有问答, 开局就是侵蚀
    if "tomb.niche.taken" in visited:
        $ visited.add("inner.met")
        $ stone_attitude = "corrupt"
        "祭坛前跪着一个穿全副盔甲的人，背对着你，一柄巨剑插在他身前的石板缝里。他猛地站了起来。"
        "“汝身上有吾墓中之物。……肮脏之人！”"
        "黑暗从他的甲缝里涌了出来。他拔出巨剑，转过身来。"
        jump inner_battle

    "祭坛前跪着一个穿全副盔甲的人，背对着你，一柄巨剑插在他身前的石板缝里。他没有回头。"
    # 他开口：问答的曲子从这里开始, 开打时换成战斗曲（inner_battle）
    $ play_music(MUSIC_STONE_TALK, fade=2.0)
    "“……吾是谁？”"
    "他好像在问你，又好像在问他自己。“吾守在这里太久了，久到忘了自己的名字。……汝又是谁？”"

# ---------- 开场问答 ----------

# 第一题：吾是谁？玩家自己打字（和侧殿念咒文同一个输入框）
label inner_q_name:
    # 问答中锁住地图和火把：中途走开或者点火把, 回来会把初见和问答从头再演一遍。问完（inner_attitude）解锁
    $ map_locked = True
    call screen spell_input("你要如何称呼他？", ok_text="说")
    $ said = _return
    # 点了“返回”时不是字符串, 当成什么也没说
    $ said = normalize(said) if isinstance(said, str) else ""

    if "史东" in said:
        $ stone_named = True
        "“……史东。是了，那是吾名。”"
        # 合成线索的第二个来源：知道名字, 又认出了纹章或誓词其中一样
        if not has_clue("knight_stone") and (has_clue("crown_order") or has_clue("solamnic_oath")):
            $ gain_clue("knight_stone")
    elif any(w in said for w in STONE_INSULT):
        $ stone_rude = True
        # 记下是怎么冒犯他的, 问答完翻脸时说的话不一样（inner_attitude）
        $ visited.add("inner.rude.insult")
        "“无礼。”"
    elif any(w in said for w in STONE_RESPECT):
        "“……也许吧。”"
    else:
        "“……汝也不知道。”"

# 第二题：汝又是谁？也是打字。报什么名字都行, 他夸一句；
# 报出《龙枪编年史》的主要角色, 是小说里的史东对老朋友的彩蛋（STONE_NAME_EGGS）。公开发布前要拿掉
label inner_q_who:
    "“汝又是谁？”"
    call screen spell_input("你要如何介绍自己？", ok_text="说")
    $ told = normalize(_return) if isinstance(_return, str) else ""
    $ egg = stone_name_egg(told)
    if not told:
        "“……汝不愿说。也罢。”"
    elif egg:
        "[egg]"
    else:
        # 玩家打的字里可能有 [ 或 {, 要转义, 不然会被当成变量或文字标签
        $ told_safe = told.replace("[", "[[").replace("{", "{{")
        $ name_reply = renpy.random.choice(STONE_NAME_REPLIES).replace("【名字】", told_safe)
        "[name_reply]"

# 第三题：汝为何来此？
label inner_q_why:
    menu:
        "“汝为何来此？”"

        "“我听过这里的故事。”":
            "“故事……原来吾已经成了故事。”"

        "“来找宝藏的。”":
            $ stone_rude = True
            $ visited.add("inner.rude.treasure")
            "“盗墓之徒。”"

        "“我也不知道。”":
            "“……和吾一样。”"

    # 第四题只在打出了“史东”以后问
    if stone_named:
        jump inner_q_how
    jump inner_attitude

label inner_q_how:
    menu:
        "“汝如何知道吾名？”"

        "“你的墓上刻着。”":
            "“吾的墓……”他低头看着自己的手甲。“是了。吾已经死了。”"

        "“侧殿的祭司告诉我的。”" if has_clue("priest_booklet"):
            "“……或许存在，但吾已经不记得了。”"

# ---------- 问完以后：他的态度 ----------

label inner_attitude:
    $ visited.add("inner.met")
    $ map_locked = False
    # 冒犯过他：问答一结束就翻脸。按冒犯的方式说不同的话, 免得前面刚答对名字、这里突然翻脸显得没头没尾
    if stone_rude:
        $ stone_attitude = "hostile"
        if "inner.rude.treasure" in visited and stone_named:
            "“汝唤回了吾的名字，吾本该谢汝。”他沉默了片刻，声音冷了下去。"
            "“可汝是为了主的殿堂里的财宝而来。吾在这里守了数十年，正待汝这样的人。”"
        elif "inner.rude.treasure" in visited:
            "“为了财宝，闯进主的殿堂，惊扰亡者的安眠。”"
            "“吾在这里守了数十年，正待汝这样的人。”"
        else:
            "“汝竟那样称呼吾。”"
            "“吾是骑士。纵使死了，也还是骑士。吾不会对一个无礼之徒低头。”"
        "他站了起来，甲片一片片作响。他握紧手甲，朝你走了过来。“离开这里，否则吾就亲手把汝扔出去。”"
        jump inner_battle
    elif stone_named:
        $ stone_attitude = "approve"
        "“……汝让吾想起了自己的名字。汝的探索就到此为止罢。吾墓中的东西，汝可以拿走。离开吧。”{nw}"
        jump inner_approve_menu
    else:
        $ stone_attitude = "tolerate"
        jump inner_tolerate_menu

# 认可：可以先问他几个问题（每个只问一次）, 再选走不走
label inner_approve_menu:
    menu:
        "这里的主人是谁？你守护的神是谁？" if "inner.ask.god" not in visited:
            $ visited.add("inner.ask.god")
            "“主……”他停了很久。“吾想不起来了。只记得祂的光。”"
            jump inner_approve_menu

        "驭光者是谁？" if "inner.ask.lightbearer" not in visited and (has_clue("lightbearer_symbol") or has_clue("prayer_lightbearer")):
            $ visited.add("inner.ask.lightbearer")
            "“……这个名字，吾好像听过。”他摇了摇头。"
            jump inner_approve_menu

        "给他看你的吊坠" if "inner.ask.pendant" not in visited:
            $ visited.add("inner.ask.pendant")
            "他看了很久。“……吾不认得。”"
            jump inner_approve_menu

        "侧殿的祭司" if "inner.ask.priest" not in visited and has_clue("priest_booklet"):
            $ visited.add("inner.ask.priest")
            "“是谁？”"
            jump inner_approve_menu

        "你为什么会醒过来？" if "inner.ask.wake" not in visited:
            $ visited.add("inner.ask.wake")
            "“吾立过誓。誓言……比死更长。”"
            jump inner_approve_menu

        "收下陪葬品，离开" if "tomb.niche.taken" not in visited:
            $ visited.add("tomb.niche.taken")
            $ gain_items({"silver_chalice": 1, "ancient_gold": 12, "crown_ring": 1})
            jump inner_leave_ending

        # 他准许以后, 你已经自己去供龛拿过了：直接走
        "离开" if "tomb.niche.taken" in visited:
            jump inner_leave_ending

        "“我不能走。”":
            jump inner_refuse

# 容忍：准你走, 但不准带走陪葬品
label inner_tolerate_menu:
    menu:
        "“……够了。吾准许汝离开。但吾墓中之物，一件也不许带走。”"

        "离开":
            jump inner_leave_ending

        "“我不能走。”":
            jump inner_refuse

# 前两档里不走：变成敌意
label inner_refuse:
    $ stone_attitude = "hostile"
    "“那便来吧。”"
    jump inner_battle

# ---------- 战斗 ----------
# 开局的战意看开场的态度：拿了陪葬品是侵蚀, 其余是守誓。敌意和侵蚀时他先手。
# 输了就游戏结束, 玩家读档（进内厅前自动存过一次档）。

label inner_battle:
    $ visited.add("inner.fought")
    $ inner_stance = "corrupt" if stone_attitude == "corrupt" else "oath"
    $ inner_first = stone_attitude in ("hostile", "corrupt")
    # 开打：问答的曲子换成战斗曲（不管守誓还是侵蚀开局）。吊坠复活以后换成逆转曲（player_down）
    $ play_music(MUSIC_STONE_FIGHT, fade=0.5)
    # 拿了陪葬品就没有吊坠复活
    call battle("stone", enemy_first=inner_first, stance=inner_stance, revive=(stone_attitude != "corrupt"))
    # 输了就游戏结束（进内厅前已经自动存过档）。第一次倒下有吊坠复活（battle 的 player_down）, 不会走到这里
    if _return == "lose":
        jump game_over
    if _return == "flee":
        # 守誓时他不追, 侵蚀时先挨一剑（battle_menu 的“逃跑！”）。再进来时他已经平静下来, 又是守誓
        "你迅速退回了暗门后面。"
        $ enter_location("cave_tomb")
        jump tomb_menu
    # 安息结局：动摇时响起的那首神殿曲（MUSIC_WAVER）不停, 一直放到 Demo 结束。他醒悟的那一刻, 神殿的音乐就是他的安息
    # 2026-12-07：放到出洞看完吊坠为止, 黑底的《苏醒之歌》换成《月光》（prologue.rpy 的 awake_song）
    if _return == "pacified":
        $ play_music(MUSIC_WAVER)
        jump inner_rest
    # 击倒结局：战斗曲淡出, 战后的话在安静里说
    $ renpy.music.stop(channel="music", fadeout=3.0)
    jump inner_down

# ---------- 战斗里的“交谈”：动摇时回答他的自问 ----------
# 只在动摇时出现（battle_talk）。答到第几题记在 enemy_waver_step（0、1、2）。
#   第一题：从笔记里选, 认“王冠骑士史东”或“墓志铭”（2026-12-07 起）；选错他本能地出手一次, 题目不换。
#   第二、三题：左上角提示“涌入大脑”, 多出一个淡金色的选项, 那不是伊斯平自己的话。
# 每答对一题, 光芒状态下神殿的光亮一分：伤势恢复一级, 灵感 +1。
label stone_talk:
    # 同一回合里答完第二题就接着说话：回合开头那句“送他安息罢”还没说过, 先补上
    if enemy_waver_step == 2 and "waver_voice_2" not in talk_used:
        $ talk_used.add("waver_voice_2")
        "送他安息罢，伊斯平。"
    if enemy_waver_step >= 1:
        $ renpy.notify("你感觉有什么东西涌入了大脑。")

    menu (keep_page=True):
        "{color=#e8c170}【笔记】{/color}从笔记里挑一件说" if enemy_waver_step == 0:
            call screen belongings(pick=True, tab="notes")
            $ picked = _return
            if not isinstance(picked, str):
                $ ap += 1
                return None
            # 改稿（37）：墓志铭、王冠纹章沾边, 他不打你, 只是还没想起来（用掉这次行动, 题目不换）。待润色
            # 2026-12-07 作者：墓志铭单独就算答对第一题（当面念出他的名字；《苏醒之歌》“忘了自己的名”）。
            # 合成的「王冠骑士史东」照旧, 台词更完整。旧写法注释在下面
            # [改稿前] if picked == "knight_oath":
            # [改稿前]     "“你墓上刻着两句。‘史东。荣耀即是吾命。’”"
            # [改稿前]     "史东的拳头停住了。“是吾的名字。……汝还知道什么？”"
            # [改稿前]     return None
            if picked == "knight_oath":
                "“你墓上刻着两句。‘史东。荣耀即是吾命。’”"
                # 【待润色】后半句接第二题（“你坚守了你的誓言”回答的就是“吾究竟在做什么”）
                "史东的拳头停住了。“是吾的名字……吾是史东。……那吾究竟在做什么？”"
                call stone_answer_right
                return None
            if picked == "crown_order":
                "他垂眼看自己的盾。“王冠……吾曾佩过它。”"
                return None
            if picked != "knight_stone":
                "“不……不对！”"
                $ play_sfx("gauntlet_punch.mp3")
                "他本能地挥出一拳，砸在你身上。"
                $ hp -= roll_damage((1, 6, 4))
                "你受伤了。"
                return None
            "“王冠骑士……史东。吾是史东。……那吾究竟在做什么？”"
            call stone_answer_right
            return None

        "{color=#e8c170}你坚守了你的誓言，你做得很好。{/color}" if enemy_waver_step == 1:
            "“吾……坚守了？……那主为何不回答吾？”"
            call stone_answer_right
            return None

        "{color=#e8c170}安息罢，史东。{/color}" if enemy_waver_step == 2:
            jump stone_awaken

        "算了":
            $ ap += 1
            return None

# 答对一题：进到下一题；光芒状态下神殿的光亮一分
label stone_answer_right:
    $ enemy_waver_step += 1
    if light_state:
        $ play_sfx("heal.mp3")
        "神殿里的光又亮了一分。"
        $ recover_injury()
        $ inspiration = min(inspiration + 1, INSPIRATION_MAX)
    return

# 醒悟：答完第三题。战斗到此结束（返回 pacified）
label stone_awaken:
    "“哈……哈哈哈。”他盔下的骸骨面孔在颤动。巨剑从他手里滑了下来。"
    "“吾终于听到了。主的声音……它在回应汝。”"
    "你看到一道光自雕像传入你的吊坠，再漫上他的身躯。渐渐地，他眼中跳动的火焰越来越沉静。"
    return "pacified"

# ---------- 战后：击倒结局 ----------

label inner_down:
    # 结局开始：锁住地图和火把按钮, 点了会走出内厅, 或者跳回内厅入口重新开打
    $ map_locked = True
    nvl clear
    "他单膝跪地，头盔裂开了。“……汝赢了，汝很强。已经很久……没有人赢过吾了。”"
    "说完最后一句，他的盔甲一件件散落在祭坛前，里面是空的。"
    # 记下是哪种结局：第二章贝克林问起史东时讲法不同（becklin_topics.rpy）
    $ visited.add("inner.end.down")
    "巨剑留在地上。你把它拾了起来。"
    $ gain_item("stone_greatsword")
    # 裹尸布和巨剑一起拿到：第二章进城时用它包剑（平民不准在城里佩长剑）
    # 作者已润色 2026-11-21：
    "盔甲堆里还落着一块裹尸布，边上绣着一圈褪色的王冠。你顺手用它把巨剑裹了起来。"
    $ gain_item("shroud")
    jump inner_finale

# ---------- 战后：安息结局 ----------

label inner_rest:
    # 结局开始：锁住地图和火把按钮（同 inner_down）
    $ map_locked = True
    nvl clear
    $ visited.add("inner.end.rest")
    "他放下了剑，对着你胸口的光跪了下来。“……吾错了。主没有抛弃世界。”“阁下，吾对汝深表歉意。”"

label inner_rest_menu:
    menu:
        "你为什么在这里？" if "inner.rest.why" not in visited:
            $ visited.add("inner.rest.why")
            "“吾立誓死后亦守此殿。后来祈祷没有了回应，誓言却还在，它把吾从棺里拉了起来。”"
            jump inner_rest_menu

        "这枚吊坠……" if "inner.rest.pendant" not in visited:
            $ visited.add("inner.rest.pendant")
            "“那是主的光。吾等了数十年，它却在汝的胸口亮了起来。”"
            jump inner_rest_menu

        "侧殿的祭司" if "inner.rest.priest" not in visited and has_clue("priest_booklet"):
            $ visited.add("inner.rest.priest")
            "“他也坚守了他的誓言，吾为他欣慰。如果可以，也让他解脱罢。”"
            jump inner_rest_menu

        "我该去哪里？" if "inner.rest.where" not in visited:
            $ visited.add("inner.rest.where")
            "“吾不知道。但那光会指引汝的道路。”"
            jump inner_rest_menu

        "告别":
            pass

    "“阁下，接近死亡的人能看到更多。”"
    "“汝身上承担着这个世界的重量。”"
    "“黑暗会靠近汝，吞噬汝的神智，致汝疯狂，如同吾一般。”"
    "“汝的道路艰险无比。”"
    "“但汝会有一帮很好的同行者，共同前行。”"
    "“也会有一帮独特的后继者，他们会接过汝的担子，继续汝未竟的事业。”"
    "“待汝死亡临近时，数不尽的人会感谢汝，会记住汝。”"
    "“感谢汝让吾恢复了神智。如今，这具残破的身躯已难以继续活动。”"
    "他正要取下身旁的巨剑，目光却停在你背后。"
    "“旅人啊，汝身上背的是？”"
    "“一把鲁特琴。”你拍了拍琴背，“我是个吟游诗人。”"
    "史东顿了一顿，盔缝里那点将熄的火轻轻晃了一下。"
    "“吟游诗人……”他低声念了一遍，“真好。吾在这殿里守了太久，久到连自己的名字都忘了。外头的人，大概早就把我们忘干净了罢。”"
    "“如果汝愿意，把吾的故事也带出去罢。”"
    "说着，他将巨剑递入你的手中。"
    $ gain_item("stone_greatsword")
    # 裹尸布和巨剑一起拿到：第二章进城时用它包剑（平民不准在城里佩长剑）
    "他又解下肩上那块裹尸布，边上绣着一圈褪色的王冠。他用它把剑身裹好，一并交给了你。"
    $ gain_item("shroud")
    "“拜托了。”"
    "他转过身，穿过你来时的那道暗门，走回了墓室。"
    menu:
        "跟过去":
            "他躺进了自己的石棺，双手交叠在胸前，和棺盖上的卧像一模一样。"
            "你帮他合上了棺盖。"
        "留在原地":
            "暗门后传来石头摩擦的声音，然后就再也没有动静了。"
    jump inner_finale

# ---------- 收尾（两种结局共用） ----------

label inner_finale:
    nvl clear
    # ---- 改稿（38），旧稿注释在下面 ----
    # [改稿前] "你回到祭坛前。吊坠和断翼的神像一起亮了起来，可只亮了一部分，剩下的部分仍然暗着。"
    # [改稿前] "就亮一半？这玩意儿还带分期的？"
    # [改稿前] "你决定去卡拉曼。那里的图书馆里，也许有人认得这枚吊坠。"
    # [改稿前] # 主线推进：第一章完成。击倒和安息两种结局都走到这里；离开结局（没被选中）不推进
    # [改稿前] $ story_stage = max(story_stage, STAGE_CH1_DONE)
    # [改稿前] nvl clear
    # [改稿前] # 安息结局：史东成了一颗星（作者已定，2026-11-20）。心里话接节庆点篝火时村长那句, 只在第一章里有
    # [改稿前] if "inner.end.rest" in visited:
        # [改稿前] "你走出山洞，天正蒙蒙亮起，星星一颗颗淡了下去，只有一颗还亮着，你不记得刚才见过它。"
        # [改稿前] if from_village():
            # [改稿前] "……他也找到回去的路了吗？"
    # [改稿前] else:
        # [改稿前] "你走出山洞，天正蒙蒙亮起，你似乎看到了远处的星星在一闪一闪。"
    # 主线推进：第一章完成。击倒和安息两种结局都走到这里；离开结局（没被选中）不推进
    $ story_stage = max(story_stage, STAGE_CH1_DONE)
    # 安息结局（38）：先出洞看星, 下山路上才发现吊坠只亮了一半。待润色
    if "inner.end.rest" in visited:
        "你回到祭坛前。吊坠跟着断翼的神像亮了起来。你把它收入领口，沿着来路走出了山洞。"
        "天蒙蒙亮了。满天星星一颗接一颗淡下去，只有北边那颗永明星，照旧亮着。"
        "你转过头，往村子的方向看了一眼。海崖那头的天上多了一颗星，你不记得昨晚见过它。"
        "它垂得很低，从山腰望过去，正好落在海崖边荆棘堡残塔的顶上。"
        if "keep.seen" in visited:
            "{think}老人们说，看守灯塔的人后来进了山，在山里睡下了，那盏灯也就灭了。{/think}"
            "{think}……看样子不是这样呢。{/think}"
        elif from_village():
            "{think}……他也找到回去的路了吗？{/think}"
        "你在洞口站了很久，清晨的山风吹得斗篷猎猎作响。背后用裹尸布包着的那柄巨剑沉得很，压得肩膀生疼。"
        "“骑士啊……”你低声念了一句，忍不住轻笑了一声。"
        "从前只在图画书里看过，后来在路上撞见过一回，只觉得他们骑着高头大马，穿着雪亮的板甲，威风得很。"
        "你抬手拍了拍背后沉甸甸的布包，又摸了摸肩上的鲁特琴。“走罢。”"
        nvl clear
        "下山的时候，吊坠隔着衣服碰了碰你的胸口。你拿出来看。只有半圈有光，另一半还是暗的。中心城的图书馆里，也许有人认得它。"
        # 黑底淡入《苏醒之歌》→ 第一章，完（作者 2026-12-07；prologue.rpy 的 awake_song）。唱完回主菜单
        call awake_song
        return
    else:
        # 击倒结局照旧
        "你回到祭坛前。吊坠和断翼的神像一起亮了起来，可只亮了一部分，剩下的部分仍然暗着。"
        "就亮一半？这玩意儿还带分期的？"
        "你决定去中心城。那里的图书馆里，也许有人认得这枚吊坠。"
        nvl clear
        "你走出山洞，天正蒙蒙亮起，你似乎看到了远处的星星在一闪一闪。"
    "Godseeker"
    "（Demo 结束）"
    return

# ---------- 离开结局 ----------
# 认可时带着陪葬品走, 容忍时空手走。最后一句都一样：吊坠不见了。这是“没有被选中”的结局。

label inner_leave_ending:
    # 和平离开：曲子慢慢淡出, 洞外只有风声
    $ renpy.music.stop(channel="music", fadeout=3.0)
    nvl clear
    if "tomb.niche.taken" in visited:
        "你揣着沉甸甸的陪葬品，沿着来路走出了山洞。"
    else:
        "你空着手，沿着来路走出了山洞。"
    "洞外的风还是那么冷。"
    $ lose_item("pendant")
    "你发现那枚白金吊坠，不知什么时候不见了。"
    # 提前结束的结局：没拿到巨剑, 也就没有踏上使命（正篇从拿到巨剑的两种结局接下去）。（洞口的“未曾踏入”已删, 2026-11-21）
    "【结局：未曾启程】"
    return
