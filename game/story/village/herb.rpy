# 第一章下午：婆婆的草药小屋。文案以 Claude Docs「第一章下午：待润色汇总」第二十三节为准, 规则以「草药图鉴」为准（作者 2026-11-25 定）。
# 流程：到门口 → 敲门 → 寒暄（循环选项）→ 交代（问到今晚节庆就接上）→ 配药（药架卡片和锅：作者自己写）→ 一起尝 → 收尾
# 台词除了标“作者的句子”的, 都是 Claude 的草稿, 待润色。
#
# 写的 visited 标记：
#   herb.seen                        第一次到门口（两段心声只说一次）
#   herb.smell                       察觉被动过了, 闻出在熬接骨草膏
#   herb.chat.health / .brew / .room / .fest   寒暄问过的话头；herb.askedback 她反过来问过你这几年
#   herb.task                        她交代了配润喉茶（之后进门直接接着配, 不再寒暄）
#   herb.done                        配完、尝完、拿到方子和书
#   tea.ok / tea.fail                茶做成了 / 做坏了（做坏了晚上她送一份到广场）
#   tea.valerian                     放了缬草：能喝, 晚上直接开唱时犯困, 表演劣势（festival.rpy 的 festival_song_open）
#   tea.belladonna / tea.foxglove    放了颠茄 / 毛地黄（下午口干、恶心；晚上各一句）
#   herb.delivered                   晚上她把茶送到了

# 门口闻出药味的察觉被动难度（候选, 规格没写数）
define HERB_SMELL_DC = 10

# 寒暄聊了几个话头（聊满两个, 她反过来问你一次）
default herb_topics = 0

# ---------- 配药的接口 ----------
# 界面在 screens/herb_brew.rpy, 流程在本文件末尾的 label herb_brew：取药 → 配比 → 火候。
# 火候里放进锅的东西记在下面两个字典, 一起尝（herb_taste）就照这两个判定。草药 id 和数据见 systems/herbs.rpy。
# 规格④只写了几种拿错的药；没写到的、无害的草放进去不影响结果（规格：多放了无害的药照样成）。
# 界面里的被动检定都走 herb_passive：《草药通识》在背包里会 +1（systems/checks.rpy）。书是收尾时才给的, 第一次配茶时还没有。
default brew_pot = {}     # 草药 id -> 放了几份
default brew_stage = {}   # 草药 id -> 在第几个阶段放进去的（1–7, 见 POT_STAGES）

# 锅的七个阶段（文案见第二十三节“配药时的几句”, 待润色）。界面要用就拿, 不用可以删
define POT_STAGES = [
    "冷水。",
    "锅底冒出了细泡。",
    "小泡连成了串。",
    "水滚开了。",
    "水少了一截，颜色变深了。",
    "你把锅端下了火。",
    "锅晾到摸着不烫手了。",
]
# 医药被动（DC 12）过了, 到该放的阶段的心声：阶段 -> 那一句
# 一起尝：做成了的点评（tea_judge 的 notes -> 那一句）。好几句接在一起说。台词照第二十三节；no_honey 是 Claude 补的：没放蜜算做成, 作者 2026-11-28 定了
define TEA_REMARKS = {
    "lic_sweet": "“甜了点，不碍事。”",
    "lic_late": "“淡了。甜棍子得早下锅。”",
    "sage_boiled": "“香味跑了。耗子耳朵不能滚着煮。”",
    "no_honey": "“蜜呢？没蜜就是一碗苦汤。……凑合能喝。”",
    "honey_hot": "“蜜下早了，劲儿没了。”",
    "thyme": "“哟，还换了个方子？”",
    "mint": "喝下去嗓子里凉飕飕的。",
    "chamomile": "有点苹果味，喝完你打了个哈欠。",
    "valerian": "一股臭袜子味。她皱起眉头：“你放了臭根？今晚可别唱着唱着睡着了。”",
}
# 一起尝：做坏了的那句（tea_judge 的第一个返回值 -> 那一句）。aconite、datura、nothing 是 Claude 补的, 作者 2026-11-28 定了照这样
define TEA_FAILS = {
    "lic_low": "喝下去，嗓子反倒更干了。“耗子耳朵放多了。”",
    "lic_high": "甜得齁嗓子，你咂了半天。",
    "wormwood": "苦得两个人一起吐了出来。",
    "comfrey": "她把碗一放：“这是外敷的，喝了伤肝！”",
    "belladonna": "喝一口，嘴里就发干。她一把夺过碗，扳着你的脸看你的眼睛：“甜樱桃！你放了甜樱桃！”",
    "foxglove": "苦。她刚沾了沾嘴唇，脸色就变了，抠着你的嘴让你吐出来。",
    "aconite": "她还没端到嘴边，先闻了一下，脸色就变了，一把把碗扣在了桌上：“狼头草！这东西沾一点都要命！”",
    "datura": "她抿了一小口，立刻吐了出来：“鬼喇叭！喝了要看见鬼的！”",
    "nothing": "一锅草汤，什么味儿都有，就是没有润喉茶的味儿。",
}

define POT_HINTS = {
    1: "该下甜棍子了。",
    6: "锅歇了。该丢耗子耳朵，盖上闷着。",
    7: "不烫手了。该放蜜了。",
}

init python:
    # 尝出来的结果。返回 (做坏了的原因 或 None, 做成了时的点评列表)
    # 规则见「草药图鉴」④：拿错药按现实后果；比例和火候的错要么只换来一句点评, 要么直接做坏；不减份数
    def tea_judge():
        pot, st = brew_pot, brew_stage
        # 拿错了药：做坏了。最要命的先说
        # 乌头、曼陀罗：规格④的表里没写, 算做坏（作者 2026-11-28 定）
        for bad in ("aconite", "foxglove", "datura", "belladonna", "comfrey", "wormwood"):
            if pot.get(bad, 0) > 0:
                return bad, []
        lic = pot.get("licorice", 0)
        # 主料没放：规格说“什么都没对上，就是一锅没什么用的汤”
        if lic == 0 or pot.get("sage", 0) == 0:
            return "nothing", []
        if lic == 1:
            return "lic_low", []
        if lic >= 6:
            return "lic_high", []
        notes = []
        if lic >= 4:
            notes.append("lic_sweet")
        if st.get("licorice", 1) > 3:
            notes.append("lic_late")
        if st.get("sage", 6) < 6:
            notes.append("sage_boiled")
        if pot.get("honey", 0) == 0:
            notes.append("no_honey")
        elif st.get("honey", 7) < 7:
            notes.append("honey_hot")
        for herb in ("thyme", "mint", "chamomile", "valerian"):
            if pot.get(herb, 0) > 0:
                notes.append(herb)
        return None, notes

    # 做成了的份数：d20 不加调整值。1–7 一份, 8–12 两份, 13–17 三份, 18–20 四份（规格已定）
    def tea_portions():
        roll = renpy.random.randint(1, 20)
        if roll >= 18:
            return 4
        elif roll >= 13:
            return 3
        elif roll >= 8:
            return 2
        return 1

# ---------- 到门口 ----------
label herb_enter:
    call day_arrive
    if "herb.done" in visited:
        jump herb_after
    if "herb.task" in visited:
        # 交代完、还没配就走开了（配药时地图是锁着的, 一般走不到这里）
        jump herb_task_brew
    if "herb.seen" in visited:
        "屋里热烘烘的，一股苦草味扑面而来。灶上那口黑锅还在咕嘟咕嘟冒泡。"
        jump herb_menu

    $ visited.add("herb.seen")
    # 作者润色过（2026-11-28）, 后半是心声
    # ---- 改稿（14），旧稿注释在下面 ----
    # [改稿前] "林子边上一间矮屋，屋檐底下挂满了一串一串晒干的草。烟囱在冒烟。{think}小时候你常被她叫来打下手：搬柴、看火、然后把晒好的草一捊一捊扎起来。婆婆是个好人，你扎错了她也会不骂你，就拿草根敲敲你的脑门。生病的时候也基本是她照顾，当然，你也理所应当的在这里做过一段时间的帮工。{/think}"
    "屋檐下挂满一束束干草。你抬手替她把松开的那一束扎紧。{think}小时候常替她干这个，扎反了，她就拣根草梗敲敲你的脑门。后来有一回你烧得起不了床，也是她守在床边，一勺一勺给你喂的水。{/think}"
    # 察觉被动（暗骰）, 成败都显示（作者 2026-11-28）
    $ herb_smell_ok = passive_check("perception", HERB_SMELL_DC)
    $ ptag = passive_tag("perception", herb_smell_ok)
    if herb_smell_ok:
        $ visited.add("herb.smell")
        "[ptag]还没到门口，一股熬草根的苦味就先飘了出来，底下还压着点烂海草味。"
        # 荆棘堡地窖里翻过民兵的箱子, 闻过那罐药膏
        if "keep.cellar.box" in visited:
            "跟地窖里那罐药膏一个味儿。"
    else:
        "[ptag]"
    nvl clear
    # ---- 改稿（14），旧稿注释在下面 ----
    # [改稿前] "你敲了敲门。“等一下等一下，正在忙！”屋里一阵叮叮当当，门才开了一条缝。"
    # [改稿前] # 作者的句子
    # [改稿前] "“哦，是小伊斯平，你回来了。”她把门拉开，从头到脚打量了你一遍：“长高了。快进来，外头风大。”"
    "门里喊：“谁在外头动我的草？”"
    "“给您扎紧点！”"
    "门闩立刻响了。“小伊斯平？你回来啦。”她把门拉开，从头到脚打量了你一遍：“长高了。快进来，外头风大。”"
    # 后半是心声, 接贝克林出场那句“在婆婆的炼药锅里撒尿”。作者润色过（2026-11-28）
    # 作者的新点子（还没写）：夜聊时跟贝克林提起去看过婆婆, 她说其实婆婆早就知道了, 看你们年纪小没计较
    "屋里热得发闷。灶上一口黑锅正咕嘟咕嘟冒泡，整面墙都是木药架，码得满满当当，最高一层那几只陶罐口上还绑着红绳。桌上摊着一本翻烂了的厚书。{think}灶上还是那口黑锅。小时候你和贝克林往里头撒过一泡尿，至今也没人知道是哪个倒霉蛋遭了殃。{/think}"

# ---------- 寒暄（循环选项） ----------
label herb_menu:
    menu:
        "你要做什么？"

        "“您身子骨还好吗？”" if "herb.chat.health" not in visited:
            $ visited.add("herb.chat.health")
            "“好着呢，就是眼睛不如从前，挑草得凑到窗边。”她摆摆手，上下扫你一眼，“问我干什么，倒把自己饿成这副模样。非往外头跑什么，村里又不是养不起你。”"
            jump herb_chatted

        "“婆婆，你又在熬接骨草膏？”" if "herb.chat.brew" not in visited and "herb.smell" in visited:
            $ visited.add("herb.chat.brew")
            jump herb_brew_talk

        "“婆婆，你又在熬什么？”" if "herb.chat.brew" not in visited and "herb.smell" not in visited:
            $ visited.add("herb.chat.brew")
            jump herb_brew_talk

        "“屋里好像跟以前一个样。”" if "herb.chat.room" not in visited:
            $ visited.add("herb.chat.room")
            "药架还是那面墙，罐子比从前多了几只。“规矩也跟从前一样，”她顺着你的视线看过去，“没我点头，顶上绑红绳的不许乱碰。长大了也一样，照抽屁股。”"
            jump herb_chatted

        # 问完就接交代
        "“今晚节庆您去吗？”" if "herb.chat.fest" not in visited:
            $ visited.add("herb.chat.fest")
            # ---- 改稿（15），旧稿注释在下面 ----
            # [改稿前] "“去，哪年没去。”"
            # [改稿前] jump herb_task
            "“去。锅里这点熬好我就过去。你呢，琴带回来了？”"
            "“带着呢。”"
            "她抬手指指架子：“那润喉茶还会不会配？手痒的话，自己来一罐。”"
            menu:
                "“我来。您替我尝一口。”":
                    jump herb_task
                "“我还想在村里走走，晚点来。”":
                    $ visited.add("herb.offered")
                    "“去吧。炉边那口小锅给你留着。”"
                    jump herb_menu

        "把炉边的小锅架起来" if "herb.offered" in visited and "herb.task" not in visited:
            jump herb_task

label herb_brew_talk:
    "“给民兵熬的。那帮蠢小子，练一回伤一回，一罐连月底都撑不到。”她往锅里搅了一下，“这回多加了把泡泡草，味儿冲点，见效快。”"

# 聊满两个话头, 她反过来问你一次
label herb_chatted:
    $ herb_topics += 1
    if herb_topics >= 2 and "herb.askedback" not in visited:
        $ visited.add("herb.askedback")
        "“这几年在外头，吃得饱吗？”你把跟大婶说的又说了一遍。"
        if origin == "pilgrim":
            "“朝圣的路上病的人多。你没少帮着熬药吧？”“熬过几回。”“没白教你。”"
        elif origin == "scribe":
            "“抄书？抄的什么书？有没有讲草药的？”“有一本，不过肯定是不如您的桌上那本啦。”她笑了。"
        elif origin == "wilds":
            "“别的地方的草，跟咱们这儿的一样不一样？”“长得差不多，不过没有您这样的人教我，我都不敢随便乱碰。”“那你还能活着回来。”"
        elif origin == "street":
            "“卖唱的？那嗓子可得好好养着。”"
    jump herb_menu

# ---------- 交代：自己配润喉茶 ----------
label herb_task:
    $ visited.add("herb.task")
    # 从交代到收尾是连着的, 锁住地图（收尾时解开）
    $ map_locked = True
    # ---- 改稿（15），旧稿注释在下面 ----
    # [改稿前] "“对了，既然你回来了，今晚就是你唱了？”她看了一眼锅，“嗓子得润润。我这儿走不开，你自己配一副润喉茶。你学过的。”"
    # [改稿前] $ gain_item("herb_note")
    # [改稿前] "她从围裙兜里摸出一张油乎乎的单子，塞给你。“架子上的随你拿。认不得的，桌上有书。”"
    $ gain_item("herb_note")
    "她取出旧单子：“熬成什么样我都只尝一口啊。”她把单子塞给你，“架子上的随你拿。认不得的，桌上有书。”"
    "{size=-6}{color=#9a8f7e}（单子收进了随身物品，随时可以拿出来看。）{/color}{/size}"

label herb_task_brew:
    $ map_locked = True
    $ brew_pot = {}
    $ brew_stage = {}
    $ brew_hand = {}
    nvl clear
    call herb_brew
    # 手上没用完的放回药架（规格：火候结束后全部失去）
    $ brew_hand = {}
    "你把剩下的放了回去。"

# ---------- 一起尝 ----------
label herb_taste:
    nvl clear
    $ tea_bad, tea_notes = tea_judge()

    if tea_bad is None:
        $ visited.add("tea.ok")
        if "valerian" in tea_notes:
            $ visited.add("tea.valerian")
        # 尝的动作、结果、几句点评合成一段（作者 2026-11-28 整合）。点评见 TEA_REMARKS
        $ tea_line = "她也盛了一小碗，吹了吹，抿了一口。" + ("".join(TEA_REMARKS[k] for k in tea_notes) if tea_notes else "“嗯。”又抿一口，“没白教你。”")
        "[tea_line]"
        $ tea_n = tea_portions()
        $ gain_item("throat_tea", tea_n)
        $ tea_jars = ["一只", "两只", "三只", "四只"][tea_n - 1]
        "你把茶分装进了[tea_jars]小罐子。"
    else:
        $ visited.add("tea.fail")
        if tea_bad in ("belladonna", "foxglove"):
            $ visited.add("tea." + tea_bad)
        # 尝的动作、怎么坏的、“算了算了”合成一段（作者 2026-11-28 整合）。见 TEA_FAILS
        $ tea_line = "她也盛了一小碗，吹了吹，抿了一口。" + TEA_FAILS.get(tea_bad, TEA_FAILS["nothing"]) + "“算了算了。”她把锅端到一边，“我之后给你做一份，晚上给你送过去。”"
        "[tea_line]"

# ---------- 收尾（不论成败） ----------
    nvl clear
    $ gain_item("herb_recipes")
    $ gain_item("herb_book")
    "她从抽屉里翻出两张泛黄的旧纸，上头全是她那手歪歪扭扭的字：一张润喉茶，一张接骨草膏。“收着。在外头磕了碰了，自己熬。”"
    "她又把桌上那本翻烂的书合上，往你怀里一塞：“这个也拿走。我早背熟了。”"
    "{size=-6}{color=#9a8f7e}（《草药通识》收进了随身物品。认草药、配药、在野外找吃的，带着它会更有把握。）{/color}{/size}"
    "“去吧去吧，晚上好好唱。”"
    $ visited.add("herb.done")
    $ map_locked = False
    jump herb_after_menu

# 地图上的 hub：人已经在屋里, 只想回到菜单
label herb_hub:
    if "herb.done" in visited:
        jump herb_after_menu
    jump herb_menu

# ---------- 之后再来 ----------
label herb_after:
    if "tea.fail" in visited and "herb.delivered" not in visited:
        # 【Claude 补的, 待润色】茶还没送, “茶喝了没有”接不上
        "婆婆在屋里捣药，冲你摆摆手：“茶还没好，晚上给你送过去。”"
    else:
        "婆婆在屋里捣药，冲你摆摆手：“茶喝了没有？”"

label herb_after_menu:
    menu:
        "你要做什么？"

        "坐一会儿":
            "屋里一股草药味。灶上的锅还在咕嘟咕嘟地响。"
            jump herb_after_menu

# ---------- 晚上送茶（festival.rpy 的 square_gong, 点完篝火调用） ----------
label herb_night:
    # 喝了毛地黄：晚上看篝火周围有一圈黄绿色光晕（规格一句描写）。【待润色】
    if "tea.foxglove" in visited:
        "你盯着篝火看了一会儿，火苗四周晕开一圈黄绿色的光，眨眨眼也散不掉。"
    if "tea.fail" in visited and "herb.delivered" not in visited:
        $ visited.add("herb.delivered")
        "婆婆从人堆里挤过来，往你手里塞了一只还温着的小罐子：“趁热喝。别糟蹋了嗓子。”"
        if "tea.belladonna" in visited:
            # 颠茄：下午口干, 她这份茶刚好抵掉（规格）。【待润色】
            "你仰头喝了。下午一直发干的嘴，总算润过来了。"
        else:
            $ gain_item("throat_tea")
    return

# ---------- 配药：取药 → 配比 → 火候（界面在 screens/herb_brew.rpy） ----------
# 配比可以“回药架”再拿, 所以取药和配比之间来回走；进了火候就不能回头
label herb_brew:
    $ brew_now = 1
    # 被动检定是暗骰：先在这里掷好存起来, screen 只管显示（screen 里掷会一直重掷）
    $ herb_roll_cards()
    $ brew_remember = herb_passive("medicine", HERB_RATIO_DC)
    $ brew_hints = herb_passive("medicine", HERB_FIRE_DC)
label herb_brew_shelf:
    call screen herb_shelf
    # 配比默认把手上拿的全用上, 玩家再往下减
    $ brew_plan = {h: n for h, n in brew_hand.items() if n > 0}
    call screen herb_ratio(brew_remember)
    if _return == "shelf":
        jump herb_brew_shelf
    call screen herb_fire(brew_hints)
    return
