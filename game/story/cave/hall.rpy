# 外厅：先行者死在这里；残骨一开始只是入口左侧的一小堆骨头。
# 地图节点：cave_hall，入口 label：hall_enter，中枢：hall_menu。设计见外厅草稿（Claude Docs）。
# 通向：洞穴通道、坍塌通道（窄口, collapse.rpy）、封印门（往前走, seal.rpy）。
# 写的 visited 标记：hall.seen，hall.bones.sensed / looked / arcana_tried / smashed，hall.clue.<线索>
#   （黑暗里还有 <标记>.dark_tried / touch_tried / touched, 见 hall_look），
#   hall.prayer.perception_tried / investigation_tried，hall.pack.searched，hall.dagger.taken，hall.deduced
# 读写的变量：bones_state、bones_first、torch_lit、hp
# 给出的线索：prayer_second、pilgrim_notes、hall_deduction、skeleton
# 给出的道具：bandage、dagger、bone_key（打碎残骨，或劝回去之后砸碎骨堆）
# 骨堆触发冲突的三种方式：上去翻翻（残骨先手）、凑近仔细看看（察觉成功时你先动一回合）、
#   冲上去砸碎骨堆（残骨残血登场）。残骨醒着进来时一进门就开打。

# 推理线索：看过的记成 visited 里的 "hall.clue.<名字>"，看过 3 条出现推理入口
define HALL_CLUES = ["ring", "posture", "head", "hands", "dagger", "torch", "footprints", "drag", "blood", "gap", "pile"]

# 推理问卷的复述：题目 id -> {答案 id: 一句话}。按故事顺序拼：在做什么 → 想去哪 → 被什么追上 → 怎么死的。
# 每句都写成能单独成立的完整句子，答案自由组合时才接得上。键必须和问卷里存的 id 一模一样。
# “说不准”（unsure）不在表里：复述时那一段直接省掉。
define HALL_RECAP_ORDER = ["doing", "where", "chaser", "how"]
# 正确答案：四题全对才算推理成功（选“说不准”不算对）
define HALL_TRUTH = {"doing": "run", "where": "gap", "chaser": "bones", "how": "head"}
define HALL_RECAP = {
    "doing": {
        "run": "他在骨堆边上受了惊，扔下火把就跑。",
        "explore": "他举着火把，慢慢往窄口那边探路。",
        "search": "他蹲在地上翻找着什么。",
    },
    "where": {
        "gap": "他想逃进那道碎石窄口。",
        "back": "他想沿着通道逃回洞外。",
    },
    "chaser": {
        "bones": "是那堆骨头追上了他。",
        "bats": "是一群蝙蝠追上了他。",
        "creature": "是某个藏在暗处的东西追上了他。",
    },
    "how": {
        "head": "那一下正打在他的后脑上。",
        "fall": "他摔了一跤，撞到了头。",
        "fight": "他和那东西缠斗了一阵，最后力竭倒下。",
    },
}

init python:
    def hall_clue_count():
        return sum(1 for c in HALL_CLUES if "hall.clue." + c in visited)

    # 黑暗里“看清”一个东西的选项标签（hall_look 配套）：
    #   有光、或者已经看清 / 摸清了：不显示检定；黑暗里试过一次没看清：显示“看不清”；没试过：显示检定和成功率
    def look_tag(skill, key):
        if torch_lit or key in visited:
            return ""
        if key + ".dark_tried" in visited:
            return "{color=#8a7a7a}[看不清]{/color}"
        return check_tag(skill, 8)


label hall_enter:
    # 从封印门那边下来的人已经走过前面那条通路, “往前走”直接用第二种说法
    if last_node == "cave_seal":
        $ visited.add("hall.forward.visited")

    # 残骨已经醒了（惊动过蝙蝠）：没有菜单, 一进门就开打。在通道里摔过或潜行失败时它先手
    if bones_state == "awake":
        # 被封印门那边的动静吵醒的（撬门、从里面拉铁闩）：你从深处回来, 它已经站起来了
        if "hall.bones.seal_woken" in visited:
            "你一走进外厅，就发现地上的骨头立刻复生了。紫黑色的烟雾裹着它，它疯狂地朝你扑了过来！"
        else:
            "你冲进外厅时，入口左侧传来了响动。是骨堆，一股紫黑色的烟雾包裹了骨堆，接着动了起来，晃晃悠悠地拼成了人形。"
        call hall_fight(enemy_first=bones_first)
        jump hall_after_battle

    if "hall.seen" not in visited:
        $ visited.add("hall.seen")
        # 第一眼看见尸体：音乐停下, 读完这一段再换成不安的曲子（推理完才回到洞穴曲, 见 area_music）
        $ music_hush()
        # 从封印门那边下来（走小门进的神殿, 还没来过外厅）：方向反过来
        if last_node == "cave_seal":
            "通路在这里豁然开阔。你的火光甚至够不到穹顶，只照出脚下一圈平整的石板。左手边的石壁上有一道窄口，被碎石堵了大半。窄口前趴着一个人，一动不动，其周围是还未干透的鲜血。正前方是一条往下的通道，通道口右侧的墙根下，散着一小堆骨头。"
        else:
            "通道在这里豁然开阔。你的火光甚至够不到穹顶，只照出脚下一圈平整的石板。在你的右手边的石壁上有一道窄口，被碎石堵了大半。窄口前趴着一个人，一动不动，其周围是还未干透的鲜血。入口左侧的墙根下，散着一小堆骨头。正前方，一条通路没入了黑暗。"
        # ⑥ 第一眼（作者已定）
        if from_village() and "fest.met_stranger" in visited:
            "他披着一件灰色的旅行斗篷，下摆溅满了泥点。"
        $ music_resume()

    # 被动察觉：每次进来都判定, 直到察觉到为止。成败都显示（作者 2026-11-28）；没过只在第一次显示, 之后进来暗中再判定, 不再提示
    # 有火把时一定察觉（作者 2026-11-28：这是外厅的关键提示, 不靠运气）；黑暗里才掷暗骰（d20 + 察觉对 10, 劣势）
    if bones_state == "dormant" and "hall.bones.sensed" not in visited:
        $ bones_ok = torch_lit or passive_check("perception", 10)
        $ ptag = passive_tag("perception", bones_ok)
        if bones_ok:
            $ visited.add("hall.bones.sensed")
            "[ptag]有那么一瞬间，你觉得那堆骨头动了动。"
        elif "hall.bones.missed" not in visited:
            $ visited.add("hall.bones.missed")
            "[ptag]"

label hall_menu:
    # 每回到外厅菜单都对一下 BGM（同一首在放就不动）：读档、Shift+R 重载时人已经站在外厅里,
    # 不经过 enter_location, 曲子不会自己换
    $ area_music("cave_hall")
    # 剧情阶段：封印门开了以后, 深处有风吹出来, 外厅不再是死寂的
    if story_stage >= STAGE_SEAL_OPEN:
        if torch_lit:
            $ hall_title = "一股冷风从封印门那边吹过来。"
        else:
            $ hall_title = "黑暗里，一股冷风从封印门那边吹过来。"
    elif torch_lit:
        $ hall_title = "外厅里安静得只听得见火把的哔剥声。"
    else:
        $ hall_title = "外厅里安静得只听得见你自己的呼吸。"
    $ hub_bones = hub_text("hall.bones")
    $ hub_body = hub_text("hall.body")
    $ hub_around = hub_text("hall.around")
    $ hub_wall = hub_text("hall.wall")
    $ hub_gap = hub_text("hall.gap")
    $ hub_forward = hub_text("hall.forward")

    menu:
        "[hall_title]"

        "[hub_bones]" if bones_state in ("dormant", "pacified"):
            jump hall_bones

        "[hub_body]":
            jump hall_body

        "[hub_around]":
            jump hall_around

        # 两种读法都试过、还没读出来时就不再出现
        "[hub_wall]" if not has_clue("prayer_second") and not ("hall.prayer.perception_tried" in visited and "hall.prayer.investigation_tried" in visited):
            jump hall_prayer

        # 四处看看时看过“那道窄口”才出现；挤进去是坍塌通道（collapse.rpy）
        "[hub_gap]" if "hall.clue.gap" in visited:
            $ enter_location("cave_collapse")
            jump collapse_enter

        # 往里走到通路尽头才看到封印门, 地图上的封印门也是这时才出现（seal.rpy）
        "[hub_forward]":
            $ visited.add("hall.forward.visited")
            $ enter_location("cave_seal")
            jump seal_enter

        "我想我知道这里发生了什么" if hall_clue_count() >= 3 and "hall.deduced" not in visited:
            jump hall_deduce

        # 不用地图的人也能回去
        "往回走，回到洞穴通道":
            $ enter_location("cave_path")
            jump path_enter


# ---------- 骨堆 ----------

label hall_bones:
    $ visited.add("hall.bones.visited")
    if bones_state == "pacified":
        jump hall_bones_pacified
    if "hall.deduced.bones" in visited:
        "你在骨堆几步外停下。"
        "如果真是骨头动的手，那我得小心点了，应该不会正好让我撞见这种事情罢……"
    else:
        "你在骨堆几步外停下。{nw}"

label hall_bones_menu:
    $ tag_arcana = check_tag("arcana", 12)
    $ tag_perception = check_tag("perception", 12)

    menu:
        "远远看一眼":
            if "hall.bones.looked" in visited:
                "那圈摩擦痕还在原地。"
            else:
                $ visited.add("hall.bones.looked")
                $ visited.add("hall.clue.ring")
                "一小堆惨白的骨头，叠得乱七八糟。可它周围的地上有一圈新鲜的带着土灰的摩擦痕。"
            jump hall_bones_menu

        # 只能试一次；灵感重掷就是第二次机会
        "感受一下这里的空气 [tag_arcana]" if "hall.bones.arcana_tried" not in visited:
            $ visited.add("hall.bones.arcana_tried")
            call do_check("arcana", 12, partial=False)
            if _return["result"] == "success":
                "你说不上哪里不对。但有一种寒意，正在从那片骨堆，一点，一点，渗过来。"
            else:
                "你闭上眼睛感受了半天，只感受到了自己的心跳。"
                "别闭眼了伊斯平，不知道的还以为你死了。"
            jump hall_bones_menu

        # 以下三种都会唤醒残骨
        "上去翻翻":
            "你伸手去拨最上面那截骨头，一股紫黑色的烟雾突然从地下和墙壁涌出，它动了起来。"
            "动动你的脑子，伊斯平！"
            $ bones_state = "awake"
            call hall_fight(enemy_first=True)
            jump hall_after_battle

        "凑近仔细看看 [tag_perception]":
            call do_check("perception", 12, partial=False)
            $ hall_noticed = _return["result"] == "success"
            if hall_noticed:
                "骨头的缝隙里渗出一丝黑雾。好消息是，你提前察觉到了，干脆利落地抽身跳开。"
            else:
                "你凑得太近了。伴随着雾气，骨头哗啦一声拼成人形，你踉跄着退开。"
            "做好准备，伊斯平！"
            $ bones_state = "awake"
            call hall_fight(free_round=hall_noticed)
            jump hall_after_battle

        # 弱点：先下手为强, 残骨以残血登场（4 点, 骨架松动）
        "冲上去砸碎骨堆":
            "你抡起盾牌，朝骨堆狠狠砸了下去。骨头四散飞开。接着，一股紫黑色的雾气涌起，骨头重新拼接成了人形，但是却晃晃悠悠的。"
            "占据上风，伊斯平！"
            "它歪歪斜斜地站着，看起来随时会散架。"
            $ bones_state = "awake"
            call hall_fight(start_hp=4)
            jump hall_after_battle

        "先不看了":
            jump hall_menu

# 用祷文劝回去之后：它跪着, 再也不会醒。可以砸碎, 什么也不发生
label hall_bones_pacified:
    menu:
        "骨堆静静地跪在那里，它再也不会动了。"

        "砸碎骨堆" if "hall.bones.smashed" not in visited:
            $ visited.add("hall.bones.smashed")
            "你把骨堆砸得粉碎。"
            # 劝回去之后再砸碎, 也能拿到钥匙（打碎它的那条路在 hall_after_battle）
            "碎骨里露出一把钥匙。"
            $ gain_item("bone_key")
            jump hall_menu

        "先不看了":
            jump hall_menu

# 战斗之后：赢了打碎（掉出钥匙），劝回去就跪着。输了在 hall_fight 里重打
label hall_after_battle:
    if _return == "win":
        $ bones_state = "destroyed"
        "今天真是活久见了，就连骨头都能站起来打人，我真得记下来。"
        $ gain_clue("skeleton")
        "散落的碎骨里，有什么东西闪了一下。是一把钥匙。"
        $ gain_item("bone_key")
    elif _return == "pacified":
        $ bones_state = "pacified"
    elif _return == "flee":
        "呼，几十年后，未来的伊斯平会感谢我的。"
        # 从哪边进来就往哪边逃：从封印门那边下来的, 逃回封印门
        if last_node == "cave_seal":
            $ enter_location("cave_seal")
            jump seal_menu
        $ enter_location("cave_path")
        jump path_enter

    # 一进门就开打的话, 初见描写被跳过了, 打完再补上。骨头已经打碎或跪回去了, 这里不再提
    if "hall.seen" not in visited:
        $ visited.add("hall.seen")
        # 和第一次进门一样：看清尸体时停下, 读完换成不安的曲子
        $ music_hush()
        if last_node == "cave_seal":
            "你这才看清外厅的样子。火光够不到穹顶，只照出脚下一圈平整的石板。左手边的石壁上有一道窄口，被碎石堵了大半。窄口前趴着一个人，一动不动，其周围是还未干透的鲜血。正前方是一条往下的通道。"
        else:
            "你这才看清外厅的样子。火光够不到穹顶，只照出脚下一圈平整的石板。右手边的石壁上有一道窄口，被碎石堵了大半。窄口前趴着一个人，一动不动，其周围是还未干透的鲜血。正前方，一条通路没入了黑暗。"
        $ music_resume()
    jump hall_menu

# 和残骨打一场。开打前自动存档一次；输了就游戏结束, 玩家读档（读最近的自动档就回到开打前）。
# 参数和 battle 一样；返回 "win"、"pacified" 或 "flee"（逃跑直接回外厅处理）
label hall_fight(enemy_first=False, free_round=False, start_hp=None):
    $ renpy.force_autosave(block=True)
    $ play_music(MUSIC_BATTLE, fade=0.5)
    call battle("tainted_bones", enemy_first=enemy_first, free_round=free_round, start_hp=start_hp)
    if _return == "lose":
        jump game_over
    # 打完（或逃走）回到洞穴的 BGM
    $ area_music(current_node)
    return _return


# ---------- 推理线索 ----------
# 黑暗里看东西（作者定, 2026-11-20：条件变了才能再试）。外厅、侧殿残页、墓室墓志共用。
#   有火把：直接看到, 不用检定。
#   黑暗里每一项只试一次（DC 8, 用眼睛的技能会劣势）。没看清就记下 <key>.dark_tried, 选项标签变成“看不清”,
#     再点也不掷骰, 只提醒要有光；点亮火把以后自动看到。
#   看清了（<key> 已在 visited）：再点直接重复描写, 不再掷。
#   兜底：touch=True 的东西用手摸得出来。黑暗里没看清以后再点, 可以“伸手摸摸看”：调查 DC 10, 不靠眼睛所以不劣势,
#     也只能摸一次。摸清了记 <key> 和 <key>.touched。保证没有光也凑得够推理要的线索, 不会卡死。
# 返回："sight" 看清了（或有光）, "touch" 摸清了（还在黑暗里）, False 没弄清。
# key 就是看清以后记进 visited 的那个标记（hall.clue.head 这种）, 选项里成功时自己 visited.add(key)。
# adv：摸索时有优势（游历选了抄书的人摸刻字, 见 tomb_epitaph）
# 用法：call hall_look("investigation", "hall.clue.head", touch=True)
define TOUCH_DC = 10

label hall_look(skill, key, touch=False, adv=False):
    if torch_lit:
        # 有光了：之前是摸出来的, 现在算看过了
        $ visited.discard(key + ".touched")
        return "sight"
    if key + ".touched" in visited:
        return "touch"
    if key in visited:
        return "sight"
    # 黑暗里第一次：试一次
    if key + ".dark_tried" not in visited:
        $ visited.add(key + ".dark_tried")
        call do_check(skill, 8, can_reroll=False, partial=False)
        if _return["result"] == "success":
            return "sight"
        "太暗了，可恶，根本看不清。"
        return False
    # 试过了：能摸的给一次摸索
    if touch and key + ".touch_tried" not in visited:
        $ tag_touch = check_tag("investigation", TOUCH_DC, sight=False)
        menu:
            "太暗了，眼睛是指望不上了。"

            "伸手摸摸看 [tag_touch]":
                $ visited.add(key + ".touch_tried")
                $ touch_roll = roll_check("investigation", TOUCH_DC, adv=adv)
                if touch_roll["result"] == "cost":
                    $ touch_roll["result"] = "fail"
                call check_result("investigation", touch_roll)
                if touch_roll["result"] == "success":
                    $ visited.add(key + ".touched")
                    return "touch"
                # 作者已润色 2026-11-21
                "摸来摸去，还是分辨不出什么。"
                return False

            "算了":
                return False
    # 作者已润色 2026-11-21
    "太暗了，看不清。得有光才行。"
    return False

label hall_body:
    $ visited.add("hall.body.visited")
    if "hall.body.seen" in visited:
        # ---- 改稿（32），旧稿注释在下面 ----
        # [改稿前] "他还是那样趴着，头朝地，手伸向窄口。"
        # [改稿前] "死不瞑目啊……"
        if from_village() and "fest.met_stranger" in visited:
            "昨晚他拿这只手把挂袋里的纸角塞了回去，还冲你笑了一下。现在，五根手指摊在石板上。你在他旁边蹲下来。"
        else:
            "他还趴在那里。那只手伸向碎石间的窄口，指尖离石头只差一点。"
    else:
        $ visited.add("hall.body.seen")
        # ⑥ 走近以后认出他（作者已定）
        if from_village() and "fest.met_stranger" in visited:
            "你在他身边蹲下。"
            "你认出他了。腰间那把带鞘的匕首，挂袋里露出来的纸角，就是昨晚他往里塞的那几张。昨晚他还在跟你对歌词，还夸你唱得好。"
            "“……同路人。”你不知道自己为什么会想起这个词。{nw}"
        else:
            "你在他身边蹲下。{nw}"

label hall_body_menu:
    $ tag_posture = look_tag("investigation", "hall.clue.posture")
    $ tag_head = look_tag("investigation", "hall.clue.head")
    $ tag_hands = look_tag("investigation", "hall.clue.hands")
    $ tag_dagger = look_tag("investigation", "hall.clue.dagger")
    $ tag_pack = look_tag("investigation", "hall.pack.searched")

    menu:
        # 姿势只能看, 摸不出整个人朝哪边
        "看看他的姿势 [tag_posture]":
            call hall_look("investigation", "hall.clue.posture")
            if _return:
                $ visited.add("hall.clue.posture")
                "他脸朝下扑在地上，双臂往前伸，头朝着那道碎石窄口。"
            jump hall_body_menu

        "看看他的后脑 [tag_head]":
            call hall_look("investigation", "hall.clue.head", touch=True)
            if _return == "touch":
                $ visited.add("hall.clue.head")
                # 作者已润色 2026-11-21
                "你摸到他的后脑，那里软塌塌地陷下去一块。顺着肩背摸下去，别处都是完好的。"
            elif _return:
                $ visited.add("hall.clue.head")
                "后脑勺塌下去一块，身上别处没有伤。"
            jump hall_body_menu

        "看看他的手 [tag_hands]":
            call hall_look("investigation", "hall.clue.hands", touch=True)
            if _return == "touch":
                $ visited.add("hall.clue.hands")
                # 作者已润色 2026-11-21
                "你握住他的手。掌心光溜溜的。"
            elif _return:
                $ visited.add("hall.clue.hands")
                "手掌干干净净，连擦伤都没有。"
            jump hall_body_menu

        "腰间的匕首 [tag_dagger]":
            call hall_look("investigation", "hall.clue.dagger", touch=True)
            if _return == "touch":
                $ visited.add("hall.clue.dagger")
                # 作者已润色 2026-11-21
                "你摸到他腰间的皮鞘，匕首还好好地插在里面。"
            elif _return:
                $ visited.add("hall.clue.dagger")
                "腰间的匕首还插在鞘里。"
            jump hall_body_menu

        "拿走匕首" if "hall.clue.dagger" in visited and "hall.dagger.taken" not in visited:
            $ visited.add("hall.dagger.taken")
            "你把匕首连鞘解了下来。"
            $ gain_item("dagger")
            jump hall_body_menu

        # 挂袋：纸上的字要用眼睛读, 不给摸索
        "翻他的挂袋 [tag_pack]" if "hall.pack.searched" not in visited:
            call hall_look("investigation", "hall.pack.searched")
            if _return:
                $ visited.add("hall.pack.searched")
                "挂袋里有一卷绷带，还有几张被血浸透了一角的纸。"
                $ gain_item("bandage")
                "……驭光者之殿，第一处……石上的字，抄下了……"
                "……殿里的文字与传说，都要收齐。（后面被血洇开了）"
                "……下一处：英雄遗产……向北……（字迹模糊）"
                if "mouth.pack.rubbing_seen" in visited:
                    "和包裹里那张拓纸是同一个人的笔迹。他似乎是在收集什么，而且旅途尚未结束的样子……"
                else:
                    "他似乎是在收集什么，而且旅途尚未结束的样子……"
                "是时候开动脑筋了，伊斯平。"
                $ gain_clue("pilgrim_notes")
                "如果我是他，那我肯定先去收集英雄遗产了。嘿嘿嘿。"
            jump hall_body_menu

        "先不看了":
            jump hall_menu


label hall_around:
    $ visited.add("hall.around.visited")
    "你环顾四周。{nw}"

label hall_around_menu:
    $ tag_torch = look_tag("perception", "hall.clue.torch")
    $ tag_footprints = look_tag("perception", "hall.clue.footprints")
    $ tag_drag = look_tag("perception", "hall.clue.drag")
    $ tag_blood = look_tag("perception", "hall.clue.blood")
    $ tag_gap = look_tag("perception", "hall.clue.gap")
    $ tag_pile = look_tag("perception", "hall.clue.pile")

    menu:
        # 脚印、拖痕、血迹、火把只能用眼睛看；窄口和骨堆摸得到
        "掉落的火把 [tag_torch]":
            call hall_look("perception", "hall.clue.torch")
            if _return:
                $ visited.add("hall.clue.torch")
                "骨堆边上滚着一截烧完的火把。"
            jump hall_around_menu

        "地上的脚印 [tag_footprints]":
            call hall_look("perception", "hall.clue.footprints")
            if _return:
                $ visited.add("hall.clue.footprints")
                "一串脚印从骨堆往窄口去，步子很大，但是脚印的后端很浅。"
            jump hall_around_menu

        "拖曳的痕迹 [tag_drag]":
            call hall_look("perception", "hall.clue.drag")
            if _return:
                $ visited.add("hall.clue.drag")
                "另有一道杂乱拖曳摩擦的痕迹，从骨堆延伸到尸体边，来回的痕迹混在一起。"
            jump hall_around_menu

        "血迹 [tag_blood]":
            call hall_look("perception", "hall.clue.blood")
            if _return:
                $ visited.add("hall.clue.blood")
                "血只在他头边一片，并没有蔓延到其他地方。"
            jump hall_around_menu

        "那道窄口 [tag_gap]":
            call hall_look("perception", "hall.clue.gap", touch=True)
            if _return == "touch":
                $ visited.add("hall.clue.gap")
                # 作者已润色 2026-11-21
                "你伸手往前探，指尖碰到一堆乱石。石头中间留着一道缝，窄得只能侧身挤过去。"
            elif _return:
                $ visited.add("hall.clue.gap")
                "碎石将路堵住了大半，只剩一道侧身才挤得进的缝。"
            jump hall_around_menu

        "骨堆的位置 [tag_pile]":
            call hall_look("perception", "hall.clue.pile", touch=True)
            if _return == "touch":
                $ visited.add("hall.clue.pile")
                # 作者已润色 2026-11-21
                "你小心地往回摸，膝盖磕到了一堆硬邦邦的东西——是骨头。就堆在通道口边上。"
            elif _return:
                $ visited.add("hall.clue.pile")
                "骨堆正好在通道的入口附近。"
            jump hall_around_menu

        "先不看了":
            jump hall_menu


# ---------- 石壁（第二段祷文）：写法同洞穴口的石壁刻痕, 主菜单单独一类 ----------
# 察觉、调查各试一次, 互不影响；读出来就给 prayer_second, 两个选项都不再出现。

label hall_prayer:
    $ visited.add("hall.wall.visited")
    if "hall.prayer.seen" not in visited:
        $ visited.add("hall.prayer.seen")
        "这面石壁上刻满了划痕。"
        # 在洞穴口看过石壁的话, 伊斯平会认出来
        if "mouth.wall.seen" in visited:
            "这感觉和洞穴口的很像啊，这些人为什么不能刻在一个地方？"
    else:
        "你又看向石壁上的刻痕。{nw}"

# 结果回到这里, 不重复上面的话
label hall_prayer_menu:
    $ tag_perception = check_tag("perception", 12)
    $ tag_investigation = check_tag("investigation", 12)

    menu:
        "察看刻痕有没有规律 [tag_perception]" if "hall.prayer.perception_tried" not in visited:
            $ visited.add("hall.prayer.perception_tried")
            call do_check("perception", 12, partial=False)
            if _return["result"] == "success":
                "火光斜斜扫过石壁，深一些的笔画投下了细细的影子，连成了几行字。"
                "[PRAYER_2]"
                if has_clue("prayer_first"):
                    "接得上洞口那一段。你把它也记下了。"
                else:
                    "你把它记下了。"
                $ gain_clue("prayer_second")
                jump hall_menu
            "刻痕被水汽泡得发胀，你看了半天也没看出头绪。"
            jump hall_prayer_menu

        "试着读出这些字 [tag_investigation]" if "hall.prayer.investigation_tried" not in visited:
            $ visited.add("hall.prayer.investigation_tried")
            call do_check("investigation", 12, partial=True)
            if _return["result"] == "success":
                if has_clue("prayer_first"):
                    "你顺着笔画一个字一个字地拼下去，你意识到这些文字用的是和洞口那面墙一样的古体。"
                    "[PRAYER_2]"
                    "好像接得上洞口那一段。你把它也记下了。"
                else:
                    "你顺着笔画一个字一个字地拼下去，这好像是一段用古体写下的字。"
                    "[PRAYER_2]"
                    "你把它记下了。"
                $ gain_clue("prayer_second")
                jump hall_menu
            elif _return["result"] == "cost":
                "你拼出了几个字，但却连不成句子。"
            else:
                "这些刻痕在你眼里始终只是刻痕罢了。"
            jump hall_prayer_menu

        "不看了":
            jump hall_menu


# ---------- 推理问卷 ----------
# 四道题依次答, 答案存进 hall_answers（id, 不存文字）；任何一题选“再想想”就回外厅菜单, 这次作废。
# 复述按 HALL_RECAP 查表拼句；确认后记下 hall.deduced, 笔记本加一条 hall_deduction。对错暂时没有影响。
label hall_deduce:
    # 每次进来重新答
    $ hall_answers = {}

    # 第一题：死因。答案存 id，不存文字
    menu:
        "他是怎么死的？"

        "摔了一跤，撞到了头。":
            $ hall_answers["how"] = "fall"

        "被什么东西从背后打中了后脑。":
            $ hall_answers["how"] = "head"

        "和什么东西搏斗后力尽死去。":
            $ hall_answers["how"] = "fight"

        "说不准。":
            $ hall_answers["how"] = "unsure"

        "再想想。":
            jump hall_menu

    # 第二题：当时在做什么
    menu:
        "他当时在做什么？"

        "慢慢地往窄口探路。":
            $ hall_answers["doing"] = "explore"

        "蹲在那里翻找什么。":
            $ hall_answers["doing"] = "search"

        "拼命逃跑。":
            $ hall_answers["doing"] = "run"

        "说不准。":
            $ hall_answers["doing"] = "unsure"

        "再想想。":
            jump hall_menu

    # 第三题：想逃去哪里
    menu:
        "他想逃去哪里？"

        "回通道，往洞外跑。":
            $ hall_answers["where"] = "back"

        "那道碎石窄口。":
            $ hall_answers["where"] = "gap"

        "说不准。":
            $ hall_answers["where"] = "unsure"

        "再想想。":
            jump hall_menu

    # 第四题：是什么追上了他。残骨还没醒时选骨头, 伊斯平不信；打完残骨再推理就不吐槽
    menu:
        "是什么追上了他？"

        "蝙蝠。":
            $ hall_answers["chaser"] = "bats"

        "另一个生物。":
            $ hall_answers["chaser"] = "creature"

        "那堆骨头。":
            $ hall_answers["chaser"] = "bones"
            if bones_state == "dormant":
                "开玩笑，骨头也能站起来打人了。"

        "说不准。":
            $ hall_answers["chaser"] = "unsure"

        "再想想。":
            jump hall_menu

    # 复述：按故事顺序, 每题去表里查自己那一句, 接成一段
    $ hall_recap = ""
    python:
        for q in HALL_RECAP_ORDER:
            # 选“说不准”的题不说
            if hall_answers[q] != "unsure":
                hall_recap += HALL_RECAP[q][hall_answers[q]]
    # 四题都说不准时什么也拼不出来, 直接问确认
    if hall_recap:
        "[hall_recap]"

    menu:
        "没错，就是这样。":
            $ visited.add("hall.deduced")
            $ gain_clue("hall_deduction")
            # 案子破了：不安的曲子换回洞穴曲
            $ music_resume()
            # 推出是骨头动的手：之后再走近骨堆, 伊斯平会犯嘀咕
            if hall_answers["chaser"] == "bones":
                $ visited.add("hall.deduced.bones")
            # 四题全对：灵感 +1（已满就不加）
            if hall_answers == HALL_TRUTH and inspiration < INSPIRATION_MAX:
                $ inspiration += 1
                $ renpy.notify("灵感 +1")

        "再想想。":
            jump hall_menu

    jump hall_menu
