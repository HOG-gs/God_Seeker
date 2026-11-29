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

# ---------- 配药的接口：药架卡片和锅的界面作者自己写（作者已定，2026-11-25） ----------
# 作者写的界面放在 label herb_brew 里：取药 → 配比 → 火候。界面走完以后, 把锅里放了什么填进下面两个字典,
# 一起尝（herb_taste）就照这两个字典判定。草药 id 用下面这些（蜂蜜也算一样）：
#   licorice 甘草/甜棍子  sage 鼠尾草/耗子耳朵  honey 蜂蜜  thyme 百里香  mint 薄荷  chamomile 洋甘菊
#   valerian 缬草/臭根    wormwood 苦艾  comfrey 紫草  belladonna 颠茄  foxglove 毛地黄
# 别的草放进去不影响结果（规格：多放了无害的药照样成）。
# 界面里的被动检定用 herb_passive("nature", dc) / herb_passive("medicine", 12)：《草药通识》在背包里会 +1（systems/checks.rpy）。
# 不过书是收尾时才给的, 第一次配茶时还没有。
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
        for bad in ("foxglove", "belladonna", "comfrey", "wormwood"):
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
        "屋里热烘烘的。灶上那口黑锅还在咕嘟咕嘟地冒泡。"
        jump herb_menu

    $ visited.add("herb.seen")
    "林子边上一间矮屋，屋檐底下挂满了一串一串晒干的草。烟囱在冒烟。"
    "小时候你常被她叫来打下手：搬柴、看火、把晒好的草一捊一捊扎起来。扎错了她也不骂，只拿草根敲你的脑门。你吃村里的百家饭长大，生病了却都是她守着。"
    if passive_check("perception", HERB_SMELL_DC):
        $ visited.add("herb.smell")
        "还没到门口就闻见了：一股熬草根的苦味，底下压着一股烂海草味。"
        # 荆棘堡地窖里翻过民兵的箱子, 闻过那罐药膏
        if "keep.cellar.box" in visited:
            "跟地窖里那罐药膏一个味儿。"
    nvl clear
    "你敲了敲门。“等一下等一下，正在忙！”屋里一阵叮叮当当，门才开了一条缝。"
    # 作者的句子
    "“哦，是小伊斯平，你回来了。”"
    "她把门拉开，从头到脚打量了你一遍：“长高了。快进来，外头风大。”"
    "屋里热烘烘的。灶上一口黑锅咕嘟咕嘟地冒泡，一整面墙都是药架，满满当当的罐子。桌上摊着一本翻烂了的书。"
    # 接贝克林出场那句“在婆婆的炼药锅里撒尿”
    "灶上还是那口黑锅。小时候你和贝克林往里头撒过一泡尿，这事到今天也没人说破。"

# ---------- 寒暄（循环选项） ----------
label herb_menu:
    menu:
        "你要做什么？"

        "“您身子骨还好吗？”" if "herb.chat.health" not in visited:
            $ visited.add("herb.chat.health")
            "“好着呢。就是眼睛不如从前，挑草得凑到窗边。”她挥挥手，“问我干什么，你自己瘦成这样。”"
            jump herb_chatted

        "“又在熬接骨草膏？”" if "herb.chat.brew" not in visited and "herb.smell" in visited:
            $ visited.add("herb.chat.brew")
            jump herb_brew_talk

        "“又在熬什么？”" if "herb.chat.brew" not in visited and "herb.smell" not in visited:
            $ visited.add("herb.chat.brew")
            jump herb_brew_talk

        "“屋里好像跟以前一个样。”" if "herb.chat.room" not in visited:
            $ visited.add("herb.chat.room")
            "药架还是那面墙，罐子比以前多了几只。最高一层那几只罐子，口上还绑着红绳。"
            "“那层你小时候踩着凳子去够，被我拿擀面杖撵出了门。还记得？”"
            "“记得。红绳的不许碰。”“不许乱碰。”她纠正你，“那些也能救命，就是多一点就要命。”"
            jump herb_chatted

        # 问完就接交代
        "“今晚节庆您去吗？”" if "herb.chat.fest" not in visited:
            $ visited.add("herb.chat.fest")
            "“去，哪年没去。我就坐最后头。”"
            jump herb_task

label herb_brew_talk:
    "“给民兵熬的。那帮小子，练一回伤一回，一罐用不到月底。”"
    "“这回多放了把泡泡草，敷着不疼。就是味儿冲。”"

# 聊满两个话头, 她反过来问你一次
label herb_chatted:
    $ herb_topics += 1
    if herb_topics >= 2 and "herb.askedback" not in visited:
        $ visited.add("herb.askedback")
        "“这几年在外头，吃得饱吗？”你把跟大婶说的又说了一遍。"
        if origin == "pilgrim":
            "“朝圣的路上病的人多。你没少帮着熬药吧？”“熬过几回。”“没白教你。”"
        elif origin == "scribe":
            "“抄书？抄的什么书？有没有讲草药的？”“有一本，画得还没您桌上那本好。”她笑了。"
        elif origin == "wilds":
            "“山里的草，跟咱们这儿的一样不一样？”“长得差不多，就是没人教我哪个能吃。”“那你还能活着回来。”"
        elif origin == "street":
            "“卖唱的？那嗓子可得好好养着。”"
    jump herb_menu

# ---------- 交代：自己配润喉茶 ----------
label herb_task:
    $ visited.add("herb.task")
    # 从交代到收尾是连着的, 锁住地图（收尾时解开）
    $ map_locked = True
    "“对了，听说今晚是你唱？”她看了一眼锅，“嗓子得润润。我这儿走不开，你自己配一副润喉茶。你学过的。”"
    "她从围裙兜里摸出一张油乎乎的单子，塞给你。"
    $ gain_item("herb_note")
    "“架子上的随你拿。认不得的，桌上有书。”"
    "{size=-6}{color=#9a8f7e}（单子收进了随身物品，随时可以拿出来看。）{/color}{/size}"

label herb_task_brew:
    $ map_locked = True
    $ brew_pot = {}
    $ brew_stage = {}
    $ brew_hand = {}
    nvl clear
    # 药架卡片和锅：作者写的 label herb_brew。还没写的时候先走下面的测试替身
    # call expression：按名字调用, 这个 label 还不存在时 lint 也不报错
    call expression ("herb_brew" if renpy.has_label("herb_brew") else "herb_brew_stub")
    # 手上没用完的放回药架（规格：火候结束后全部失去）
    $ brew_hand = {}
    "你把剩下的放了回去。"

# ---------- 一起尝 ----------
label herb_taste:
    nvl clear
    "她也盛了一小碗，吹了吹，抿了一口。"
    $ tea_bad, tea_notes = tea_judge()

    if tea_bad is None:
        $ visited.add("tea.ok")
        if not tea_notes:
            "“嗯。”又抿一口，“没白教你。”"
        # 做成了, 只换来一句点评（可能不止一处）
        if "lic_sweet" in tea_notes:
            "“甜了点，不碍事。”"
        if "lic_late" in tea_notes:
            "“淡了。甜棍子得早下锅。”"
        if "sage_boiled" in tea_notes:
            "“香味跑了。耗子耳朵不能滚着煮。”"
        # 【Claude 补的, 第二十三节没有, 要你定】忘了放蜜算不算做成
        if "no_honey" in tea_notes:
            "“蜜呢？没蜜就是一碗苦汤。……凑合能喝。”"
        if "honey_hot" in tea_notes:
            "“蜜下早了，劲儿没了。”"
        if "thyme" in tea_notes:
            "“哟，还换了个方子？”"
        if "mint" in tea_notes:
            "喝下去嗓子里凉飕飕的。"
        if "chamomile" in tea_notes:
            "有点苹果味，喝完你打了个哈欠。"
        if "valerian" in tea_notes:
            $ visited.add("tea.valerian")
            "一股臭袜子味。她皱起眉头：“你放了臭根？今晚可别唱着唱着睡着了。”"
        $ tea_n = tea_portions()
        $ gain_item("throat_tea", tea_n)
        $ tea_jars = ["一只", "两只", "三只", "四只"][tea_n - 1]
        "你把茶分装进了[tea_jars]小罐子。"
    else:
        $ visited.add("tea.fail")
        if tea_bad == "lic_low":
            "喝下去，嗓子反倒更干了。“耗子耳朵放多了。”"
        elif tea_bad == "lic_high":
            "甜得齁嗓子，你咂了半天。"
        elif tea_bad == "wormwood":
            "苦得两个人一起吐了出来。"
        elif tea_bad == "comfrey":
            "她把碗一放：“这是外敷的，喝了伤肝！”"
        elif tea_bad == "belladonna":
            $ visited.add("tea.belladonna")
            "喝一口，嘴里就发干。她一把夺过碗，扳着你的脸看你的眼睛：“甜樱桃！你放了甜樱桃！”"
        elif tea_bad == "foxglove":
            $ visited.add("tea.foxglove")
            "苦。她刚沾了沾嘴唇，脸色就变了，抠着你的嘴让你吐出来。"
        else:
            # 主料没放（规格：一锅没什么用的汤）。【Claude 补的, 待润色】
            "一锅草汤，什么味儿都有，就是没有润喉茶的味儿。"
        "“算了算了。”她把锅端到一边，“我之后给你做一份，晚上给你送过去。”"

# ---------- 收尾（不论成败） ----------
    nvl clear
    "她从抽屉里翻出两张旧纸，张张都是她那手歪字：一张是润喉茶，一张是接骨草膏。“收着。在外头磕了碰了，自己熬。”"
    $ gain_item("herb_recipes")
    "她又把桌上那本书合上，塞进你怀里：“这个也拿去。我早背熟了。”"
    $ gain_item("herb_book")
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

# ---------- 测试替身：作者写好 herb_brew 以后整段删掉 ----------
label herb_brew_stub:
    menu:
        "（测试用：药架和锅还没写，直接选一种结果）"

        "照方子做（甘草 2、鼠尾草 1、蜂蜜，时机都对）":
            $ brew_pot = {"licorice": 2, "sage": 1, "honey": 1}
            $ brew_stage = {"licorice": 1, "sage": 6, "honey": 7}
        "甘草 5 份，鼠尾草跟着煮滚了":
            $ brew_pot = {"licorice": 5, "sage": 1, "honey": 1}
            $ brew_stage = {"licorice": 1, "sage": 3, "honey": 7}
        "多放了百里香和缬草":
            $ brew_pot = {"licorice": 2, "sage": 1, "honey": 1, "thyme": 1, "valerian": 1}
            $ brew_stage = {"licorice": 1, "sage": 6, "honey": 7, "thyme": 6, "valerian": 6}
        "甘草只放 1 份":
            $ brew_pot = {"licorice": 1, "sage": 1, "honey": 1}
            $ brew_stage = {"licorice": 1, "sage": 6, "honey": 7}
        "放了颠茄":
            $ brew_pot = {"licorice": 2, "sage": 1, "honey": 1, "belladonna": 1}
            $ brew_stage = {"licorice": 1, "sage": 6, "honey": 7, "belladonna": 6}
        "放了毛地黄":
            $ brew_pot = {"licorice": 2, "foxglove": 1, "honey": 1}
            $ brew_stage = {"licorice": 1, "foxglove": 6, "honey": 7}
    return
