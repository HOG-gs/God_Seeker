# 第一章 节庆白天（下午）。文案以 Claude Docs「第一章下午：待润色汇总」为准（作者在那里改），骨架在「第一章：节庆白天（骨架）」。
# 流程（作者定的顺序，2026-11-23）：到村口 → 地图第一次出现, 先回家 → 家里听见号子, 地图上出现民兵空地
#       → 点去民兵空地：哈根先发现你, 让你教新兵 → 贝克林出场 → 和新兵切磋（第一场战斗）→ 叙旧 → 哈根托你取锣 → 吊坠被捡走
#       → 下午的地点全画出来, 自由逛 → 回家“等到天黑” → 拿琴 → 贝克林敲门（festival.rpy 的 home_knock）
# 写选项的思路（作者已定，2026-11-23）：伊斯平是刚回来的本地人, 他会好奇什么就问什么；线索在别人回答时顺嘴带出来。
# 这一版写了：吊坠和货郎埃尔多、民兵空地、哈根的屋子、广场、晒网场、码头的钓鱼大赛、大树下的祭坛。
# 骰子、鱼王（钓鱼）、修琴、螃蟹在 sidequests.rpy。
# 台词和旁白除了标“作者已润色”“作者的句子”的, 都是 Claude 写的草稿, 待润色。
#
# 写的 visited 标记：
#   spar.done                        切磋那一串演完了（之后才能等到天黑）
#   spar.won / spar.lost / spar.fled 切磋的结果（夜聊里她会提）
#   spar.pep / spar.pep.good         切磋前给新兵打气 / 打气成了（他不再闭眼乱抡）
#   spar.taunt / spar.taunt.good     切磋前说了垃圾话 / 威吓成了；spar.trick 骗他回头抢先手；spar.refused 不打
#   pendant.lost                     吊坠丢了；pendant.saw 当场看见被小个子捡走；pendant.back 拿回来了
#   pendant.ask.militia / .kids / .auntie / .elders / .sailor / .becklin / .hagen   问过谁
#   pendant.lead_reef                知道他去了礁石那边（只有两条路：钓鱼处看脚印、码头问孩子们；作者 2026-11-23）
#   reef.looked                      在钓鱼处往礁石那边望过（好像有人）；reef.tracks 看过木板上的脚印
#   pendant.halfling                 知道是半身人（心声或者哈根说的；【已知】那条用它）；pendant.halfling.voice 心声说过了
#   pendant.smallguy                 听人说起过那个小个子（问吊坠以外的闲聊里也算：老人们、渔夫们）
#   home.self                        回家看过身上的东西（吊坠第一次交代；丢的时候不再重复那句心声）
#   home.window                      推开过窗户
#   militia.becklin.*                空地上跟贝克林聊过的话头
#   eldo.peeked                      先偷看了他的本子；eldo.story.good 故事讲得好
#   eldo.trade / eldo.fake_name      在他本子上写了名字 / 写的不是“伊斯平”；eldo.fish 分了他一串烤鱼
#   eldo.rule / eldo.scared / eldo.militia    按半身人的规矩讲了来历 / 冲他发火（骂他或者手按剑柄, 他放下吊坠就走）/ 交给民兵
#   eldo.claimed                     礁石上说了吊坠是你的；eldo.dusk 下午没找到, 天黑他自己来广场找你
#   eldo.c.*                         和他聊过的话头；eldo.askedback 他反过来问过你这几年去了哪
#   rumor.dice / .crab / .fishking / .lute     听过的传闻（对应的事件还没写）；fishking.spot.eldo 他说过礁石底下的大影子
#   dock.contest                     第一次到码头钓鱼处, 看到了钓鱼大赛的最后一刻（码头和钓鱼处 2026-11-23 拆成两个地点）
#   hagen.walked                     跟他一起回的家（受托时说好等他 hagen.waitwalk, 或回空地叫他）；hagen.done 取完锣、拿到小圆盾；hagen.seen 第一次进屋的心声
#   hagen.look.*                     屋里看过的东西；hagen.citygate 听过进城走东门（第二章城门的【已知】）
#   hagen.gong                       锣取下来了（晚上敲锣时提一句）；hagen.climb.fail 爬阁楼摔了
#   hagen.coin / hagen.caught / hagen.told_becklin   翻箱子拿了一枚钱 / 被抓 / 他告诉了贝克林（夜聊提）
#   hagen.tip                        切磋输了, 他教你看后腿（野猪战多一次提示, 还没接）
#   netyard.*                        晒网场：greet 打过招呼、mend 补过网、tale 讲过外面的事、fishking 问过鱼王
#   altar.*                          大树下；pray.village / pray.road / pray.becklin 求的是什么
#   day.home / day.dusk              回过家 / 选了等到天黑
#   dock.drift / square.scrap / keep.cellar.planks / keep.beam   木材：码头浮木（求生）、广场边角料、地窖旧箱板、荆棘堡旧梁（运动）；都只一次

# 切磋前的检定难度（候选, 作者 2026-11-23 认可先这样）：垃圾话吓新兵 10；给他打气（说服）10
define SPAR_TAUNT_DC = 10
define SPAR_PEP_DC = 10
# 木材的检定难度（候选, 2026-11-25）：码头挑干透的浮木（求生）、荆棘堡撬旧梁（运动）
define DRIFT_DC = 10
define BEAM_DC = 12
# 你冲新兵喊的那句（夜聊里贝克林会学给你听）
default spar_taunt = ""

# 哈根回家的进度：托你以后, 再走 HAGEN_STEPS 步他就到家了（作者已定做法：timer；步数候选）
define HAGEN_STEPS = 2
default hagen_ready_at = 0
# 埃尔多“拿东西换”时你给他看过几样
# 你写在埃尔多本子上的名字（第二章的回响, 还没接）
default eldo_name = ""
# 和埃尔多聊过几个话头（聊过两个, 他反过来问你一次）
default eldo_topics = 0
# 说吊坠是你的时候用的语气 = 他对你的第一印象（十三, 参考 RD 第一次见面选态度, 作者 2026-11-28）
# "kind" 和气 / "joke" 打趣 / "trade" 交换 / "anxious" 着急 / "angry" 生气（他放下吊坠就走）；None 没在礁石上见到（天黑才见）
# 回响：着急 → 讲来历的表演检定优势；生气 → 同 eldo.scared；打趣、生气 → 第二章再见面那句（还没写）
default eldo_mood = None

init python:
    # 吊坠丢了：从随身物品里拿掉, 魔法触媒那一栏空出来。不弹“失去了”的提示（没察觉到的话, 走到下一个地方才发现）
    def pendant_drop():
        inventory.pop("pendant", None)
        equipped["focus"] = None
        visited.add("pendant.lost")

    def pendant_back():
        gain_item("pendant")
        equipped["focus"] = "pendant"
        visited.add("pendant.back")

    # 吊坠还在外面（丢了、还没拿回来）
    def pendant_missing():
        return "pendant.lost" in visited and "pendant.back" not in visited

    # 在找吊坠：丢了、还没拿回来, 而且已经发现丢了（拿到了线索）
    def pendant_hunt():
        return pendant_missing() and has_clue("lost_pendant")

    # 找吊坠时听说过那个小个子（问哈根认不认得这种人、问水手见没见过, 要先听说过）
    def heard_smallguy():
        return pendant_hunt() and ("pendant.saw" in visited or "pendant.smallguy" in visited)

    # 礁石上那个小个子还能找着聊天：拿回了吊坠, 而且没吓唬他、没把他交给民兵、不是天黑才见到的
    def eldo_friendly():
        return ("pendant.back" in visited and "eldo.claimed" in visited
                and "eldo.scared" not in visited and "eldo.militia" not in visited)

    def hagen_home():
        return "hagen.walked" in visited or village_moves >= hagen_ready_at

    # 别人说起那个小个子：记下“听说过”, 在找吊坠的话往笔记「丢了的吊坠」里追加一条
    def smallguy_note(key):
        visited.add("pendant.smallguy")
        if pendant_hunt():
            add_note("lost_pendant", key)

# ---------- 第一次回家：听见号子, 地图上出现民兵空地 ----------
# home_enter 第一次进家时调用。待润色：
label day_home_first:
    $ visited.add("day.home")
    # 2026-11-24（作者）：伊斯平是回乡, 不是来调查, 地图全开；但有顺序：问大婶问出来的先亮, 放下行囊以后其余的一起亮。
    # 码头钓鱼处还是到了码头才亮；礁石上的埃尔多靠线索找。这两句【待润色】
    # 加上草药小屋（第二十三节, 2026-11-25）
    # “离天黑还早。”删了：离开大树下刚说过（作者 2026-11-28）
    # ---- 改稿（08），旧稿注释在下面 ----
    # [改稿前] "码头、广场、民兵空地、晒网场，林子边婆婆的草药小屋，还有海崖上的荆棘堡……整个下午，够你把村子走上一圈。"
    # ---- 改稿（开场改成自家门口, 作者 2026-11-29：挪到大婶走了以后, home_auntie），旧稿注释在下面 ----
    # [改稿前] "推窗就听见码头那边有人报数。隔了几条街，民兵那头还在喊号子。离点篝火早着呢。"
    # [改稿前] if "auntie.q.hagen" in visited:
        # [改稿前] "领头那一声，还真听得出来是她。"
    # [改稿前] $ revealed.update(["village_fire", "village_militia", "village_hagen", "village_tree", "village_netyard", "village_dock", "village_keep", "village_herb"])
    # [改稿前] "{size=-6}{color=#9a8f7e}（下午可以在村子里随便走走。想等到天黑，就回家在床边坐一会儿。）{/color}{/size}"
    # 2026-11-29：上面这些挪到 home_auntie 的最后（大婶走了以后）
    # 先只走“进村 → 祭坛 → 归家”（作者 2026-11-23）：民兵空地和别的地点暂时不开, 重新排好再接上
    # "窗外远远地传来一阵整齐的吆喝声，是民兵空地那边。"
    # $ revealed.add("village_militia")
    return

# 家里能做的事（festival.rpy 的 home_menu 调用）。待润色：
# 看看身上的东西：第一次打开背包（作者 2026-11-23：吊坠丢之前就让玩家知道它, 把玩家当第一次玩的人）
label home_self:
    $ visited.add("home.self")
    $ bag_unlocked = True
    # 作者润色过（2026-11-28）。吊坠的样子作者留了“这里给一个上面样子的描述”, 先照物品描述补一句, 待润色
    "你解下剑和钱袋，往桌上一放。身上这件皮甲打满了补丁，也该换了。最后是脖子上那枚白金吊坠。你小心地把它从领口拎出来看了一眼：中心空着，外环一圈看不懂的刻痕。{think}小时候那个弹琴的老头走的那天，把它塞进了你手里。这些年走南闯北，你也没舍得把它摘下来，至少危难的时候能卖个好价钱，你是这么想的。{/think}"
    "{size=-6}{color=#9a8f7e}（点状态栏上的“随身物品”，可以随时看看身上带着的东西。）{/color}{/size}"
    return

label home_window:
    $ visited.add("home.window")
    # 海浪第一次响：和推窗同时（作者 2026-12-02）
    $ visited.add("home.waves")
    $ area_music("village_home")
    "窗户“吱呀”一声推开，海风先撞了进来。外面就是海。浪一下一下拍在礁石上，退下去时拖着碎石沙沙响。在外头这两年，你最想的就是这个动静。"
    if "dock.contest" not in visited:
        "码头那边挤满了人，远远听见有人扯着嗓子报数，后排伸长了脖子把数往岸上传。隔了几条街，民兵空地那头也在喊号子，一声压着一声。"
    return

# 窗框（贝克林小时候拿石子砸出来的凹痕）删了：这时候玩家还没见过贝克林（作者 2026-11-23）

# 没当场看见吊坠被捡走：走到下一个地方才发现（作者已定）。下午各个地点一进来先调用它
label day_arrive:
    if "pendant.lost" in visited and not has_clue("lost_pendant"):
        "你顺手往胸口摸了一下。空的。"
        if "home.self" not in visited:
            "衣服底下本该挂着那枚白金吊坠。小时候弹琴的老头走前塞给你的，这些年走南闯北，你一次也没摘过。"
        "你把领口翻开，又把身上几个兜挨个拍了一遍。没有。最后一次摸到它，是在民兵空地。"
        # 热点：回民兵空地问问（2026-12-01）
        $ hot("village_militia")
        $ gain_clue("lost_pendant")
    return

# ---------- 民兵空地：第一次来 ----------
# 贝克林的样子和叙旧（作者已润色）：下午在民兵空地第一次见, 或者下午没去空地、晚上她来敲门时第一次见（festival.rpy 的 home_knock）, 两处共用
label becklin_looks:
    "你走的时候，她还扎着两根乱糟糟的辫子；现在头发剪得短短的，晒得黝黑，眉骨上多了一道浅浅的疤。"
    # 小时候那段 2026-11-29 挪到了大树下的心声（第一次提到她）。这里只说她现在的样子
    "原来是贝克林，你从小玩到大的朋友。你走的那年，她刚进了村里的民兵队。现在腰间挂着短棍，比之前健壮精神了许多，看样子已经是队里的老人了。不过说是民兵，村里其实也没什么好防的，无非是巡夜、帮人修渔网罢。"
    return

# lead：开头接一句说明是谁在说话（作者 2026-11-28：切磋打完要让玩家知道接下来是贝克林在说）
label becklin_catchup(lead=""):
    # ---- 改稿（07），旧稿注释在下面 ----
    # [改稿前] "[lead]“你这几年都死哪儿去了？连封信都没有。”“写了啊，托商队捎的。”“那肯定是商队嫌你字丑，扔海里了。”她上下打量你一眼，“说吧，这回待几天？”“过完节就走，明天下午。”“……就一天？”她翻了个白眼，“行吧，那今晚咱们好好喝一顿。”"
    "[lead]“你这几年都死哪儿去了？连封信都没有。”"
    "“写了啊，托商队捎的。”"
    "贝克林上下打量你一眼。“那肯定是嫌你字丑，扔海里了。说吧，这回待几天？”"
    # ---- 改稿（06 拆行 + 主干：老地方 2026-12-01），旧稿注释在下面 ----
    # [改稿前] "“过完节就走，明天下午。”“……就一天？”她翻了个白眼，“行吧，那今晚咱们好好喝一顿。”"
    "“过完节就走，明天下午。”"
    "“……就一天？”她翻了个白眼，“行吧，那今晚咱们好好喝一顿。老地方。”"
    # 老地方 = 荆棘堡（整改方案 2.2：贝克林把荆棘堡指给你）。下午才点亮；晚上补的叙旧不点。【待润色】
    if "day.dusk" not in visited:
        "{think}荆棘堡。小时候那是你们俩的地盘。{/think}"
        $ hot("village_keep")
    return

label militia_first:
    nvl clear
    "还没转过矮墙，整齐的吆喝先传了出来。“一！二！嘿！”空地上一排人正对着木桩挥棍，喊到“嘿”便齐刷刷落下，木屑跟着震下来一层。"
    "{think}小时候，贝克林老拉着你趴在那堵矮墙外头看。看完就捡两根树枝，躲去礁石后头比画，谁先被戳到肚子谁输。{/think}"
    "队尾有个年轻人总慢半拍，棍子落下去软绵绵的，逗得边上几个人直乐。“慢了！跟上！”领头那人吼了一嗓子。"

    nvl clear
    "“哟——这不是小伊斯平吗？”场边树荫底下，一个拄拐的老头冲你咧开了嘴。"
    "{think}老哈根。早年跑商队押货，后来膝盖中了一箭，就回村带民兵了。你那点三脚猫功夫，全是他一棍子一棍子敲出来的——到现在看见他，屁股还有点发紧。这么多年，他还是爱窝在那棵树底下骂人。{/think}"
    "“回来了也不打声招呼。”他拿拐杖头点了点空地，“怎么着，下场活动活动？让我瞧瞧你在外头这几年荒废没有。”"
    "他顺手朝队尾那个慢半拍的年轻人一指：“正好，那小子交给你。你带他两下，我瞧着。”那年轻人浑身一哆嗦，手里的短棍差点滑脱。"

    "领头的人听见动静回过头，愣了半拍，把短棍往地上一杵。你也跟着愣了一下。"
    call becklin_looks
    "“哈根，你让他教？他那两下子我还不知道？”贝克林嘴上损着，人已经从兵器架上抽了根短棍抛过来，“行吧，我也挺好奇。接住。”"
    "她顺手拍了拍新兵的肩：“别怕，这家伙打人不疼。”你冲新兵笑了笑。新兵的脸更白了。{think}攥棍子的手抖得跟筛糠似的。你头一回站上这块空地时，大概也就这副德性。{/think}"
    "树荫底下的哈根乐了：“打，打！让我好好看看。”"

# ---------- 切磋：第一场战斗（和新兵） ----------
# 五种做法（作者已定，2026-11-23，选项全留）：正面打（四选一心态）/ 打气 / 垃圾话 / 骗他回头 / 不打
label militia_spar:
    $ spar_free = False
    $ spar_mocked = False
    $ spar_first = False
    $ recruit_steady = False
    # 带骰子的选项, 可能是玩家第一次见到：先说一句检定是什么（只说一次）
    call check_hint
    $ tag_pep = check_tag("persuasion", SPAR_PEP_DC)
    $ tag_taunt = check_tag("intimidation", SPAR_TAUNT_DC)
    menu:
        "接过短棍，正面打":
            "你掂了掂短棍，冲他勾了勾手。"
            # 心态四选一（学 RD）：只塑造人物, 不影响数值, 选完就开打
            menu:
                "活动活动手腕。好久没拿过棍子了，手有点生。":
                    pass
                "回想起自己第一次站上这块空地，也是被哈根一棍子敲在屁股上。":
                    pass
                "心里有点发虚。要是输给一个新兵，贝克林能笑你一年。":
                    pass
                "咧嘴一笑。我居然也能教别人打架了。":
                    pass

        # 打气（说服）：成了他不再闭眼乱抡（recruit_steady）；没成棍子掉了, 照样开打
        "先给他打打气 [tag_pep]":
            $ visited.add("spar.pep")
            "“别闭眼。看着我的棍子，别看我的脸。”"
            call do_check("persuasion", SPAR_PEP_DC, can_reroll=False)
            if _return["result"] == "success":
                $ visited.add("spar.pep.good")
                $ recruit_steady = True
                "他咬了咬牙，点点头，手总算稳住了。"
            else:
                "他点头点得太猛，短棍“咣当”一声砸在脚背上。民兵们顿时笑成一片，他手忙脚乱地弯腰去捡。"

        # 垃圾话（作者已定）：玩家自己打字, 打完过一个威吓。对新兵的难度候选 10。
        # 成了他腿软（第一下攻击 -1d4, 同恶毒语调）；没成他被激起来, 先出手
        "先说两句垃圾话 [tag_taunt]":
            $ visited.add("spar.taunt")
            if "hint.typing" not in visited:
                $ visited.add("hint.typing")
                "{size=-6}{color=#9a8f7e}（用键盘打字，写好了点“说”。）{/color}{/size}"
            call screen spell_input("你冲他喊了一句：", ok_text="说")
            $ spar_taunt = normalize(_return) if isinstance(_return, str) else ""
            if spar_taunt:
                # 玩家打的字里可能有 [ 或 {, 要转义（照 inner_q_who）
                $ spar_taunt_safe = spar_taunt.replace("[", "[[").replace("{", "{{")
                "“[spar_taunt_safe]”"
            else:
                "你张了张嘴，一时没想好说什么。"
            call do_check("intimidation", SPAR_TAUNT_DC, can_reroll=False)
            if _return["result"] == "success":
                $ visited.add("spar.taunt.good")
                $ spar_mocked = True
                "他腿一软，往后退了半步。贝克林在旁边“啧”了一声：“欺负新兵，出息。”"
            else:
                $ spar_first = True
                "他脸涨得通红，闷头大叫一声就冲了过来。"

        # 骗他回头：民兵起哄, 突然偷袭, 拿到先手（作者已定留着）。夜聊里贝克林翻旧账
        "冲围观的民兵使个眼色，趁他分神先动手":
            $ visited.add("spar.trick")
            $ spar_free = True
            "你冲围观的民兵挤了挤眼。几个人心领神会，一齐起哄：“小子！后头！”他真扭头去看，你的棍子已经到了眼前。"

        # 不打：贝克林替你教；战斗教学留给母野猪（第一次战斗的提示会自动在野猪战弹）
        "“不打不打，我刚回来，这全身上下还疼得不行。”":
            $ visited.add("spar.refused")
            "你把短棍抛回去。"
            "“怂。”贝克林单手接住，自己站到了新兵对面，“行了，接着练。”"
            "周围哄笑起来，哈根在树底下摇了摇头。"
            jump militia_reunion

    # 切磋时你还没有盾（小圆盾在哈根家给, 作者已定）。打完生命恢复原样：切磋不算伤
    $ spar_hp = hp
    $ play_music(MUSIC_BATTLE, fade=1.0)
    call battle("recruit_spar", free_round=spar_free, enemy_first=spar_first, mocked=spar_mocked)
    $ spar_result = _return
    $ hp = spar_hp
    # ---- 改稿（白天不放节庆曲, 2026-12-02），旧稿注释在下面 ----
    # [改稿前] $ recruit_steady = False
    # [改稿前] $ play_music(MUSIC_FESTIVAL, fade=2.0)
    $ recruit_steady = False
    # 打完回到这个地点该放的（白天曲 + 环境音）
    $ music_resume(2.0)

    if spar_result == "win":
        $ visited.add("spar.won")
        if "spar.trick" in visited:
            "“欺负新兵还耍赖？”贝克林抱着胳膊。“此乃战斗的核心，你还是太嫩了，小子。不过能看出来你的基础不错，加油。”你拍了拍新兵的肩膀。新兵一脸茫然地点头。"
        else:
            "围着看的民兵吹起了口哨。贝克林撇撇嘴：“赢个新兵，看把你得意的。”"
    elif spar_result == "flee":
        $ visited.add("spar.fled")
        "你把短棍一扔，举起双手：“不打了不打了，我认输。”新兵愣在原地，棍子还举着。“出息。”贝克林笑得直不起腰。"
    else:
        $ visited.add("spar.lost")
        "贝克林伸手把你拉起来：“没事罢，伊斯平。你这点水平，在外面这几年怎么活下来的？”新兵握着棍子，半天没回过神：“我……赢了？”"
    if spar_result != "flee":
        "新兵抱着棍子冲你鞠了一躬：“谢、谢谢伊斯平哥。”"

# 叙旧（作者已润色；作者 2026-11-23：放在打完再说）。打没打都有
label militia_reunion:
    # 待润色：
    call becklin_catchup("贝克林把棍子往肩上一扛，走了过来：")

# ---------- 哈根 ----------
# 退休的商队护卫, 带民兵；伊斯平小时候的剑也是他教的（作者已定）。膝盖中过一箭（作者已定, 致敬《上古卷轴》, 台词作者定）
label militia_hagen:
    nvl clear
    "哈根拄着拐慢吞吞走过来，抬手拍了拍你的肩。"
    if "spar.refused" in visited:
        "“怎么，小伊斯平，现在连棍子都不接了？在外头让人打怕了？”"
    elif "spar.fled" in visited:
        "“打到一半就举手？在外头让人打怕了？”"
    else:
        "“剑还拿得稳嘛，小伊斯平。就是脚底下还跟以前一样飘。”"
    if "spar.lost" in visited:
        "“输给新兵？待会儿上我那儿，我跟你说说。”"
    "“正好你回来了，下午得空来我屋里搭把手。今晚要用的铜锣还在阁楼上。我这膝盖，爬不上去喽。”"
    menu:
        "“行，待会儿过去。”":
            "“不急，这边练完了我才回。”"

        # 2026-11-23（外部意见，作者认可）：受托当下就能跟他一起走, 不用先跑一趟锁着的门。台词作者润色过（2026-11-24）
        "“我在这里等会，一块儿走。”":
            $ visited.add("hagen.waitwalk")
            "“那敢情好。再练一轮就收。”"

        "“您那膝盖不是早好了吗？”":
            "他拍了拍膝盖：“好？这辈子都好不了咯。”"

        "“怎么不叫贝克林？”":
            "“她？上去能把我房梁拆了。”“我听见了！”贝克林在那边喊。"

    $ gain_clue("hagen_gong")
    # timer：再走 HAGEN_STEPS 步他才到家（village_moves 由 enter_location 记）
    $ hagen_ready_at = village_moves + HAGEN_STEPS

# ---------- 吊坠被捡走 ----------
# 人挤人掉的（作者已定）。自动察觉：成功当场看见是谁捡走、往哪去；失败走到下一个地方才发现（作者已定）
label militia_pendant:
    nvl clear
    "民兵们一窝蜂围上来，有的拍你的肩膀，有的问你外面好不好玩，你被挤得东倒西歪。"
    $ pendant_drop()
    call do_check("perception", 12, can_reroll=False)
    if _return["result"] == "success":
        $ visited.add("pendant.saw")
        # 突发事件 BGM 先停一下（2026-12-02）, 人影没了再接着放
        $ music_pause()
        "脖子上忽然一轻。你低头一看，白金吊坠连着断绳，正滚进人堆脚底下。"
        if "home.self" not in visited:
            "{think}小时候弹琴老头送你的东西，走南闯北从没摘过。{/think}"
        "你弯腰去捞，地上已经空了。只瞥见一个矮小的身影从人腿缝里一钻而出，贴着墙根往码头那边溜了。"
        # 热点：往码头去了（2026-12-01）
        $ hot("village_dock")
        $ gain_clue("lost_pendant")
        $ add_note("lost_pendant", "saw")
        "等你挤出人堆，早已没了影。"
        $ music_unpause()
    "贝克林拿棍子把人轰回去：“行了行了，晚上再闹！伊斯平，天黑广场见！”"

    $ visited.add("spar.done")
    # 2026-11-24：不再一口气全开（“地图全部画出来”已作废, 改成问出来才亮）。哈根托你取锣, 亮出他家
    # $ revealed.update(n for n in VILLAGE_DAY if n != "village_fishing")
    $ revealed.add("village_hagen")
    # 这句提示挪到了回家放下行囊时（day_home_first, 2026-11-24）：
    # "{size=-6}{color=#9a8f7e}（今天晚上在村里会举办一年一度的丰收节，下午可以在村子里随便走走。或者直接在家等到天黑。）{/color}{/size}"
    # 说好了等他收操一块儿走：最后一轮练完就跟他回家（作者 2026-11-24 看过）
    if "hagen.waitwalk" in visited:
        $ visited.add("hagen.walked")
        "哈根冲新兵们吼了一嗓子：“最后一轮！练完收工！”"
        "一轮练完，他拄着拐站了起来：“走吧，小伊斯平。”"
        call move_to("village_hagen")
        jump hagen_inside
    jump militia_menu

# 回家选“等到天黑”：下午到此为止（作者已定）
label day_dusk:
    menu:
        "天一黑就是节庆了。下午没办完的事，只能先放着。"

        "等到天黑":
            pass

        "再出去转转":
            jump home_menu

    $ visited.add("day.dusk")
    # 下午的热点到此为止（2026-12-01）
    $ village_hot.clear()
    # 从这里到唱完是连着的演出, 地图锁住（home_knock 也会锁）
    $ map_locked = True
    # 选项改成“在床边坐一会儿”（2026-11-23）, 这句跟着改。待润色：
    # ---- 改稿（白天不放节庆曲, 2026-12-02），旧稿注释在下面 ----
    # [改稿前] "你在床边坐下，本来只想歇一会儿，往后一靠就躺倒了。窗外的动静慢慢小了，天色一点点暗了下来。"
    # 白天曲跟着天色一起收掉, 傍晚只剩海浪, 等贝克林敲门时节庆曲才响（home_knock）
    $ music_hush(fade=4.0)
    "你在床边坐下，本来只想歇一会儿，往后一靠就躺倒了。窗外的动静慢慢小了，天色一点点暗了下来。"
    jump home_menu

# ---------- 民兵空地（再来） ----------
label militia_enter:
    # 第一次来：哈根、贝克林、切磋、吊坠（上面那一串）
    if "spar.done" not in visited:
        jump militia_first
    call day_arrive
    # 哈根收了工（跟他一起回了家, 或者自己到家了：他向来最后一个走）：民兵不再练（2026-11-28 排查时间矛盾）。待润色：
    if hagen_home():
        "空地上静了不少，只剩几个民兵在收拾木桩。贝克林正把短棍别回腰间，抬头看见你，扬了扬下巴。"
    else:
        "空地上的号子还没停，一排木棍起起落落，卷起一层薄灰。贝克林在队前站着，抽空冲你挥了挥棍子。"
    if "hagen.done" not in visited and not hagen_home():
        "老哈根还窝在场边那棵树底下，隔一会儿就冲慢半拍的新兵吼一嗓子。"

label militia_menu:
    menu:
        "你要做什么？"

        "问问民兵，刚才有没有看见谁捡了东西" if pendant_hunt() and "pendant.ask.militia" not in visited:
            $ visited.add("pendant.ask.militia")
            "“没注意啊，刚才挤成那样。”一个民兵挠挠头，“不过好像有个小孩钻来钻去的？”“小孩哪里允许来这里，小孩都在码头自己玩呢。”另一个说。"
            # 热点：小孩都在码头（2026-12-01）
            $ hot("village_dock")
            $ smallguy_note("militia")
            jump militia_menu

        "跟贝克林说两句":
            "贝克林让新兵们自己练着，拄着棍子走过来：“怎么，还想再找人练练？”"
            jump militia_becklin

        # timer 没满时, 回空地找他：他收工跟你一起走（作者已定做法）
        "“哈根，现在去你那儿？”" if "hagen.done" not in visited and not hagen_home():
            $ visited.add("hagen.walked")
            "他冲新兵们吼了一嗓子：“行行行，今天就到这！”拄着拐站了起来。“走吧，小伊斯平。”"
            call move_to("village_hagen")
            jump hagen_inside

        "看一会儿他们练":
            "“一！二！嘿！”那个年轻人看起来还是没掌握要领。"
            jump militia_menu

# 空地上跟贝克林聊两句（她在带新兵, 聊几句就回去；深的话留到夜聊）
label militia_becklin:
    menu:
        "“你看见我的吊坠没有？”" if pendant_hunt() and "pendant.ask.becklin" not in visited:
            $ visited.add("pendant.ask.becklin")
            "“吊坠？……哦，你脖子上那个。”她挠了挠短发，“刚才挤成一团，没注意。你问问别人吧。”"
            jump militia_becklin

        "“晚上广场都有什么？”" if "militia.becklin.night" not in visited:
            $ visited.add("militia.becklin.night")
            "“老样子。投斧、骰子、烤鱼。领唱原本是渔夫家老大，不过你回来了，大伙肯定得起哄把你推上去。”"
            jump militia_becklin

        "“刚刚那个新兵，是谁，之前好像没见过？”" if "militia.becklin.recruit" not in visited:
            $ visited.add("militia.becklin.recruit")
            "“去年刚进队的。”她叹了口气，“胆子比虾米还小，一喊开打就闭眼。哈根也没辙。”"
            jump militia_becklin

        "“民兵队现在归你管了？”" if "militia.becklin.boss" not in visited:
            $ visited.add("militia.becklin.boss")
            "“哈根管，我就是个跑腿喊号子的。”她冲树底下努了努嘴。"
            jump militia_becklin

        "“缺牙那家伙的骰子有问题。”" if dice_evidence() >= 1 and dice_rigged():
            call dice_tell_becklin
            jump militia_becklin

        # 荆棘堡塔顶的风灯和毯子是她的：今晚轮她守塔（作者 2026-11-24）。先去过荆棘堡、进去看过才有。作者润色过
        # ---- 改稿（荆棘堡样板 2026-12-02），旧稿注释在下面 ----
        # [改稿前] "“荆棘堡塔上那盏风灯，是谁放的？”" if "keep.inside" in visited and "keep.ask.lamp" not in visited:
        # 荆棘堡样板（2026-12-02）：塔顶认出了她的死结, 换一种问法。【待润色】
        "“今晚轮你守塔？毯子上那个死结，一看就是你打的。”" if "keep.blanket.becklin" in visited and "keep.ask.lamp" not in visited:
            $ visited.add("keep.ask.lamp")
            "“眼还挺尖。”她一点不意外，“全村人都在广场上闹，海上总得有人盯着。”"
            "她上下扫了你一眼，笑出声：“又跑荆棘堡去了？跟小时候一个样。正好，晚上喝酒就去那儿。”"
            jump militia_becklin

        "“荆棘堡塔上那盏风灯，是谁放的？”" if "keep.tower" in visited and "keep.blanket.becklin" not in visited and "keep.ask.lamp" not in visited:
            $ visited.add("keep.ask.lamp")
            "“哦，那个是我的。”她一点也不奇怪，“今晚轮到我守塔。全村人都在广场上闹，海上总得有人看着。”“你又跑那儿去了？跟小时候一个样。”她哈哈一笑，“正好，晚上喝酒就去那儿。”"
            jump militia_becklin

        "“不耽误你了，晚上见。”":
            "“晚上广场见！”她转身冲新兵们吼，“看什么看，接着练！”"
            jump militia_menu

# ---------- 哈根的屋子 ----------
label hagen_enter:
    call day_arrive
    if "hagen.done" in visited:
        "哈根搬了条矮凳坐在门口晒太阳，见你过来，点了点头。"
        jump hagen_idle
    if not has_clue("hagen_gong"):
        "门板上挂着把铁锁。这个时辰，他多半还在民兵空地上骂人。"
        jump hagen_idle
    if not hagen_home():
        "门还锁着。哈根还在空地那边，练完了他向来是最后一个走的。"
        jump hagen_idle
    "哈根刚走到门前，听见脚步声，回头冲你招招手：“来得正好。”"

label hagen_inside:
    if "hagen.walked" in visited:
        "“到了，到了，看看这小伊斯平，跟你走的时候没啥变化罢。”"
    "他在兜里摸了半天，才摸出一串钥匙把门捅开。屋子不大，东西堆得几乎下不去脚：木箱子叠着木箱子，墙上挂着发黄的地图、佩剑和乱七八糟的绳套，门框边上还刻着密密麻麻的道子。头顶的阁楼口黑洞洞的，只有铜锣的一角探在边上，借着门缝透进来的光，微微发亮。"
    if "hagen.seen" not in visited:
        $ visited.add("hagen.seen")
        "{think}屋里还是那股皮革混着旧铁的味道。这老头看着凶，其实对你们一点办法没有。小时候你和贝克林老往这儿钻，缠着他讲商队路上的事。他讲一件，贝克林能追问十句。{/think}"

label hagen_menu:
    # 翻箱子是带骰子的选项：第一次见到检定时说明（只说一次）
    call check_hint
    $ tag_rummage = check_tag("stealth", 12)
    menu:
        "你要做什么？"

        # 按类分组（作者 2026-11-23）：屋里的东西在 hagen_look
        "看看屋里的东西":
            jump hagen_look

        "“您这膝盖，到底是怎么回事？”" if "hagen.look.knee" not in visited:
            $ visited.add("hagen.look.knee")
            # 致敬《上古卷轴》的那句, 作者写的（2026-11-28 回填）
            "他拍了拍膝盖：“你知道的，没办法，膝盖中了一箭。”"
            jump hagen_menu

        "“您跑商队的时候，见过个子跟孩子一样高的大人吗？”" if heard_smallguy() and "pendant.ask.hagen" not in visited:
            $ visited.add("pendant.ask.hagen")
            $ visited.add("pendant.halfling")
            # 作者 2026-11-23：捡到就算自己的, 所以不是“满世界打听失主”, 是先问一圈、没人要就归自己。待润色：
            "“半身人？跑商队的时候见得多了。”哈根乐了一声，“那些小家伙手脚快得很，地上见着什么顺手就揣兜里。不过他们倒也不算偷，捡到东西总会先四处问一圈有没有人认，实在没人认才算自己的。”他瞥了你一眼，“怎么，你小子丢东西了？”"
            $ add_note("lost_pendant", "hagen")
            jump hagen_menu

        # 翻箱子（作者 2026-11-23）：隐匿检定, 成了拿走一枚钱；没成被抓, 一半一半看他告不告诉贝克林
        "趁他不注意，翻翻那几个箱子 [tag_rummage]" if "hagen.caught" not in visited and "hagen.coin" not in visited:
            call do_check("stealth", 12, can_reroll=False)
            if _return["result"] == "success":
                $ visited.add("hagen.coin")
                "他正背对着你，冲阁楼口嘀嘀咕咕。你轻轻掀开一个箱盖，最上面躺着一枚钱币。你顺手揣进了兜里。"
                $ gain_item("coins")
            else:
                $ visited.add("hagen.caught")
                "你刚把箱盖掀开一条缝——“翻什么呢？”"
                if renpy.random.random() < 0.5:
                    "哈根哈哈一笑：“跟小时候一个德性。”"
                else:
                    $ visited.add("hagen.told_becklin")
                    "哈根笑眯眯地看着你：“行，晚上看我不在篝火前替你宣扬宣扬。”"
            jump hagen_menu

        "去把锣拿下来":
            jump hagen_gong

# 哈根屋里的东西
label hagen_look:
    menu:
        "看看墙上那张旧地图" if "hagen.look.map" not in visited:
            $ visited.add("hagen.look.map")
            $ visited.add("hagen.citygate")
            "一张发黄的商路图，密密麻麻的线像树根一样爬满纸面，正中画着个圈。“中心城，全大陆最大的城。”哈根凑过来，“哪天你要去，走东门。西门那帮守卫，畜生一群，见了外乡人就伸手。”"
            # 中心城的心声和笔记（作者 2026-12-06 提）。【Claude 照作者的句子补的, 待润色】
            # 2026-12-06 作者：这里多半是第一次正经说到“真的骑士”, 多写几句样子（马、甲、兵器、徽章）, 以前只在图画书上见过。旧稿注释在下面
            # 纹章只说“各家不一样”, 不写具体图案（王冠是古卷里最高一级, 现在没人用, 09 表）。
            # 银剑徽章：候选, 想接古老者的团徽 = 吊坠的“剑”记号（08-world）,【待作者定】
            # [改稿前] "{think}全大陆最大的城邦。这两年你东奔西走，偏偏没机会去。倒是在路上撞见过一回城里的骑士：一队人马占了整条路，旗子举得比人还高，赶车的、挑担的全得缩到路边，等他们慢悠悠地过去。阵仗大得很。{/think}"
            # 作者润色（2026-12-06）
            "{think}全大陆最大的城邦，这两年东奔西走却偏偏没去过，倒是在路上撞见过一回城里的骑士。{/think}"
            "{think}十几匹高头大马排成两列，占了整条路。马披着绣边的马衣，人从头到脚裹在板甲里，擦得能照出人影。腰挂长剑，鞍边插长枪，枪头下飘着窄窄的小旗。{/think}"
            "{think}盾上画着各式的纹章，没有两面一样，胸口却都别着同一枚银色的剑形徽章。所有人全缩到路边，等他们慢悠悠地过去。{/think}"
            "{think}从前你只在图画书上见过这副模样。没想到他们真的存在。“之后一定要去一次。”你是这么想的。{/think}"
            $ hear_city("hagen")
            jump hagen_look

        "看看门框上那一排刻痕" if "hagen.look.marks" not in visited:
            $ visited.add("hagen.look.marks")
            "门框上密密麻麻一排刻痕，越往上越歪。“贝克林那丫头刻的。过去她每赢我一回，就刻一道。”“……这么多？”“后头那些是我让着她的。”他压低声音，“别往外说。”"
            jump hagen_look

        "看看那把磨得发亮的旧剑" if "hagen.look.sword" not in visited:
            $ visited.add("hagen.look.sword")
            "“那年在路上，七八个人从林子里窜出来。”他摸了摸剑柄，“最后货虽然丢了，好歹人都活着。护卫就是干这个的。更别说当时我一个人——”"
            "“哈根，这故事你至少讲过十遍了。”"
            jump hagen_look

        "看看阁楼口那面锣" if "hagen.look.gong" not in visited:
            $ visited.add("hagen.look.gong")
            "“早年挂在荆棘堡上，海上来船就敲。”他眯眼往上看，“后来没人上去了，村长怕它生锈，就搬我这儿存着。”"
            jump hagen_look

        "不看了":
            jump hagen_menu

label hagen_gong:
    call check_hint
    $ tag_climb = check_tag("athletics", 12)
    menu:
        "怎么把锣弄下来？"

        "直接爬上阁楼 [tag_climb]":
            call do_check("athletics", 12, can_reroll=False)
            if _return["result"] == "success":
                "你踩着箱子两下就上去了，把锣递了下来。"
            else:
                $ visited.add("hagen.climb.fail")
                "脚下一滑，半个阁楼的杂物跟着你哗啦啦砸了下来。哈根笑得直拍膝盖：“脚底下飘，我刚才说什么来着！”锣倒没摔坏。乱七八糟的东西里，滚出一只旧铁皮水壶，壶身上刻着一排细小记号。“这个啊，这个是我们商队的记号。一道记号，一个落脚点。”他弯腰捡起水壶，在手里转了转，“好些年没见着它了。”"

        # 作者 2026-12-06：选项上说明代价（会力竭）
        "先帮他把底下的箱子挪开（耗费一些体力和时间）":
            "你把木箱一只只搬到门外。哈根坐在门槛上，你搬一只，他就跟着絮叨一只，一会儿说这只在哪条商路上换的，一会儿说那只又是哪年押货人家送的。等箱子挪空，阁楼口矮了一截，你喘着气伸手把锣够了下来。"
            $ gain_exhaustion()

        "去空地把贝克林叫来":
            "你跑回空地把贝克林拽了过来。“叫我？我是你们家长工？”她转头瞪向哈根，“你刚才说我什么来着？”"
            "“哪有的事，我说的是请，贝克林女士。”她嘴里骂着，单手一探就把锣拎了下来。"

    $ visited.add("hagen.gong")

    # 小圆盾（作者已定，2026-11-22：在哈根家给, 装备教学也在这里）。他的两句是作者的句子
    nvl clear
    "哈根从床底下拖出一面小圆盾，拍掉浮灰：“明天又走是吧？这个收着，我以前用的，抗造。很多时候就靠它救命。”"
    menu:
        "收下":
            pass
        "“不过那您用什么？”":
            "“我？我都不出门了，留着挡雨啊？”"
    call hagen_shield

    if "spar.lost" in visited:
        $ visited.add("hagen.tip")
        "“刚才那几下，你光盯着他的棍子了。”他拿拐杖点了点地，“忘了我教你的第一句？看人别看手，看脚。畜生也一样，扑过来前，总得先蹬一下后腿。”"

    "“锣先放我这儿，天黑前民兵来扛。”他把你往门外推，“去吧，难得回来一趟，转转去。晚上好好唱。”"
    $ visited.add("hagen.done")

label hagen_idle:
    menu:
        "你要做什么？"

        # 哈根到家了, 空地那边已经收工（2026-11-28 排查时间矛盾）。收工那句待润色
        "坐一会儿":
            if hagen_home():
                "门口晒得暖洋洋的。远处空地上已经没了号子声。"
            else:
                "门口晒得暖洋洋的。远处空地上，民兵整齐地练习声，还在一声一声地持续。"
            jump hagen_idle

        # 作者 2026-12-06：先删掉（不知道有什么意义）
        # [改稿前] "“再给我讲讲商队的事吧。”" if "hagen.done" in visited and "hagen.story" not in visited:
        # [改稿前]     $ visited.add("hagen.story")
        # [改稿前]     "“那年在河口港，商队里混进来一个半身人，一路上帮我们找丢的东西。”他嘿嘿一笑，“后来才知道，都是他自己先‘捡’走的。”"
        # [改稿前]     jump hagen_idle

# 拿到小圆盾、装到副手上（装备教学）。哈根家和第二天早上村口（没去他家的兜底）都调用它
# 现在还没有装备界面：先用一个选项装上, 提示说清楚装在哪、有什么用。以后有了装备栏再改成“打开随身物品”
label hagen_shield:
    $ gain_item("small_shield")
    menu:
        "把盾绑在左臂上":
            $ equip("small_shield")
            "你把皮带勒紧，抬了抬胳膊。挺趁手。"
    "{size=-6}{color=#9a8f7e}（小圆盾装在副手上。战斗里，你会更不容易被打中。）{/color}{/size}"
    return

# ---------- 广场（下午：正在搭台） ----------
label square_day:
    call day_arrive
    "还没拐进广场，锯木头的嘎吱声就顺着风传过来了，底下还压着一股烤鱼的焦香。"
    "空地正中已经垒起一人多高的柴堆，干柴架得严实，只等天黑点火。边上几个人正抬着木板往台架上递，锤子叮叮当当地敲，落了一地白木屑。"
    if "square.scrap" not in visited:
        "台子脚下滚着几截锯剩的边角料，断口还泛着新木头的浅黄。"
    if "lute.tuned" in visited:
        "台边坐着渔夫家的大儿子，正抱着琴叮叮咚咚地练。音是准了，手还是生。"
    else:
        "台边蹲着渔夫家的大儿子。他抱着把旧琴跟琴弦较劲，拧两下，拨一声，音走得连自己都皱眉。"
    if "fest.fish" not in visited:
        $ visited.add("fest.fish")
        "{think}往年篝火烧得最旺的时候，站在这台子上的都是你。走了这两年，听说一直是他在顶着。{/think}"
        "顺着油烟味往边上看，烤鱼摊的大婶已经把架子支开了。她听见脚步声，抬头瞥见是你，拿油乎乎的铁铲朝这边扬了一下：“来啦？”"
    if "sailor.left" in visited:
        "斜对面最显眼的那张桌子已经被人占了。缺牙水手翘着二郎腿啃烤鱼，吃得理直气壮。大婶翻鱼的间隙往那边扫了一眼，白眼差点翻到天上去。"

label square_day_menu:
    menu:
        "你要做什么？"

        # 按人分组（作者 2026-11-23：能按大类整合的整合）。大婶的话头都在 square_auntie
        "跟烤鱼摊的大婶聊聊":
            jump square_auntie

        "跟缺牙水手搭话" if "sailor.left" in visited:
            "“又是你？”他冲你晃了晃手里的鱼。"
            call dock_sailor
            jump square_day_menu

        "看他们搭台":
            "“往左！往左！你那是右！”"
            jump square_day_menu

        # 搭台剩下的短料：不用检定（作者 2026-11-25）。【待润色】
        "看看台子底下那堆边角料" if "square.scrap" not in visited:
            $ visited.add("square.scrap")
            "长的短的都有，都是今天刚锯下来的，干得很。你蹲下来挑了几根顺手的。“要就拿走！”扛木板的人头也不回，“省得晚上绊着人。”"
            $ gain_item("wood")
            jump square_day_menu

        # 修琴（骨架五, sidequests.rpy）
        "走到台子边，看看渔夫家的大儿子" if "lute.taught" not in visited:
            call lute_son
            jump square_day_menu

# 烤鱼摊的大婶
label square_auntie:
    menu:
        "“大婶，您这几年还好吧？”" if "square.auntie.how" not in visited:
            $ visited.add("square.auntie.how")
            "“好什么好。”她嘴上嫌弃，手里的铁铲没停，“鱼越来越难打，柴火倒越来越贵。你们这帮小崽子，翅膀一硬全往外跑。”她把一条鱼翻了个面，拿铲柄朝你点了一下：“也就你还记得回来过节。”"
            jump square_auntie

        "“大叔呢？今天怎么没帮您看摊？”" if "square.auntie.husband" not in visited:
            $ visited.add("square.auntie.husband")
            $ visited.add("rumor.dice")
            "“别提那个死鬼。”她手腕一抖，炭火里溅起几点火星，“去年把修船的钱全输给了缺牙那个家伙。今年听说还要上桌——你说气人不气人？”"
            jump square_auntie

        "“今年谁领唱？”" if "square.auntie.singer" not in visited:
            $ visited.add("square.auntie.singer")
            $ visited.add("rumor.lute")
            "“还能有谁，渔夫家老大呗。”她朝台子那边努了努嘴，“那把琴从中午拧到现在，叫得跟踩了猫尾巴似的。”"
            "“你回来了，晚上好歹坐边上搭把手。”"
            jump square_auntie

        "“大婶，鱼王爱吃什么饵？”" if "rumor.fishking" in visited and "fish.bait.known" not in visited:
            $ visited.add("fish.bait.known")
            "“鱼王？那东西嘴刁得很，只认活虾。”她撇撇嘴，“我家那死鬼年年拿碎鱼糊弄，年年拎个空篓子回来。”"
            jump square_auntie

        "问问大婶，有没有见过一个白金吊坠" if pendant_hunt() and "pendant.ask.auntie" not in visited:
            $ visited.add("pendant.ask.auntie")
            # ---- 改稿（09），旧稿注释在下面 ----
            # [改稿前] "“白金的？”大婶一拍大腿，“有个小个子刚才来问过我，谁戴着白金的链子！”“个子跟十岁的孩子差不多，脸却是大人的脸。光着脚，背着个比他还大的包。之前倒是没见过这家伙，估摸着是来参加节庆的。”"
            "“你也丢东西了？刚才有个光脚的小个子，挨个问谁戴白金链子。我说拿来给我瞧瞧，他还不肯，非得让失主先说出模样。”"
            $ smallguy_note("auntie")
            call pendant_halfling
            jump square_auntie

        "看她烤鱼":
            "她一手翻鱼，一手赶苍蝇，嘴里还在骂她家那口子。"
            jump square_auntie

        "说点别的吧。":
            jump square_day_menu


# 心声认出半身人（玩家不知道、伊斯平知道的事, 用心声补上；作者已定）。只说一次
label pendant_halfling:
    if "pendant.halfling.voice" in visited:
        return
    $ visited.add("pendant.halfling.voice")
    $ visited.add("pendant.halfling")
    "{think}小孩的个子，大人的脸，光着脚……你在路上见过这样的人。是半身人。不过半身人可不多见，你知道的半身人都十分恋家，你可不记得有半身人住在村里。{/think}"
    # 后半句作者 2026-11-23 改
    "{think}他们走到哪儿捡到哪儿，捡到的东西就算自己的。但是如果真是有失主找上门，只要能让他们相信是你掉的，他们也不会强占着东西不放。{/think}"
    if pendant_hunt():
        $ add_note("lost_pendant", "halfling")
    return

# ---------- 晒网场 ----------
label netyard_enter:
    call day_arrive
    "木架子一排排支在空地上，挂满了刚洗过的渔网，太阳从网眼里漏下来，在地上晃成碎块。几个老人坐在网影底下，腿上搭着网，手里的梭子沙沙地来回穿。"
    if "netyard.greet" not in visited:
        $ visited.add("netyard.greet")
        "{think}小时候你最怕路过这儿。一被看见，就得坐下来穿梭子，补不完不许走。你和贝克林手笨又坐不住，一穿就是一下午。不过村里大大小小的闲话，也全是从这片网底下传出去的。{/think}"
        "几个老人眯着眼，隔着网眼把你上下打量了半天。“谁家的？”“伊斯平！唱歌那个！”“哦——长这么高了。”靠边那个老头往旁边挪了挪屁股，“回来啦，小伊斯平。”"

label netyard_menu:
    call check_hint
    $ tag_mend = check_tag("sleight_of_hand", 12)
    $ tag_tale = check_tag("performance", 12)
    menu:
        "你要做什么？"

        # 按人分组（作者 2026-11-23）。跟老人们闲聊的话头在 netyard_elders；补网、讲故事是坐下来干的事, 留在外面
        "跟老人们聊聊":
            jump netyard_elders

        # 补网（作者 2026-11-23：加别的检定, 不只为线索服务）：巧手。成了老人们话多, 说到鱼王
        "坐下来帮他们补一会儿网 [tag_mend]" if "netyard.mend" not in visited:
            $ visited.add("netyard.mend")
            "老人们把梭子塞给你，一边看你补，一边摇头。"
            call do_check("sleight_of_hand", 12, can_reroll=False)
            if _return["result"] == "success":
                $ visited.add("rumor.fishking")
                "你手指一勾一绕，破洞眨眼就合上了。靠边那个老人凑近瞅了一眼，点点头：“行啊，在外头混这几年，手倒没生。”老人们一松口，话匣子就开了。东家的船、西家的媳妇，绕了一大圈，最后还是绕回了码头：“那边比完了吧？今年肯定又没人把鱼王拽上来。”"
            else:
                "线在你手里越绕越死。老头一把夺过梭子：“出去几年，手艺一点没长。再让你补下去，明年大伙都得喝西北风。”"
            jump netyard_menu

        # 讲外面的事：表演。成败都会提到那个小个子（他缠着老人们问过老故事）
        "给老人们讲讲外面的事 [tag_tale]" if "netyard.tale" not in visited:
            $ visited.add("netyard.tale")
            "老人们一听，梭子都停了。"
            call do_check("performance", 12, can_reroll=False)
            if _return["result"] == "success":
                "你挑了几件路上的趣事讲，讲到一半，几个老人笑得直咳嗽。“比上午那个小个子强多了。”一个老头抹了抹眼角，“那个光会问，不会讲。”"
            else:
                "你讲得磕磕绊绊，没说几句，靠边那个已经打起了呼噜。“还不如上午那个小个子呢。”另一个补了一句，“人家起码会问。”"
            "“哪个小个子？”“差不多到你腰那么高，缠着我们问了一上午老故事，边听边往小本子上记。起先还当是谁家顽童，看样子是路过来凑节庆的。”"
            $ smallguy_note("elders_chat")
            jump netyard_menu

        "在网底下坐一会儿":
            "太阳从网眼里漏下来，在地上晃成一片一片的。老人们的梭子“沙沙”地响。"
            jump netyard_menu

# 网底下的老人们
label netyard_elders:
    menu:
        "问问老人们，有没有见过一个白金吊坠" if pendant_hunt() and "pendant.ask.elders" not in visited:
            $ visited.add("pendant.ask.elders")
            # ---- 改稿（09），旧稿注释在下面 ----
            # [改稿前] "“白金链子？”一个老人眯起眼，“有个小个子也来问过我们，谁戴白金链子。我们哪戴得起那个。”“问完就往码头那边去了。”"
            "“哦，记故事的那个。上午问我鱼王有多大，下午来问链子。我说不知道，他连网都替我翻过来了，怕是勾在里头。”"
            $ smallguy_note("elders")
            jump netyard_elders

        # 问法作者改了（2026-11-28）；回答的头两个字跟着改成“见过？”, 待润色
        "“今年没人钓起来，那您呢，您见过鱼王吗？”" if "rumor.fishking" in visited and "netyard.fishking" not in visited:
            $ visited.add("netyard.fishking")
            $ visited.add("fish.tip.jump")
            "“见过？”一个老头从鼻子里哼了一声，“年轻那会儿，我差一点就把它拉上岸了。”他停下梭子，两只手虚虚一握：“那东西要跳之前，线会先静一下，水面鼓个包。我就是那一下手松了……”他没再往下说，低头接着补网。"
            jump netyard_elders

        # 鱼王的传说（作者 2026-12-06：传说里只有一个尖耳朵的旅者钓起过鱼王）。接村子的两段来历：种大树的“尖耳朵的旅人”（08-world）
        # 老人只说传下来的话, 不解释他是谁。【Claude 补的, 待润色】
        "“鱼王就从来没人钓上来过？”" if "rumor.fishking" in visited and "netyard.fishking.legend" not in visited:
            $ visited.add("netyard.fishking.legend")
            "“有过一个。”几个老人互相看了一眼，“听老辈人说，早年有个尖耳朵的旅人，在礁石上干坐了一下午，还真把它拽上来了。”"
            # [改稿前] "“拽上来看了一眼，又给放回去了。”另一个老人接着说，“就是在村口种树的那个。”“为啥放了？”“谁知道。外乡人的脑子。”"
            # 作者 2026-12-06：拽上来以后大家摆了一场盛宴。【Claude 补的, 待润色】
            "“那条鱼大得一条船都装不下，全村人围着吃了一整夜，比过节还热闹。”另一个老人咂了咂嘴，像是自己也吃过似的，“就是在村口种树的那个旅人。”"
            jump netyard_elders

        # 待润色：
        "“这些年村里有什么新鲜事？”" if "netyard.news" not in visited:
            $ visited.add("netyard.news")
            "“新鲜事？”老人们你一言我一语地聊起来，从谁家船换了新帆扯到谁家闺女嫁去了河口港，绕来绕去。听了一圈，全是你在村里时就听过八百遍的旧事。"
            jump netyard_elders

        "说点别的吧。":
            jump netyard_menu


# ---------- 码头 ----------
# 码头和钓鱼处 2026-11-23 拆开（作者）：码头是船、缺牙水手、玩骰子的孩子们；钓鱼大赛、渔夫们、礁石在钓鱼处。
label dock_enter:
    call day_arrive
    "码头上满是咸腥味。今年最后一网鱼堆在木板尽头，几只海鸥贴着桅杆来回盘旋，叫得刺耳，随时准备往下扑。"
    if "dock.seen" not in visited:
        $ visited.add("dock.seen")
        "不知谁先喊了一嗓子：“哎，那不是小伊斯平吗！”卸鱼的、修船的，一下子全直起了腰。"
        "“真回来了！”“我就说今年丰收节准有好事！”一个渔夫把湿漉漉的手往你背上一拍，留下个带鱼腥味的巴掌印。“晚上可得唱啊！”“唱三首！”码头上闹哄哄地笑成一片。"
        "{think}小时候你天天泡在这儿。大人们的船一靠岸，你就钻进人缝里，抢网底漏出来的小鱼。{/think}"
    if "dock.contest" not in visited:
        "码头另一头挤得密密麻麻，渔夫们的竿子一排伸向海面，隔老远都能听见那边的起哄声。"
    # 到了码头, 地图上才出现钓鱼处（作者 2026-11-23）
    $ revealed.add("village_fishing")
    "脚边不远处的石阶上，几个孩子正蹲在一起，脑袋凑得很近，不知在捣鼓什么。"
    if "dock.drift" not in visited:
        "再往外头的潮线看去，几截冲上岸的浮木横在湿沙里，让太阳晒得发白。"
    if "sailor.left" not in visited:
        "靠岸的旧木船里，缺了门牙的水手盘腿坐着，低头拿梭子补网。"
    else:
        "缺牙水手那条船空着，一团渔网胡乱堆在船头，梭子还插在上头。"

label dock_menu:
    $ tag_box = check_tag("investigation", 12)
    $ tag_drift = check_tag("survival", DRIFT_DC)
    menu:
        "你要做什么？"

        # 按人分组（作者 2026-11-23）。孩子们的话头在 dock_kids, 缺牙水手在 dock_sailor
        "到孩子们那儿看看":
            jump dock_kids_enter

        # 第四步：他去广场以后, 船上没人, 才能翻（dice_sailor 里他会走）
        "趁船上没人，翻翻那堆渔网 [tag_box]" if "sailor.left" in visited and "dice.kids.seen" in visited and "dice.box.tried" not in visited:
            call dice_boat
            jump dock_menu

        "跟缺了门牙的水手打个招呼" if "sailor.left" not in visited:
            if "sailor.met" not in visited:
                $ visited.add("sailor.met")
                # [改稿前] "“哟，唱歌的回来了！”他咧开嘴，门牙那儿空了一个洞，“晚上骰子桌来不来？我今天走运得很，前几天半夜还让我撞见一件稀奇事——”"
                # 回填 2026-12-06：Claude Docs「第一章下午：待润色汇总」十二（2026-11-26 起草）。待润色：
                "他抬头看见你，把梭子往网上一插：“哟，小伊斯平！回来啦？”他咧嘴一笑，漏出豁了口的前牙，“小时候偷我船上虾那笔账，叔可还记着呢。”"
            else:
                "“又来了？”他头也不抬，手上的梭子穿来穿去。"
            call dock_sailor
            jump dock_menu

        # 浮木：外面晒干了, 里头不一定（现实里浮木吸饱了水, 要挑干透的）。只试一次。【待润色】
        "看看潮线上那几截浮木 [tag_drift]" if "dock.drift" not in visited:
            $ visited.add("dock.drift")
            call do_check("survival", DRIFT_DC, can_reroll=False)
            if _return["result"] == "success":
                "大多数只是外面晒白了，掰开里头还是湿的。你一截一截敲过去，挑出两根敲着发脆的。海里泡过的木头盐重，烧起来噼啪响，不过能烧。"
                $ gain_item("wood")
            else:
                "你挑了根看着最白的，一掰，里头湿漉漉的，能拧出水来。剩下的也差不多。这种烧不着。"
            jump dock_menu

        "在码头边坐一会儿":
            "海风吹过来，带着一股鱼腥味。你小时候最讨厌这个味道，现在倒觉得挺好闻。"
            jump dock_menu

# 缺牙水手：爱吹牛（螃蟹的传闻从他这儿来；骰子疑云的本人, 骨架三）。
# 下午先在码头的船上, 问过他手气以后去了广场（sailor.left）；两边都调用这里, 说完回到调用的地方

# 码头边玩的孩子们
# 2026-12-06 回填（文档「第一章下午：待润色汇总」十二，2026-11-26 起草, 作者改过一部分）：
#   看他们玩 → 问骰子哪来的 / 自己掷几把（回回是六）→ 要过来（直接要, 或者威吓）→ 拿到手才能仔细看（调查；市井【已知】）
#   威吓过（成败都算）孩子们就不理你了：吊坠问不到, 礁石只能靠看脚印找；钓鱼时也不过来
#   讲故事和骰子无关, 只是陪孩子玩一会儿, 按游历讲
label dock_kids_enter:
    if "kids.scared" in visited:
        # 待润色：
        "孩子们一看见你，就抱着骰子躲到了网堆后面。"
        jump dock_menu

label dock_kids:
    $ tag_weigh = check_tag("investigation", 12)
    $ tag_scare = check_tag("intimidation", 10)
    $ tag_tale = check_tag("performance", 10)
    menu:
        # “问问孩子们，鱼王常在哪儿”删了（作者 2026-11-28：太刻意）。钓点还有渔夫、埃尔多、小时候的记忆、看海鸥、自己判断

        # 找礁石的两条路之一（作者 2026-11-23：问孩子们, 或者钓鱼处看脚印）
        "问问孩子们，有没有见过一个白金吊坠" if pendant_hunt() and "pendant.ask.kids" not in visited:
            $ visited.add("pendant.ask.kids")
            $ visited.add("pendant.lead_reef")
            # ---- 改稿（09），旧稿注释在下面 ----
            # [改稿前] "“白金的？没见过。”一个孩子想了想，“不过刚才有个大人一样的小孩，光着脚往礁石那边去了，还冲我们挤眼睛！”"
            "一个孩子拽了拽你的袖子，往海边一指：“喏，你看那块大礁石后头露出来的，是不是刚才那个光脚大叔的包？”"
            # 热点：礁石在钓鱼处那头（2026-12-01）
            $ revealed.add("village_fishing")
            $ hot("village_fishing")
            $ smallguy_note("kids")
            jump dock_kids

        # 骰子疑云第一步：只是觉得怪（作者 2026-11-23：骰子线太快, 多拆几步）
        "凑过去看看孩子们在玩什么" if "dice.kids.seen" not in visited:
            $ visited.add("dice.kids.seen")
            # [改稿前] "“又是六！”一个孩子把骰子往地上一拍，“这颗骰子坏了，回回都是六！”"
            # [改稿前] "“缺牙叔叔给的，说是幸运骰子。”"
            # 待润色（描写那段作者改过）：
            "三四个孩子蹲成一圈，木板上拿炭画了一溜歪歪扭扭的格子。掷几点就往前挪几格，谁先挪到头谁赢。"
            "“又是六！”一个孩子把骰子往地上一拍。“是你手气好！”另一个孩子不服气，“我刚才也掷了个六！”“你那是第三把才掷出来的！他是回回都六！”“破骰子，这骰子是坏的，大家投的都一样，一点意思没有！”"
            jump dock_kids

        # 待润色（作者改过回答）：
        "“这骰子哪儿来的，小孩子可不准玩这个！”" if "dice.kids.seen" in visited and "dice.kids.origin" not in visited:
            $ visited.add("dice.kids.origin")
            "“你管我们做什么，这是缺牙叔叔给的，跟你没关系！”拿骰子的孩子把它举得高高的，“他说他今天开心，就给我玩了！”"
            jump dock_kids

        # 自己掷：玩家亲手掷出来的, 不是听孩子说。待润色：
        "“带我一个？”" if "dice.kids.seen" in visited and "dice.kids.played" not in visited:
            $ visited.add("dice.kids.played")
            "孩子们上下打量你。“大人也玩？”“那你得从最后一格开始！”"
            "你接过骰子，随手一扔。六。再扔一把。六。"
            "你换了只手，特意轻轻一搓。骰子在木板上滚了两圈，晃了晃，还是六面朝上。{think}怪了。{/think}"
            "孩子们炸了锅：“看吧！看吧！它就是坏了！”“不对，是他手气也好！”"
            jump dock_kids

        # 掷过以后才能要（作者已定：不用换, 孩子自己都说是坏骰子）。待润色：
        "“既然坏了，给我吧？”" if "dice.kids.played" in visited and "dice.kids.got" not in visited:
            $ visited.add("dice.kids.got")
            "“拿去拿去！”拿骰子的孩子把它往你手里一塞，“回回都六，一点都不好玩。”另一个孩子从兜里摸出一颗磨得圆乎乎的旧骰子：“用我的！”"
            jump dock_kids

        # 威吓（作者已定：留着, 成败都有回响）。待润色：
        "“拿来。” [tag_scare]" if "dice.kids.played" in visited and "dice.kids.got" not in visited:
            $ visited.add("kids.scared")
            call do_check("intimidation", 10, can_reroll=False)
            if _return["result"] == "success":
                $ visited.add("dice.kids.got")
                "拿骰子的孩子嘴一瘪，把骰子往你手里一拍，“哇”的一声哭着跑了。剩下几个孩子瞪着你，谁也不说话。"
                "没过多久，码头那头传来一个女人的大嗓门：“谁欺负我家娃了？！”"
            else:
                "孩子们一点也不怕你：“略略略！”抓起骰子，一溜烟跑到码头另一头去了。"
            jump dock_menu

        # 市井：码头卖过唱, 这种骰子见多了（作者 2026-12-06：市井有【已知】）。
        # 灌铅只是让它偏：灌得狠的, 在木板上十回有八九回是六（孩子说“回回都六”是夸张）。【Claude 补的, 待润色】
        "{color=#e8c170}【已知】{/color}捏住骰子的两个对角，在指尖上转一转" if origin == "street" and "dice.kids.got" in visited and "dice.kids.checked" not in visited:
            $ visited.add("dice.kids.checked")
            $ visited.add("dice.ev.kids")
            "骰子转得歪歪扭扭，一停下来，六点就慢悠悠地翻到了上面。再转一次，还是六。{think}码头上卖唱那几年，这种骰子你见得多了。{/think}"
            "你凑近了看。六点对面那一面，有个针眼大的小孔，拿蜡封上了。这颗骰子灌了铅，还灌得不轻。在硬木板上扔，十回能有八九回是六。"
            jump dock_kids

        # 拿到手才能仔细看（取代原来的“借来看看”；“修好了吗？”接不上了, 去掉）
        # [改稿前] "跟孩子们借那颗骰子看看 [tag_weigh]" if "dice.kids.seen" in visited and "dice.kids.checked" not in visited:
        "仔细看看这颗骰子 [tag_weigh]" if "dice.kids.got" in visited and "dice.kids.checked" not in visited:
            $ visited.add("dice.kids.checked")
            call check_hint
            call do_check("investigation", 12, can_reroll=False)
            if _return["result"] == "success":
                $ visited.add("dice.ev.kids")
                # [改稿前] "你把骰子放在指尖上掂了掂。一头沉，一头轻。六点对面那一面，有个针眼大的小孔，拿蜡封上了。这颗骰子灌了铅。孩子们眼巴巴地看着你：“修好了吗？”"
                "你把骰子放在指尖上掂了掂。一头沉，一头轻。六点对面那一面，有个针眼大的小孔，拿蜡封上了。这颗骰子灌了铅。"
            else:
                "你翻来覆去看了半天，也没看出什么毛病。"
            if "kids.scared" in visited:
                jump dock_menu
            jump dock_kids

        # 讲故事（作者已定：和骰子无关, 不给情报, 按游历讲）。四个故事作者改过山野那段, 其余待润色
        "给孩子们讲个外头的故事 [tag_tale]" if "dice.kids.seen" in visited and "dock.kids.tale" not in visited:
            $ visited.add("dock.kids.tale")
            call do_check("performance", 10, can_reroll=False)
            $ tale_ok = _return["result"] == "success"
            if origin == "pilgrim":
                "你讲了跟着朝圣者翻山的事：山顶上有座小祭坛，一帮人围着一盏灯坐了一整夜，谁也不说话。“然后呢？”“然后天就亮了。”“……就这？”“就这。来来来，让你们试试一整夜不说话。”孩子们一个个闭上了嘴，撑了不到三口气，笑成了一团。"
            elif origin == "scribe":
                "你讲了一本旧书里的故事：从前有个国王，把自己的影子卖给了商人，从此大太阳底下站着，地上什么也没有。“那他晚上就不怕黑了！”最小的那个孩子说。书里没写这个，你想了想，觉得她说得对。"
            elif origin == "wilds":
                "你讲了一个人在山里过夜：半夜一头熊在你的篷子外头转了三圈。然后被一个带着奇怪头套的猎户救了，他一下射出了三箭，直接将熊钉在了树上，就是不太爱说话。“要是我们，肯定走上去把他头套薅掉。”“哈哈哈，就是就是，伊斯平叔叔肯定是吓坏了。”"
            else:
                "你讲了在码头卖唱：有个醉鬼非要跟你比嗓门，两个人一个比一个嚎，把一船的人都吵醒了。船长提着裤子冲出来，把你俩一起扔进了水里。“谁赢了？”“当然是他，他咕嘟咕嘟的还在水下唱呢。”"
            if tale_ok:
                "孩子们缠着你：“再讲一个！再讲一个！”"
            else:
                "讲到一半，一只海鸥落在码头边上。孩子们“哗”地一下全追海鸥去了。"
            jump dock_kids

        # 待润色：
        "“你们怎么不去广场看搭台？”" if "dock.kids.why" not in visited:
            $ visited.add("dock.kids.why")
            "“大人们嫌我们碍事！”一个孩子愤愤地说，“晚上才让去。”"
            jump dock_kids

        "回去":
            jump dock_menu

label dock_sailor:
    menu:
        # 寒暄（2026-12-06 回填, 文档十二, 2026-11-26 起草）。待润色：
        "“叔，您这门牙还不补？”" if "sailor.c.tooth" not in visited:
            $ visited.add("sailor.c.tooth")
            "“补它干啥？”他嘬着牙缝吹了声口哨，果然漏风，“吹起来带响，多好。”"
            jump dock_sailor

        "“今年鱼打得怎么样？”" if "sailor.c.fish" not in visited:
            $ visited.add("sailor.c.fish")
            "“鱼嘛，就那样。”他往网兜里甩了把铅坠，嘿嘿一笑，“不过叔今天手气好得很。”"
            jump dock_sailor

        "“晚上骰子桌，您还坐庄？”" if "sailor.c.table" not in visited:
            $ visited.add("sailor.c.table")
            "“那当然！你来不来？叔今年手气旺，你可别输哭了。”"
            jump dock_sailor

        # 他拿螃蟹的事岔开话题（作者 2026-11-26）：心虚的是赢了大婶家的修船钱、全村都在骂他, 不是知道骰子有问题（他自己也当它是幸运骰子）。
        # 螃蟹是真的, 他没撒谎, 只是转移话题。洞悉被动（暗骰, 难度 10, 作者已定）过了, 看出他在岔开, 不用先听大婶抱怨也能追问手气
        # 没过：只听到螃蟹；听大婶抱怨过的, 照样能追问（Claude 建议, 作者没反对）
        "“看您乐的，什么好事？”" if "rumor.crab.sailor" not in visited:
            $ visited.add("rumor.crab.sailor")
            $ visited.add("rumor.crab")
            "他嘴张了张，眼神往广场那边飘了一下，立马压低嗓门：“嗨，能有什么事。跟你讲个稀奇的——前两天半夜，就在这码头边上，两只这么大的螃蟹干架！赢的那只，肚子里长着宝石！”"
            "旁边有人笑骂：“又开始胡扯了。”"
            $ sailor_dodge_ok = passive_check("insight", SAILOR_INSIGHT_DC)
            $ ptag = passive_tag("insight", sailor_dodge_ok)
            if sailor_dodge_ok:
                $ visited.add("sailor.dodge")
                "[ptag]{think}满嘴跑火车，多半跟广场那边脱不了干系。{/think}"
            else:
                "[ptag]"
            jump dock_sailor

        # 第三步：他吹自己手气, 不给看骰子, 然后去广场占桌子（船空了, 才能翻）
        # 2026-12-06：洞悉看出他在岔开（sailor.dodge）, 不用先听大婶抱怨也能问
        "“听说您今天手气壮，赢谁的钱了？”" if "rumor.dice" in visited and "dock.sailor.dice" not in visited:
            $ visited.add("dock.sailor.dice")
            call dice_sailor
            if "sailor.left" in visited and current_node == "village_dock":
                return
            jump dock_sailor

        "“别扯螃蟹了，您刚才往广场瞟什么呢？”" if "rumor.dice" not in visited and "sailor.dodge" in visited and "dock.sailor.dice" not in visited:
            $ visited.add("dock.sailor.dice")
            call dice_sailor
            if "sailor.left" in visited and current_node == "village_dock":
                return
            jump dock_sailor

        # 吊坠的线：他见过小个子（不再指去礁石：礁石只有孩子们和脚印两条路, 作者 2026-11-23）
        "“你见没见过一个光脚的小个子？”" if heard_smallguy() and "pendant.ask.sailor" not in visited:
            $ visited.add("pendant.ask.sailor")
            $ visited.add("dice.ev.brag")
            "“见过啊！我拿个故事，跟他换了颗幸运骰子。”他拍了拍胸口衣袋，没往外掏，“人往码头那头去了。”"
            $ add_note("lost_pendant", "sailor")
            jump dock_sailor

        # 最后一步：至少两样证据才能私下摊牌（作者 2026-11-23：原来一样就够, 太快）
        "“你那颗骰子，灌了铅吧。”（私下摊牌）" if dice_evidence() >= 2 and dice_rigged():
            call dice_private
            jump dock_sailor

        "“回头再聊。”":
            return

# ---------- 码头钓鱼处 ----------
label fishing_enter:
    call day_arrive
    # 第一次来：钓鱼大赛的最后一刻（作者 2026-11-23：来到码头能看到钓鱼大赛）
    if "dock.contest" not in visited:
        $ visited.add("dock.contest")
        $ visited.add("rumor.fishking")
        "码头这头挤满了人。渔夫们在木板边坐成一排，竿子齐刷刷伸向海面。村长站在一只倒扣的木桶上，怀里抱着一根黑亮的鱼竿，扯着嗓子喊：“太阳过了桅杆顶就收竿！”{think}钓鱼大赛。每年节庆下午都在这儿比，谁钓上鱼王，那根竿就归谁。小时候你也报过一回名，最后拉上来一只螃蟹。{/think}"
        $ music_pause()
        "话音没落，一个大胡子渔夫的竿子猛地弯成了一张弓。码头上一下子静了。"
        "“啪。”线断了。大胡子把空竿往木板上一摔：“妈的，又是它！又是那条鱼王！”"
        $ music_unpause()
        "四周哄的一声笑开。村长清了清嗓子，把鱼竿往布里卷：“今年……还是没人钓上来。”{think}鱼王，村里谁也钓不上来的那条大鱼。小时候你和贝克林偷划渔船出去找过它，船差点翻在浪里，回来各挨了一顿好打。{/think}"
        "有人倒提着空鱼篓起身往回走，也有几个人屁股没动，依旧死盯着水面。"
        "“都数完了？还坐着干什么？”"
        "边上的渔夫冲你竖起一根手指贴在嘴边。村长只好压低声音：“比条数的散了。比个头的那位还在底下。天黑前谁把它拉上来，这竿还是归谁。”"
    else:
        "几个渔夫还守在码头边上，竿子一动不动地伸向海面。"
    "再往外头，是一片黑沉沉的礁石，一直伸进浪里。"

label fishing_menu:
    menu:
        "你要做什么？"

        # 按人和地方分组（作者 2026-11-23）：渔夫们在 fishing_fishers, 礁石在 fishing_reef
        "跟渔夫们聊聊":
            jump fishing_fishers

        "看看外头的礁石":
            jump fishing_reef

        "在码头边坐一会儿":
            "渔夫们的竿子一动不动。偶尔有人打个哈欠，浮漂在浪里一晃一晃。"
            jump fishing_menu

# 钓鱼处的渔夫们（村长也在这儿）
label fishing_fishers:
    menu:
        "“大叔，切了几回线了？”" if "dock.fisher" not in visited:
            $ visited.add("dock.fisher")
            "“第三回了！”他心疼地捋着断了的线，“那狗东西精得很，一咬钩就往北边礁石那片拖，一拖一个准。”"
            "“三回？”旁边有人嗤了一声，“我今年一回没碰着，你还嫌少。”"
            "“碰着顶屁用，拽不上来照样白搭。”大胡子把断线往地上一摔，“你上回连浮漂都没动过，少说风凉话。”"
            $ visited.add("fish.tip.drag")
            jump fishing_fishers

        # 作者 2026-12-06：小孩是从这一问里顺口带出来的（伊斯平问的，正好是那小孩上午问过的）。
        "“鱼王到底长什么样？”" if "dock.fisher" in visited and "dock.fisher.look" not in visited:
            $ visited.add("dock.fisher.look")
            "“谁看清过？”大胡子比画了一下，两只胳膊越张越开，“就露过一回背，黑的，跟块礁石似的。”“你上回说的可没这么大。”“那是上回！”"
            "旁边一个渔夫忽然插了句嘴：“今早也有个小孩打听这事。蹲在那块礁石上，我原以为是谁家娃来看热闹的，结果追着问了个底朝天——多沉、多长、爱往哪片水里钻，问得比村长还细。”"
            "“谁家的孩子？”“没见过。光着脚。”"
            $ smallguy_note("fishers")
            jump fishing_fishers

        # 钓鱼的诀窍（作者 2026-12-06：玩家不知道什么情况选什么）。口诀对着 sidequests.rpy 的 FISH_TABLE：
        # 冲、跳 → 放线；沉、装死 → 稳住；歇气 → 收线。
        "“那要怎么才能把它拽上来？”" if "dock.fisher" in visited and "fish.tip.how" not in visited:
            $ visited.add("fish.tip.how")
            "“别跟它硬拔，得磨。”大胡子把断线往线轴上缠，“它往礁石底下钻，你千万别死拽，得放线。要是一头扎下去不动弹，那是装死，你稳着竿别乱拉，等它自己憋不住。”"
            "旁边有人补了一句：“最怕它突然蹿出水面——那一下必须赶紧松手，不然线准崩。”"
            "大胡子瞪他一眼：“我正要说呢。等它折腾累了歇口气，那会儿才轮到你往回收。这么来回磨，磨到它翻白。”"
            "“说得轻巧，”旁边的渔夫笑他，“那你怎么切了三回线？”“……它冲得太快，我没来得及放！”"
            jump fishing_fishers

        "“那根鱼竿，就没人拿下来过？”" if "dock.rod" not in visited:
            $ visited.add("dock.rod")
            "村长把鱼竿裹进布里：“这竿只归钓上鱼王的人。这么些年，一直在我家墙上落灰。”"
            "他冲你笑了笑：“你是来晚了，比赛刚散场。不过今儿谁也没把那东西拉上来——按老规矩，太阳落山前都还算数。”"
            "旁边的渔夫们齐齐哀嚎：“村长，这话听着可不怎么安慰人啊。”"
            jump fishing_fishers

        "“这两年鱼贩子还拿陈鱼充新鲜的？”" if "fish.tip.pick" not in visited:
            $ visited.add("fish.tip.pick")
            "“看眼睛，看鳃。”渔夫头也不抬，“眼珠子发浑的、鳃发黑的，都是死了好几天的。”"
            jump fishing_fishers

        # 钓鱼王（骨架四, sidequests.rpy）。作者已定：很花时间, 开始前提示, 钓完天就黑了
        "“我能试试吗？”":
            "渔夫把一根旧竿子塞给你：“行啊。不过它可不好等，我们从天亮蹲到现在，也就碰上它这一回。你真要钓，大半个下午都得耗在这儿。”"
            "{size=-6}{color=#9a8f7e}（钓鱼王要花上整个下午，钓完天就黑了。）{/color}{/size}"
            if pendant_missing():
                "{think}吊坠还没找回来呢。{/think}"
            menu:
                "现在就去":
                    jump fish_start
                "先去办别的事":
                    pass
            jump fishing_fishers

        "回去":
            jump fishing_menu

# 礁石：第一次先远远望一眼（作者 2026-11-23：先给个描述, 好像有人）。待润色：
label fishing_reef:
    if "reef.looked" not in visited:
        $ visited.add("reef.looked")
        "礁石一块叠着一块，浪拍上去，碎成一滩白沫。小时候你和贝克林常在退潮时来这儿捡海螺。"
        "最外头那块大礁石背面，好像藏着什么。一小团影子，蹲在阴影里，一动不动。"
        if heard_smallguy():
            "……会是那个光脚的小个子？"
    $ tag_track = check_tag("survival", 10)
    menu:
        # 看脚印（求生）：看出来了往笔记里追加一条。没看出来也能直接去礁石后面（2026-12-07）
        "低头看看码头木板上的脚印 [tag_track]" if pendant_hunt() and "pendant.lead_reef" not in visited and "reef.tracks" not in visited:
            $ visited.add("reef.tracks")
            call check_hint
            call do_check("survival", 10, can_reroll=False)
            if _return["result"] == "success":
                $ visited.add("pendant.lead_reef")
                "木板上全是渔夫们的大鞋印，鞋底沾着鱼鳞。夹在里头的，有一串小小的光脚印，脚趾分得很开，还湿漉漉的，一路通向礁石那边。"
                $ add_note("lost_pendant", "tracks")
            else:
                "脚印叠着脚印，踩得乱七八糟，你什么也看不出来。"
            jump fishing_reef

        # 2026-12-07 作者：礁石后面的影子看得见, 不用先认出脚印也能直接过去（脚印只是多一条笔记）。旧写法注释在下面
        # [改稿前] "去礁石后面看看" if pendant_hunt() and "pendant.lead_reef" in visited:
        "去礁石后面看看" if pendant_hunt():
            jump eldo_reef

        "去礁石那边找埃尔多" if eldo_friendly():
            "埃尔多还盘腿坐在那块礁石上，冲你挥了挥本子。"
            jump eldo_chat

        "再望一会儿":
            if "pendant.back" in visited:
                "浪一下一下拍在礁石上。"
            else:
                "那团影子还在，一动不动。"
            jump fishing_reef

        "回去":
            jump fishing_menu

# ---------- 找到埃尔多 ----------
# 货郎埃尔多：半身人（候选）, 原型是作者跑团的坎德人游骑兵（作者已定）。他不觉得自己在偷：地上的东西谁捡到归谁；
# 捡了先问一圈, 没人要就归他；失主找上门、让他相信是你掉的, 他也不强占（作者 2026-11-23）
# 每一种做法都能拿回来, 只是回响不同（作者已定）
label eldo_reef:
    nvl clear
    "你踩着湿滑的石头，绕到礁石后面。"
    if "reef.seen" not in visited:
        $ visited.add("reef.seen")
        "{think}小时候你和贝克林常在这片礁石上捡海螺。家里窗台上那排海螺壳，基本也是从这里捡的。{/think}"
    call check_hint
    $ tag_sneak = check_tag("stealth", 12)
    menu:
        "先躲在石头后面看一眼 [tag_sneak]":
            call do_check("stealth", 12, can_reroll=False)
            if _return["result"] == "success":
                $ visited.add("eldo.peeked")
                "一个小个子盘腿坐在礁石背面，脚边摊着一堆零碎：花贝壳、半截蜡烛、一只没盖的旧铁盒——还有你的白金吊坠。他正伏在膝头往小本子上写字。你伸长脖子瞄了一眼，纸上写着：“白金吊坠：？”"
            else:
                "你刚探出头，他就抬起了头。"

        "直接走过去":
            pass

        # 作者 2026-11-23：除了走过去和隐匿, 还能先不过去
        "先不过去":
            "你退了回来。"
            jump fishing_menu

    # 作者 2026-11-23：他先打招呼, 你说吊坠是你的, 他才知道
    "他抬起眼，看你站在石头边，也没起身的意思：“来捡贝壳的？这片我刚扫过一遍，没剩什么好东西了，你换块石头吧。”"
    # 亲眼看见他：心声认出半身人（没听过的话, 在这里补上）
    call pendant_halfling

# ---- 改稿（10、11），旧稿注释在下面 ----
# [改稿前] label eldo_greet:
    # [改稿前] menu:
        # [改稿前] "“你是谁？我在村里没见过你。”" if "eldo.g.who" not in visited:
            # [改稿前] $ visited.add("eldo.g.who")
            # [改稿前] "“路过的。”他咧嘴一笑，“你呢，我也没见过你？总不会真是来捡贝壳的吧？”"
            # [改稿前] jump eldo_greet

        # [改稿前] "（指着他面前那堆零碎）“这些都是你捡的？”" if "eldo.g.junk" not in visited:
            # [改稿前] $ visited.add("eldo.g.junk")
            # [改稿前] "“今天的收成。”他得意地一样样点过去，“贝壳，半截蜡烛，没盖的铁盒……”他把你的吊坠拎起来晃了晃：“还有这个，最好的一样。”"
            # [改稿前] jump eldo_greet

        # [改稿前] # 说吊坠是你的：五种语气单开一页（作者 2026-11-28）
        # [改稿前] "（说吊坠是你的）":
            # [改稿前] jump eldo_claim

        # [改稿前] "揪着他去民兵空地":
            # [改稿前] jump eldo_militia


# [改稿前] # 说吊坠是你的：五种语气选一种, 从客气排到冲, 选项前标着情绪（作者 2026-11-28, 参考 RD 第一次见面选态度）。
# [改稿前] # 他一直在找失主, 你一说是你的他就还；语气只决定他怎么还、对你的第一印象（eldo_mood）。反应是 Claude 的草稿, 待润色
# [改稿前] # 情绪标在选项前面, 灰色（和【已知】一样是选项前的小标签）
# [改稿前] label eldo_claim:
    # [改稿前] nvl clear
    # [改稿前] menu:
        # [改稿前] "{color=#9a8f7e}（和气）{/color}“这位朋友，你手里那个吊坠是我的。”":
            # [改稿前] $ eldo_mood = "kind"
            # [改稿前] "他眼睛一亮：“我想你就是这个漂亮吊坠的主人了！”说着就把吊坠放进你手心。"
        # [改稿前] "{color=#9a8f7e}（打趣）{/color}“看来你今天收成不错。不过最好的那一样，是我的。”":
            # [改稿前] $ eldo_mood = "joke"
            # [改稿前] "他一拍大腿乐了：“说得好！冲这句，还你。”说着就把吊坠放进你手心。"
        # [改稿前] "{color=#9a8f7e}（交换）{/color}“考虑一下罢朋友，我是那个吊坠的主人，同时我还有很多故事。”":
            # [改稿前] $ eldo_mood = "trade"
            # [改稿前] "他眼睛一下子亮了，把本子往膝盖上一摊：“故事？那我可就不客气了。”说着把吊坠搁进你手心。"
        # [改稿前] "{color=#9a8f7e}（着急）{/color}“那是我的吊坠！能还给我吗？我求你了，这对我真的很重要。”":
            # [改稿前] $ eldo_mood = "anxious"
            # [改稿前] "他一愣，马上递了过来：“看来这东西对你很要紧。”"

        # [改稿前] # 生气：骂他, 或者不说话手按剑柄（原“手按剑柄”并进这一档, 作者 2026-11-28）。他放下吊坠就走
        # [改稿前] # 偷看到他本子上那行字的话换一句（作者标了“太平静, 待改”）
        # [改稿前] "{color=#9a8f7e}（生气）{/color}“你本子上写的那个，是我的。”" if "eldo.peeked" in visited:
            # [改稿前] jump eldo_scared
        # [改稿前] "{color=#9a8f7e}（生气）{/color}“臭矮子，你这个畜生短人拿了老子的吊坠。”" if "eldo.peeked" not in visited:
            # [改稿前] jump eldo_scared
        # [改稿前] "{color=#9a8f7e}（生气）{/color}把手按在剑柄上，一句话也不说":
            # [改稿前] "你把手按在剑柄上，一句话也没说。"
            # [改稿前] jump eldo_scared

    # [改稿前] $ visited.add("eldo.claimed")
    # [改稿前] $ pendant_back()
    # [改稿前] "“白金的，这可是个值钱的老东西。……你戴了很多年吧？”他翻开本子，舔了舔笔尖：“东西还你了。它什么来历，能说说吗？我一向难以抗拒这种故事。”"
    # [改稿前] # 交换：你自己开的价, 直接讲来历（作者 2026-11-28）。讲砸了就用讲砸的通用那句（作者 2026-11-28 定）
    # [改稿前] if eldo_mood == "trade":
        # [改稿前] call eldo_story
        # [改稿前] jump eldo_return


# 10：指认吊坠的几种说法放在同一层（问题表改稿预览）；看清吊坠以后才出现。强硬线先给一句普通质问
label eldo_greet:
    $ eldo_seen = "eldo.peeked" in visited or "eldo.g.junk" in visited
    # 2026-12-06 作者：指认吊坠那几句前面加语气框（systems/checks.rpy 的 mood_tag）
    $ m_kind, m_joke, m_anxious, m_trade, m_stern = [mood_tag(m) for m in ("kind", "joke", "anxious", "trade", "stern")]
    menu:
        "“你是谁？我在村里没见过你。”" if "eldo.g.who" not in visited:
            $ visited.add("eldo.g.who")
            "“路过的。”他往后一仰，拿笔尾点了点下巴，“你呢，我问了一下午也没见着你。总不会真是大老远跑来捡贝壳的吧？”"
            jump eldo_greet

        "看看他本子旁边那堆东西" if "eldo.g.junk" not in visited:
            $ visited.add("eldo.g.junk")
            "“今儿的收成。”他一点不见外，拿笔尖一样样点过去，“贝壳、半截蜡烛、没盖的铁盒……”最后拎起你的吊坠，在太阳底下晃了晃，“还有这个，成色最好的一件。”"
            jump eldo_greet

        "[m_kind] 指着吊坠：“这是我的。”" if eldo_seen:
            $ eldo_mood = "kind"
            "“我问半天了，可算找对人了。”他把吊坠放进你手里。"
        "[m_joke] 笑他：“贝壳你留着。最值钱的那件得还我。”" if eldo_seen:
            $ eldo_mood = "joke"
            "“行，那我先记一笔再还。”他在本子上飞快划拉了两下，才把吊坠递过来。"
        "[m_anxious] 伸出手：“快给我，我找了一下午。”" if eldo_seen:
            $ eldo_mood = "anxious"
            "他立刻递了过来。你重新把吊坠挂好。"
        "[m_trade] 用一个故事开价：“考虑一下罢朋友，我是那个吊坠的主人，同时我还有很多故事。”" if eldo_seen:
            $ eldo_mood = "trade"
            "他眼睛一下子亮了，把本子往膝盖上一摊：“故事？那我可就不客气了。”说着把吊坠搁进你手心。"
        "[m_stern] “东西放下。你从哪儿拿的？”" if eldo_seen:
            $ m_calm, m_angry = mood_tag("calm"), mood_tag("angry")
            menu:
                "[m_calm] 听他解释":
                    # 待润色（问题表没写他怎么解释, Claude 补的）
                    $ eldo_mood = "stern"
                    "“地上捡的。”他一点不虚，随手把吊坠抛给你，“我满村子问了一圈，没人认，本来都要归我了。既是你的，还你就是。”"
                "[m_angry] 按住剑柄":
                    "你把手按在剑柄上，一句话也没说。"
                    jump eldo_scared

        "叫民兵来评理":
            jump eldo_militia

    $ visited.add("eldo.claimed")
    $ pendant_back()
    # 11：东西已经还了, 他想问的是来历
    "他又把本子翻回来。“好了。现在能问一句了吧？这上头怎么偏偏空了一块？”"
    # 交换：你自己开的价, 直接讲来历（作者 2026-11-28）。讲砸了就用讲砸的通用那句（作者 2026-11-28 定）
    if eldo_mood == "trade":
        call eldo_story
        jump eldo_return

label eldo_deal:
    # 着急：他看出这东西对你要紧, 更想听来历（讲来历的表演检定优势, 作者 2026-11-28 候选）
    $ tag_story = check_tag("performance", 12, adv=(eldo_mood == "anxious"))
    menu:
        "讲讲它的来历 [tag_story]":
            call eldo_story
        # ---- 改稿（11），旧稿注释在下面 ----
        # [改稿前] "{color=#e8c170}【已知】{/color}“按你们的规矩，用故事进行交换。那我就讲给你听。”" if "pendant.halfling" in visited:
            # [改稿前] # 听过半身人的规矩：不用检定, 他当你是行家（原“按半身人的规矩”那条）
            # [改稿前] $ visited.add("eldo.rule")
            # [改稿前] $ visited.add("eldo.story.good")
            # [改稿前] "他愣了一下，咧嘴笑了：“行家啊！”"
        "{color=#e8c170}【已知】{/color}“你替我找失主，我给你讲它怎么来的。笔拿好了？”" if "pendant.halfling" in visited:
            # 听过半身人的规矩：不用检定, 他当你是行家（原“按半身人的规矩”那条）
            $ visited.add("eldo.rule")
            $ visited.add("eldo.story.good")
            "“早拿好了。”他把空白那页往膝盖上一摊。"
            "你讲起小时候那个坐在礁石上弹琴的老头，讲金色的小鸟、讲他走的那天把吊坠塞进你手里。他听得眼睛都直了，笔在本子上沙沙地记。"
        "“一两句说不完。要不，我给你留个名字？”":
            jump eldo_name
        "分他一串烤鱼" if has_item("grilled_fish"):
            $ lose_item("grilled_fish")
            $ visited.add("eldo.fish")
            "他闻了闻：“广场大婶摊上的吧？我刚吃过两串。她说晚上要在广场上摆摊，给走过去的人都塞了一串。”嘴上这么说，手已经接过去了。"
        # ---- 改稿（11），旧稿注释在下面 ----
        # [改稿前] "“下回吧。”":
            # [改稿前] "“那这页先给你留着。”他在页角折了一道。"
        "“下回吧。”":
            "“成。”他折起那一页，“这地方我先给你留着。”"

    jump eldo_return

# 讲故事：表演检定。失败他也照样记, 只是嫌你讲得干巴巴（作者已定）。下午和天黑都用它
label eldo_story:
    call do_check("performance", 12, can_reroll=False, adv=(eldo_mood == "anxious"))
    if _return["result"] == "success":
        $ visited.add("eldo.story.good")
        "你讲起小时候那个坐在礁石上弹琴的老头，讲金色的小鸟、讲他走的那天把吊坠塞进你手里。他听得眼睛都直了，笔在本子上沙沙地记。"
    else:
        "你干巴巴地讲完了。他合上本子，撇撇嘴：“就这？你讲故事跟报账似的。”"
    return

# 写名字（原“拿东西换”的结尾, 作者已定的打字输入）。现在是你自己愿意留个名字
label eldo_name:
    "他把本子翻到新的一页，推到你面前。“那就写个名字罢。我感觉这个名字，以后会很值钱。”"
    # 打字的提示只说一次（切磋的垃圾话可能已经说过）
    if "hint.typing" not in visited:
        $ visited.add("hint.typing")
        "{size=-6}{color=#9a8f7e}（用键盘打字，写好了点“写”。）{/color}{/size}"
    call screen spell_input("你要在他的本子上写下什么名字？", ok_text="写")
    $ eldo_name = normalize(_return) if isinstance(_return, str) else ""
    $ visited.add("eldo.trade")
    if not eldo_name:
        $ eldo_name = "唱歌的那个"
        "“写都不写？那我替你写：‘唱歌的那个’。”"
    elif eldo_name == "伊斯平":
        "“伊斯平。好，记下了。”"
    else:
        $ visited.add("eldo.fake_name")
        # 玩家打的字里可能有 [ 或 {, 要转义（照 inner_q_who）
        $ eldo_name_safe = eldo_name.replace("[", "[[").replace("{", "{{")
        "“[eldo_name_safe]……行，记下了。”他看了你一眼，没多问。"
    jump eldo_return

# 拿回吊坠以后坐下来聊（他也是别的线的线索, 作者已定）
label eldo_return:
    "“我叫埃尔多。”他把地上的零碎一件件往包里塞，“你这人有意思。坐会儿？”"
    "你在他旁边找了块平一点的石头坐下。他翻开本子，舔了舔笔尖，好像随时准备记点什么。"

# 和埃尔多聊（作者 2026-11-23：不为线索开选项, 伊斯平问自己好奇的事, 线索在回答里）。
# 话头：先问一句, 他答完只出这一句的追问和“说点别的吧”；没问完的话头留在总菜单。聊过两个话头, 他反问你一次
label eldo_chat:
    if eldo_topics >= 2 and "eldo.askedback" not in visited:
        jump eldo_askback
    menu:
        "“你是从哪儿来的？”" if "eldo.c.home" not in visited:
            $ visited.add("eldo.c.home")
            $ eldo_topics += 1
            "“很远。”他比画了两下，干脆一摊手，“反正挺远。”"
            # 作者 2026-11-23 改：
            "“我们那儿的人都恋家。但是我不一样，我喜欢故事，所以我天生就比其他人高一点，走得更远一点。”"
            jump eldo_home

        "“你怎么跑到我们这种小地方来了？”" if "eldo.c.why" not in visited:
            $ visited.add("eldo.c.why")
            $ eldo_topics += 1
            "“过节啊。”他说，“一过节人话就多，一高兴什么都肯往外倒。”"
            jump eldo_why

        "“你为什么要拿我的吊坠？”" if "eldo.c.pendant" not in visited:
            $ visited.add("eldo.c.pendant")
            $ eldo_topics += 1
            "“拿？”他瞪圆了眼，“它自己掉地上的。地上的东西，谁捡着算谁的。不过你既然认出来了，我也不至于强占着不放。”"
            jump eldo_pendant

        "“你那本子上都记了些什么？”" if "eldo.c.book" not in visited:
            $ visited.add("eldo.c.book")
            $ visited.add("rumor.dice")
            $ eldo_topics += 1
            "“什么都记。”他拍拍本子，“就说今天吧，码头那个缺门牙的水手，拿个故事跟我换了颗骰子。好骰子，特别喜欢出六。”"
            jump eldo_book

        "“你晚上住哪儿？”" if "eldo.c.sleep" not in visited:
            $ visited.add("eldo.c.sleep")
            $ eldo_topics += 1
            "“昨晚还睡在这儿呢，礁石上，风大。”"
            jump eldo_sleep

        "“你是货郎？都卖些什么？”" if "eldo.c.wares" not in visited:
            $ visited.add("eldo.c.wares")
            $ eldo_topics += 1
            "他把包往前一推：针、线、扣子、半面小镜子，还有几枚哪儿也花不出去的钱。“卖是卖，”他说，“不过我更喜欢换。”"
            jump eldo_chat

        "“你觉得我们村怎么样？”" if "eldo.c.village" not in visited:
            $ visited.add("eldo.c.village")
            $ visited.add("rumor.lute")
            $ eldo_topics += 1
            "“挺好。”他认真想了想，“烤鱼好吃，老人们故事多。就是广场上那个拧琴弦的……”他捂了捂耳朵，“从中午拧到现在，越拧越不对。”"
            # 帮大儿子调好了琴：你接一句（作者 2026-11-28）
            if "lute.tuned" in visited:
                "“那个我已经搞定了。”"
            "“对了，村口大树底下那块石头上刻着个长角的人，那是谁啊？”"
            menu:
                "“听老人讲，是很久以前一个耳朵尖尖的旅人刻的。”" if "altar.carving" in visited:
                    "“精灵啊！”他眼睛一亮，赶紧记了下来。"
                "“不知道。从我记事起它就在那儿。”":
                    "“那我得找个老人问问。”"
            jump eldo_chat

        "“过完节，你去哪儿？”" if "eldo.c.next" not in visited:
            $ visited.add("eldo.c.next")
            $ eldo_topics += 1
            "“往中心城走。那儿人多，故事也多。”"
            $ hear_city("eldo")
            menu:
                "“巧了，我明天也走。”":
                    "“是吗？”他歪着头看你，“那说不定，路上还能碰见。”"
                "说点别的吧。":
                    pass
            jump eldo_chat

        "“晚上广场见。”":
            "“晚上广场见。我要听你唱。”"

    # 第一次聊完才系吊坠（之后从码头再来聊, 不再重复这句）
    if "eldo.chat.left" not in visited:
        $ visited.add("eldo.chat.left")
        "你把吊坠重新系好，塞回衣服底下。"
    jump fishing_menu

label eldo_home:
    menu:
        "“那你多久没回去了？”" if "eldo.c.home.long" not in visited:
            $ visited.add("eldo.c.home.long")
            "“等这本子写满了就回去。”他翻了翻，还剩一大半，“……快了。”"
            jump eldo_home
        "“家里人不惦记你？”" if "eldo.c.home.family" not in visited:
            $ visited.add("eldo.c.home.family")
            "“惦记啊。所以我每到一个地方，就托商队往回捎一个故事。”{think}但愿商队别嫌他字丑。{/think}"
            jump eldo_home
        "说点别的吧。":
            jump eldo_chat

label eldo_why:
    menu:
        "“所以你是来收故事的？”" if "eldo.c.why.story" not in visited:
            $ visited.add("eldo.c.why.story")
            "“收故事，也收东西。”他拍了拍鼓鼓囊囊的包，“不过东西会丢、会坏，还会被失主要回去。”他瞥了你一眼：“故事不会。”"
            jump eldo_why
        "“那你今天收到什么好故事了？”" if "eldo.c.why.fish" not in visited:
            $ visited.add("eldo.c.why.fish")
            $ visited.add("rumor.fishking")
            "“你们村那条鱼王，是真的吗？”他反倒先问你，“刚才比赛我就坐在这儿看。有个大胡子，竿子都拽弯了，最后线断了，骂了半天鱼王。”"
            menu:
                "“真的。我小时候跟贝克林偷划渔船去找过它。”":
                    "“找到了吗？”“船差点翻了。”他乐得直拍大腿，飞快地往本子上记。"
                "“哪有什么鱼王。他们钓不上来，给自己找个台阶。”":
                    "“是吗？”他咧嘴一笑。"
                "“你问这个干嘛？想钓？”":
                    "“我？我连竿子都扛不动。”"
            # 鱼王的一个钓点（骨架四：埃尔多脚下那片礁石）
            $ visited.add("fishking.spot.eldo")
            "“他们都蹲在码头那头钓。”他指了指脚边，“可这底下，有一大片影子，来来回回地游。礁石上还缠着好几截断了的鱼线。”"
            jump eldo_why
        "说点别的吧。":
            jump eldo_chat

label eldo_pendant:
    menu:
        "“那你干嘛到处打听，谁戴着白金链子？”" if ("pendant.ask.auntie" in visited or "pendant.ask.elders" in visited) and "eldo.c.pendant.ask" not in visited:
            $ visited.add("eldo.c.pendant.ask")
            # 作者 2026-11-23：他不是在找失主, 是问一圈, 没人要就归他。待润色：
            "“问一圈呗。”他耸耸肩，“全村问遍了没人认，那不就是我的了？”"
            jump eldo_pendant
        "“要是我一直没找来呢？”" if "eldo.c.pendant.if" not in visited:
            $ visited.add("eldo.c.pendant.if")
            "“那它就归我了呗。”他一点也不心虚，“我问过了嘛。”"
            jump eldo_pendant
        "说点别的吧。":
            jump eldo_chat

label eldo_book:
    menu:
        "“缺牙那家伙拿什么故事跟你换的？”" if "eldo.c.book.crab" not in visited:
            $ visited.add("eldo.c.book.crab")
            $ visited.add("rumor.crab")
            "“两只螃蟹。”他压低了嗓子，学着水手的腔调，“半夜，码头边，两只这么大的螃蟹打架，赢的那只，肚子里有宝石！”他自己先笑了：“喝多了吧。”"
            jump eldo_book
        "“你的骰子，特别喜欢六？”" if "eldo.c.book.dice" not in visited:
            $ visited.add("eldo.c.book.dice")
            "“嗯。它就爱出六，我也没办法。”他眨了眨眼，一脸无辜。"
            jump eldo_book
        "说点别的吧。":
            jump eldo_chat

label eldo_sleep:
    menu:
        "“过节村里管吃管住，你怎么不去？”" if "eldo.c.sleep.why" not in visited:
            $ visited.add("eldo.c.sleep.why")
            $ visited.add("rumor.crab")
            "“屋里太闷。这儿多好，听得见海。”他伸了个懒腰，“就是半夜吵。”“吵什么？”“咔嗒咔嗒的，石缝那边，像有什么东西在打架。”他缩了缩脖子，“我没敢过去看。”"
            jump eldo_sleep
        "说点别的吧。":
            jump eldo_chat

# 他反过来问你一次（聊过两个话头以后）。不碰游历四选一：那在夜聊才选
label eldo_askback:
    $ visited.add("eldo.askedback")
    "“该我问了。”他把笔一转，“你这几年，都去哪儿了？”"
    menu:
        "“到处走，到处唱。”":
            "“唱歌的？”他眼睛一亮，“今晚篝火边上领唱的是你？”"
            "“这两年是渔夫家老大唱。我顶多去给他伴个奏。”"
            "“那我可得占个好位置。”"
        "“这可不是一两句说得完的。”":
            "“那就留着。”他把这一页折了个角，“下回见面，你接着讲。”"
    jump eldo_chat

# 生气（骂他, 或者手按剑柄）：他把吊坠搁下就走（作者 2026-11-28）。
# 回响照原来的“吓唬”：十四、十五节都没有, 礁石后面之后没人；晚上他不在人群里；第二章在市场撞见, 他先溜
label eldo_scared:
    $ visited.add("eldo.scared")
    $ eldo_mood = "angry"
    $ pendant_back()
    "他脸上的笑收得很快。他看了看你按在剑柄上的手，没争辩，只是把吊坠轻轻放回石头上，顺手合上本子，抓起包翻身跳下礁石，很快没了影。"
    jump fishing_menu

# 交给民兵：拿回吊坠, 民兵训他一顿；晚上他不在人群里, 第二章古董商也没听说过你（作者已定）
label eldo_militia:
    $ visited.add("eldo.militia")
    nvl clear
    "你揪着他的后领，一路拎到了民兵空地。"
    call move_to("village_militia")
    "民兵们围上来，七嘴八舌地把他训了一顿。他把吊坠还给你，嘟囔着：“我又没说不还……”"
    $ pendant_back()
    jump militia_menu

# 一直没找到：天黑他自己来广场找你（作者已定）。只剩讲故事、拿东西换、直接要三种。保证唱歌前拿回来
label eldo_dusk:
    $ visited.add("eldo.dusk")
    "一个小个子从人腿中间钻出来，手里拎着你的吊坠。"
    # 2026-11-23：他找到失主就还, 来历和名字是你愿不愿意给（台词作者润色过，2026-11-24）
    "“这个是你的吧？我打听了一下午，总算问到了。”他把吊坠放进你手心。"
    $ pendant_back()
    call pendant_halfling
    "“白金的，老东西。……你戴了很多年吧？”他翻开本子，“能不能冒昧地问下来历？”"
    call check_hint
    $ tag_story = check_tag("performance", 12)
    menu:
        "讲讲它的来历 [tag_story]":
            call eldo_story
        "“一两句说不完。要不，我给你留个名字？”":
            call eldo_dusk_name
        "“要开唱了，下回再说。”":
            "“要开唱了啊，那我可得占个好位置。”"
    "“我叫埃尔多。唱好点，我要记的。”他一转身，又钻回人群里去了。"
    return

# 天黑版的写名字：广场上人多, 说完就走
label eldo_dusk_name:
    "“那就写个名字罢。我感觉这个名字，以后会很值钱。”"
    if "hint.typing" not in visited:
        $ visited.add("hint.typing")
        "{size=-6}{color=#9a8f7e}（用键盘打字，写好了点“写”。）{/color}{/size}"
    call screen spell_input("你要在他的本子上写下什么名字？", ok_text="写")
    $ eldo_name = normalize(_return) if isinstance(_return, str) else ""
    $ visited.add("eldo.trade")
    if not eldo_name:
        $ eldo_name = "唱歌的那个"
        "“写都不写？那我替你写：‘唱歌的那个’。”"
    elif eldo_name == "伊斯平":
        "“伊斯平。好，记下了。”"
    else:
        $ visited.add("eldo.fake_name")
        $ eldo_name_safe = eldo_name.replace("[", "[[").replace("{", "{{")
        "“[eldo_name_safe]……行，记下了。”他看了你一眼，没多问。"
    return

# ---------- 大树下的祭坛 ----------
# 刻像（作者已定）：长着枝角的人形, 看不出是人还是鹿。只给伊斯平的心声, 不问人（作者已定）。“森林之主”第一章不出现
label tree_enter:
    call day_arrive
    if "altar.seen" not in visited:
        $ visited.add("altar.seen")
        "村口那棵大树还在老地方，树冠撑开老大一片荫凉。树底下站着几个村民，往树根前摆了麦穗、晒干的海带和几个大贝壳——年年丰收节都这样。"
        "粗树根之间嵌着一块小石碑，上头刻着个长角的身影，让人摸得溜光发亮。石碑边上，还歪歪扭扭划着几道白印。"
    else:
        "村口那棵大树还是老样子，石碑前的麦穗和贝壳又多了几样。"

label tree_menu:
    menu:
        "你要做什么？"

        "蹲下看看那几道白印" if "altar.marks" not in visited:
            $ visited.add("altar.marks")
            "{think}那是你小时候拿石子划出来的鹿。贝克林当年蹲在边上端详了半天，冒出一句：“你这狗怎么还长角？”你为这句话跟她吵了一路。如今再看一眼……确实有点像狗。{/think}"
            jump tree_menu

        "端详枝角刻像" if "altar.carving" not in visited:
            $ visited.add("altar.carving")
            "石头上刻着个长角的人形，看不清是人还是鹿，刻痕已经让人摸得很浅了。"
            "村里老辈说，早年林子里走出个耳朵尖尖的外乡人，在村口种下这棵树，又顺手刻了这块石头。说是替村子跟林子打个招呼，往后野兽不进村，丰收节好好过，林子记着情分，就会送礼物来。"
            "说完他就往海边走了，再没见着。"
            "{think}这两年在外面见过精灵，你才明白“耳朵尖尖的”说的是谁。{/think}"
            "至于林子送礼物——二十年前丰收节的早上，村里人就是在这棵树底下的树根弯里，捡到了裹在襁褓里的你。"
            "{think}村里人爱拿这事打趣你，说你是林子送来的。你向来只当个乐子听。{/think}"
            jump tree_menu

        "摸一摸树皮" if "altar.touched" not in visited:
            $ visited.add("altar.touched")
            "树皮粗糙，晒了一下午太阳，摸上去还有点温。手掌底下这道树根弯得正好——小时候你裹在襁褓里，刚好能窝在里头。"
            "你试着往里坐了坐。如今一条腿都搁不下。"
            jump tree_menu

        "对着刻像说两句":
            $ visited.add("altar.talked")
            menu:
                "“好久不见。你一点没变，我变帅了。”":
                    pass
                "“这些年野兽真的没进村？那你干得不错。”":
                    pass
                "“我明天又要走了。”":
                    pass
            "风从树冠里穿过去，叶子沙沙响了一阵。石头安安静静嵌在树根里。"
            jump tree_menu

        # 在这里祈祷, 第六章森林之主会呼应（作者已定）；当下什么都不发生。伊斯平不信神, 所以是“就当是”
        "就当是祈祷吧" if "altar.prayed" not in visited:
            $ visited.add("altar.prayed")
            "你在树下蹲下来，学着村里老人的样子，把手按在树根上。"
            menu:
                "保佑村子平平安安。":
                    $ visited.add("pray.village")
                "保佑明天的路顺顺当当。":
                    $ visited.add("pray.road")
                "保佑贝克林……算了，保佑别人别被她揍。":
                    $ visited.add("pray.becklin")
            "树底下静悄悄的，什么也没发生。你拍掉手上的土，站起身。"
            jump tree_menu

        "放点东西上去" if "altar.offer.day" not in visited:
            call altar_offer("altar.offer.day")
            jump tree_menu

        "在树荫下坐一会儿":
            "树荫里凉快得很。头顶的叶子被海风吹得沙沙响，远处广场上传来一阵阵锯木头和敲木板的动静。"
            jump tree_menu

        "离开这里":
            jump leave_here

# ---------- 荆棘堡（海崖上的旧堡） ----------
# 作者 2026-11-24：下午就开；门口有描述；有“进去看看”；是伊斯平和贝克林小时候常来的地方。
# 晚上骑士梦的夜聊挪到这里（作者提议, night.rpy 还没改）：民兵拿它当瞭望哨, 她今晚在这儿站岗。
# 只说村里的传说, 不提史东、骑士团（揭示和伊斯平同步）。台词全部【待润色】
label keep_enter:
    call day_arrive
    if "keep.seen" not in visited:
        $ visited.add("keep.seen")
        # 门口和传说：作者润色过（2026-11-24）
        "顺着海崖上的小路往上走，今日的风甚是喧嚣啊。"
        "荆棘堡就蹲在崖顶上。说是堡，其实只剩几面墙，墙缝里长满了荆棘和藤蔓，开着细碎的白花。"
        # 门楣：候选, 到了墓室才认出是王冠纹章（线索表 crown_order, 作者待定）。现在只写看不清
        "门早就没了，门洞塌了一半。门楣上原本刻着什么，被海风磨得只剩一圈模糊的印子。"
        # 灯塔的传说（作者 2026-11-24）：一开始什么都没有, 只有灯塔, 人聚到光底下, 才有了村子。
        # 和大树下“村子的主人住在海崖上那座堡里”接上：灯塔的主人就是村子的主人。光暗暗伏着驭光者, 不点名
        nvl clear
        "老人们说，最早这片海边什么都没有，只有崖顶上一座灯塔。夜里出海的人迷了路，就望着那点光往回划。"
        "靠岸的人多了，有人就在光底下搭起屋子。后来塔边砌了墙，成了堡；崖下的屋子越盖越多，成了村子。"
        "看守灯塔的人，就是村子的主人。听说他后来进了山，在山里睡下了。"
        "至于那盏灯，早就灭了。村里现在活着的，谁也没见过它亮起来的样子。"
        nvl clear
        "{think}小时候，这儿是你和贝克林的地盘。村里大人从来不让来，说太危险，那你们就专挑大人出海的时候来。{/think}"
    else:
        "荆棘堡还是老样子。海风从门洞里灌进去，呜呜地响。"

# ---- 荆棘堡探索样板（作者 2026-12-02 定）：按空间分层, 选项只写“看什么”, 不写“会找到什么”。
# 门洞外 → 院子 → 塔顶 / 地窖。东西一直留在菜单里, 回来再看换一句（HUB_TEXT, 写法同山洞）。
# 交叉（都用现有的事）：看过石台想起藏砖的位置；墙缝里见过贝克林的死结, 塔顶就认得出她的毯子；灯塔传说 → 木梁上挂灯的印子。
# 原文一字不动只挪位置；新句子都标【待润色】。旧写法整段注释在本节最后 ----
label keep_menu:
    $ hub_lintel = hub_text("keep.lintel")
    $ hub_yard = hub_text("keep.yard")
    menu:
        "你要做什么？"

        "[hub_lintel]":
            if "keep.lintel.visited" not in visited:
                $ visited.add("keep.lintel.visited")
                $ visited.add("keep.lintel")
                # 作者润色过（2026-11-24）
                "你踮起脚摸了摸。石头被磨得溜光，只摸得出边上一圈尖尖的角。不过终于能看到上面的情形了。小时候贝克林说这是一顶王冠。你说是一圈荆棘。为这个，你们吵了一下午，吵到最后各扯了一根荆条下来决斗，当然最后是她赢了。"
            else:
                # 【待润色】
                "还是那一圈尖尖的角。现在看，你也说不准是王冠还是荆棘了。"
            jump keep_menu

        "[hub_yard]":
            jump keep_yard

        "在门洞边坐一会儿":
            "海风很大，荆棘上的白花被吹得一颤一颤的。"
            jump keep_menu

# ---------- 荆棘堡：院子 ----------
label keep_yard:
    nvl clear
    if "keep.yard.visited" not in visited:
        $ visited.add("keep.yard.visited")
        $ visited.add("keep.inside")
        # 作者润色过（2026-11-24）。原来“进去看看”一口气说完的几样东西, 这里只说看得见的, 细节留给各自的选项
        "你侧着身子，从荆棘中间挤了进去，手臂还是被挂了一下，有点痛。"
        "院子里的野草长到了膝盖，正中间那块塌了一半的石台还在。顺着荒草往四周看，墙角那截残塔依旧立在原地，塔底湿土上留着几个新踩的泥脚印；另一侧墙根横着根塌下来的旧木梁，一头死死卡在砖缝里；院子最里头的角落，一块石板塌了下去，露出个黑洞洞的口子。"
    else:
        "你又挤进了院子。"

label keep_yard_menu:
    $ hub_platform = hub_text("keep.platform")
    $ hub_wall = hub_text("keep.wall")
    $ hub_prints = hub_text("keep.prints")
    $ hub_beam = hub_text("keep.beam")
    $ hub_cellar = hub_text("keep.cellar")
    $ tag_stash = check_tag("investigation", 12)
    $ tag_beam = check_tag("athletics", BEAM_DC)
    menu:
        "院子里。"

        "[hub_platform]":
            if "keep.platform.visited" not in visited:
                $ visited.add("keep.platform.visited")
                # 作者润色过（2026-11-24）
                "小时候你们在这儿玩骑士打仗。贝克林永远要当骑士，站在石台上挥树枝；你只能当海怪，蹲在底下假装准备要袭击村庄。她说，等她长大了，这座堡就归她。"
                # 交叉：想起小时候是从哪儿钻进来的, 墙根那块砖就不用碰运气了。【待润色】
                "{think}那会儿你们还在墙根藏过东西。从门洞钻进来，左手边……{/think}"
            else:
                # 【待润色】
                "石台缝里也长出了草。你在台边站了一会儿。"
            jump keep_yard_menu

        # 墙根：看过石台就想起来（不掷骰）；没看过靠调查检定；没找着, 再来看就想起来（原来的兜底, 不卡人）
        "[hub_wall]":
            if "keep.wall.visited" not in visited:
                $ visited.add("keep.wall.visited")
                # 【待润色】
                "墙根的砖缝里塞满了泥和枯草，一块挨一块，看着都差不多。"
                if "keep.platform.visited" in visited:
                    "你闭上眼睛，想着小时候是从哪儿钻进来的：进门，左手边，数到第三个垛口底下……"
                    $ visited.add("keep.stash.known")
                else:
                    call do_check("investigation", 12, can_reroll=False)
                    if _return["result"] == "success":
                        # 【待润色】
                        "你沿着墙根一块一块地敲过去。第三个垛口底下那块，声音不太一样。"
                        $ visited.add("keep.stash.known")
                    else:
                        $ visited.add("keep.stash.miss")
                        "你沿着墙根一块一块地敲过去，敲得手指头都疼了，也没敲出哪块是空的。明明记得就在这儿。难道是被谁拿走了？"
            elif "keep.stash.known" not in visited:
                "你闭上眼睛，想着小时候是从哪儿钻进来的：进门，左手边，数到第三个垛口底下……"
                $ visited.add("keep.stash.known")
            else:
                # 【待润色】
                "墙根还是那样。第三个垛口底下那块砖，你看一眼就认得。"
            jump keep_yard_menu

        "抠出第三个垛口底下那块砖" if "keep.stash.known" in visited and "keep.stash" not in visited:
            call keep_stash
            jump keep_yard_menu

        "[hub_prints]":
            if "keep.prints.visited" not in visited:
                $ visited.add("keep.prints.visited")
                "脚印还新，靴底纹路清清楚楚，个头不大。一路通到塔底，在墙缝那儿没了。"
            else:
                "泥脚印还在，已经有点干了。"
            jump keep_yard_menu

        # 旧梁：先细看才知道能撬（原来直接给“撬一截下来”）
        "[hub_beam]":
            if "keep.beam.visited" not in visited:
                $ visited.add("keep.beam.visited")
                "常年风吹日晒，梁身干得发白，敲上去咚咚作响，是好柴。就是一头卡死在墙里。"
            else:
                "旧梁还横在墙根底下。"
            jump keep_yard_menu

        # 旧梁：常年风吹日晒, 干透了, 但一头卡死在墙里。只试一次。份数是占位。【待润色】
        "踩住旧梁，撬一截下来 [tag_beam]" if "keep.beam.visited" in visited and "keep.beam" not in visited:
            $ visited.add("keep.beam")
            call do_check("athletics", BEAM_DC, can_reroll=False)
            if _return["result"] == "success":
                "你踩住梁身，抓着断口往上一掰。木头早就被风吹干了，咔的一声，断下来一大截，你将木柴取走了。"
                "敲一敲，声音又脆又空。是好柴。"
                $ gain_item("wood", 2)
            else:
                "你憋红了脸，木梁纹丝不动，卡在墙里那头跟石头长死了似的。算了，撬不动。"
            jump keep_yard_menu

        "顺着墙缝爬上塔":
            jump keep_tower

        "[hub_cellar]":
            $ visited.add("keep.cellar.visited")
            jump keep_cellar

        "在墙根坐一会儿":
            "海风很大，荆棘上的白花被吹得一颤一颤的。"
            jump keep_yard_menu

        "从门洞挤出去":
            jump keep_menu

# ---- 改稿前：荆棘堡一个菜单装下整座堡（2026-12-02 以前） ----
# [改稿前] label keep_menu:
    # [改稿前] $ tag_stash = check_tag("investigation", 12)
    # [改稿前] $ tag_wallclimb = check_tag("athletics", 10)
    # [改稿前] $ tag_beam = check_tag("athletics", BEAM_DC)
    # [改稿前] menu:
        # [改稿前] "你要做什么？"

        # [改稿前] "进去看看" if "keep.inside" not in visited:
            # [改稿前] $ visited.add("keep.inside")
            # [改稿前] nvl clear
            # [改稿前] # 作者润色过（2026-11-24）
            # [改稿前] "你侧着身子，从荆棘中间挤了进去，有点痛。院子里的草长到了膝盖。不过正中间那块塌了一半的石台还在。"
            # [改稿前] "小时候你们在这儿玩骑士打仗。贝克林永远要当骑士，站在石台上挥树枝；你只能当海怪，蹲在底下假装准备要袭击村庄。她说，等她长大了，这座堡就归她。"
            # [改稿前] nvl clear
            # [改稿前] # 瞭望台就是当年灯塔剩下的那截（2026-11-24）
            # [改稿前] # 风灯和毯子是贝克林的, 今晚轮她守塔（作者 2026-11-24）；空地上能问她, 夜里在塔顶点上
            # [改稿前] "墙角那截塔还留在原地，但顶上早没了灯，现在民兵拿它当瞭望台。墙根下有几个新踩的泥脚印，垛口边放着一盏没点的风灯和一卷毯子。看样子，今晚有人要在这儿守夜。"
            # [改稿前] "台顶的木梁上有一圈磨亮的印子，像是以前挂过什么东西。往远处看，能看到环绕村庄的山与森林。"
            # [改稿前] # 小时候怎么看山和海（作者 2026-11-24 的稿, 删了骑士的强调；下面是 Claude 的润色候选, 【待作者确认】）
            # [改稿前] # 接夜聊里贝克林那句“我小时候真以为山里有个骑士”
            # [改稿前] "{think}小时候，你们觉得山是好东西，海是坏东西。商队总是从山里来，带来各种新鲜玩意儿；村里的人死了，却是送到海上去的。可大人们总说林子危险，天黑了还在村外晃的小孩，会被山里的骑士抓走。你每回都吓得不敢出门。贝克林从来不怕，她最喜欢骑士了。你们就趴在垛口上盯着山那边，看今天又有什么新鲜东西从山里出来。常常等到天都黑了，也没等到。{/think}"
            # [改稿前] # 木材（作者 2026-11-25）：先在描写里带一句。【待润色】
            # [改稿前] "墙根底下横着一根塌下来的旧梁，一头还卡在墙里。"
            # [改稿前] jump keep_menu

        # [改稿前] "看看门楣上的印子" if "keep.lintel" not in visited:
            # [改稿前] $ visited.add("keep.lintel")
            # [改稿前] # 作者润色过（2026-11-24）
            # [改稿前] "你踮起脚摸了摸。石头被磨得溜光，只摸得出边上一圈尖尖的角。不过终于能看到上面的情形了。小时候贝克林说这是一顶王冠。你说是一圈荆棘。为这个，你们吵了一下午，吵到最后各扯了一根荆条下来决斗，当然最后是她赢了。"
            # [改稿前] jump keep_menu

        # [改稿前] # 下午的探索（作者 2026-11-24：要给玩家一点探索惊喜, 奖励要实在, 学 Roadwarden）。进去看过才有, 一层一层露出来
        # [改稿前] # 墙缝：你们小时候藏“赃物”的地方。翻出真的钱, 晚上能跟贝克林说（night.rpy）。第一次没找着, 再点就想起来了, 不卡人
        # [改稿前] "找找你们小时候藏东西的那块砖 [tag_stash]" if "keep.inside" in visited and "keep.stash" not in visited and "keep.stash.miss" not in visited:
            # [改稿前] call do_check("investigation", 12, can_reroll=False)
            # [改稿前] if _return["result"] == "success":
                # [改稿前] call keep_stash
            # [改稿前] else:
                # [改稿前] $ visited.add("keep.stash.miss")
                # [改稿前] "你沿着墙根一块一块地敲过去，敲得手指头都疼了，也没敲出哪块是空的。明明记得就在这儿。难道是被谁拿走了？"
            # [改稿前] jump keep_menu

        # [改稿前] "再找找那块砖" if "keep.stash.miss" in visited and "keep.stash" not in visited:
            # [改稿前] "你闭上眼睛，想着小时候是从哪儿钻进来的：进门，左手边，数到第三个垛口底下……"
            # [改稿前] call keep_stash
            # [改稿前] jump keep_menu

        # [改稿前] "爬上塔顶看看" if "keep.inside" in visited:
            # [改稿前] jump keep_tower

        # [改稿前] "看看院子角落那块塌下去的石板" if "keep.inside" in visited and "keep.cellar.done" not in visited:
            # [改稿前] jump keep_cellar

        # [改稿前] # 旧梁：常年风吹日晒, 干透了, 但一头卡死在墙里。只试一次。份数是占位。【待润色】
        # [改稿前] "把墙根那根旧梁撬一截下来 [tag_beam]" if "keep.inside" in visited and "keep.beam" not in visited:
            # [改稿前] $ visited.add("keep.beam")
            # [改稿前] call do_check("athletics", BEAM_DC, can_reroll=False)
            # [改稿前] if _return["result"] == "success":
                # [改稿前] "你踩住梁身，抓着断口往上一掰。木头早就被风吹干了，咔的一声，断下来一大截，你将木柴取走了。"
                # [改稿前] "敲一敲，声音又脆又空。是好柴。"
                # [改稿前] $ gain_item("wood", 2)
            # [改稿前] else:
                # [改稿前] "你憋红了脸，木梁纹丝不动。卡在墙里那头像是长进了石头里。算了，它在这儿躺了这么多年，也不差再躺几年。"
            # [改稿前] jump keep_menu

        # [改稿前] # 没有情报、没有数值的选项（规矩, 暂定 2026-11-24）
        # [改稿前] "在墙根坐一会儿":
            # [改稿前] "海风很大，荆棘上的白花被吹得一颤一颤的。"
            # [改稿前] jump keep_menu

# ---------- 荆棘堡：墙缝 ----------
# 钱的数目是占位（作者待定）。【待润色】
label keep_stash:
    $ visited.add("keep.stash")
    "有一块砖敲上去声音发空。你抠住砖缝往外一拽，砖松了。里头塞着只硬邦邦的油布小包，麻绳捆得严严实实——死结，贝克林的手艺。你用牙咬开结，里头是一把铜子，有几枚边角已经发绿。那年夏天你们帮人刮鱼鳞、捡贝壳、跑腿送信，一个子一个子攒下来，说好攒够了就买条自己的船。后来船没买成，你也走了。钱倒一枚没少。"
    $ gain_item("coins", 4)
    return

# ---------- 荆棘堡：塔顶 ----------
# 作者 2026-11-24：玩家自己打字想看哪儿（照念咒文的输入框）。伊斯平是回乡, 不是来调查：
# 远处只看得清大轮廓, 这里只有回忆和“变了没变”, 不给情报。唯一的好处是望见弯腰的老树, ⑤丛林岔路多一条【已知】。
# 文字全部【待润色】
# 2026-12-06 作者：补上天空、哈根的屋子、草药小屋、晒网场（文字作者定稿）。
# 先列的先认：“哈根的屋子”“草药小屋”要排在“屋子”前面, “海鸥”排在“海”前面
define KEEP_LOOK_WORDS = [
    ("sky",      ["天", "云", "太阳", "日头", "鸟", "海鸥"]),
    ("hagen",    ["哈根"]),
    ("herb",     ["草药", "婆婆", "小屋", "药"]),
    ("netyard",  ["晒网", "网"]),
    ("dock",     ["码头", "船", "港"]),
    ("militia",  ["空地", "民兵", "练武", "训练"]),
    ("houses",   ["民房", "房子", "屋子", "村子", "村庄", "屋顶", "村民"]),
    ("square",   ["广场", "篝火", "柴堆", "台子", "集市"]),
    ("forest",   ["林子", "森林", "树林", "丛林", "老树", "弯腰"]),
    ("mountain", ["山"]),
    ("sea",      ["海", "大海", "海面", "海上"]),
    ("home",     ["家", "我家", "自己家", "伊斯平"]),
    ("altar",    ["祭坛", "大树", "树下", "刻像", "供奉", "村口"]),
]

init python:
    # 玩家打的字里含哪个关键词就看哪儿；先列的先认（“林子”先于“山”）
    def keep_look_key(said):
        for key, words in KEEP_LOOK_WORDS:
            for w in words:
                if w in said:
                    return key
        return None

label keep_tower:
    nvl clear
    # 只能爬墙（作者 2026-11-24：晚上和贝克林也是爬上去的）。没爬上去就再爬一遍, 不卡人
    if "keep.tower" not in visited:
        $ tag_wallclimb = check_tag("athletics", 10)
        menu:
            "小时候你们上塔，从来都是顺着墙缝爬。"

            "顺着墙缝爬上去 [tag_wallclimb]":
                call do_check("athletics", 10, can_reroll=False)
                if _return["result"] == "success":
                    "手指一扣，脚尖一蹬，几下就翻上了垛口。"
                else:
                    "爬到一半，脚下那块石头一松，你蹭着墙出溜了下去，手掌磨掉一层皮。你往手心啐了一口，又爬了一遍。这回总算翻上去了。幸亏没人看见。"
        # ---- 改稿（荆棘堡样板 2026-12-02：塔顶看得见的东西挪到这里），旧稿注释在下面 ----
        # [改稿前] $ visited.add("keep.tower")
        # [改稿前] "风一下子灌了满怀。整个村子都在脚底下。"
        $ visited.add("keep.tower")
        "风一下子灌了满怀。整个村子都在脚底下。"
        # 原来在“进去看看”里, 挪到第一次上塔（作者润色过 2026-11-24）。风灯和毯子是贝克林的, 今晚轮她守塔
        "垛口边放着一盏没点的风灯和一卷毯子。看样子，今晚有人要在这儿守夜。"
        "台顶的木梁上有一圈磨亮的印子，像是以前挂过什么东西。往远处看，能看到环绕村庄的山与森林。"
        # 小时候怎么看山和海（作者 2026-11-24 的稿；Claude 润色候选, 【待作者确认】）。接夜聊里贝克林那句“我小时候真以为山里有个骑士”
        "{think}小时候，你们觉得山是好东西，海是坏东西。商队总从山里来，带着各种新鲜玩意儿；村里人死了，却是送到海上去的。{/think}"
        "{think}大人们老拿林子吓唬小孩，说天黑还在村外晃，会被山里的骑士抓走。你每回都老实待在屋里，贝克林从来不怕，她最喜欢骑士。你们就趴在垛口上盯着山那边，看今天又有什么新鲜东西出来。常常等到天黑，什么也没等到。{/think}"
    else:
        "你又爬上了塔顶。风还是那么大。"
    if "hint.keep_look" not in visited:
        $ visited.add("hint.keep_look")
        "{size=-6}{color=#9a8f7e}（想看哪儿，就打出来。比如：码头、广场、海。）{/color}{/size}"

# ---- 改稿（荆棘堡样板 2026-12-02：塔顶也有东西可看；“往哪儿看呢？”挪成选项说明），旧稿注释在下面 ----
# [改稿前] label keep_tower_menu:
    # [改稿前] menu:
        # [改稿前] "往哪儿看呢？"

label keep_tower_menu:
    $ hub_blanket = hub_text("keep.blanket")
    $ hub_mark = hub_text("keep.mark")
    menu:
        "塔顶上。"

        # 交叉：墙缝里那包钱是贝克林捆的死结（keep_stash）, 见过就认得这卷毯子是她的。【待润色】
        "[hub_blanket]":
            if "keep.blanket.visited" not in visited:
                $ visited.add("keep.blanket.visited")
                "毯子卷得紧紧的，拿麻绳捆着。绳头打的是个死结。"
                if "keep.stash" in visited:
                    $ visited.add("keep.blanket.becklin")
                    "{think}这死结你太熟了，墙缝里那包钱也是这么捆的。看来今晚守塔的人是贝克林。{/think}"
            else:
                "风灯和毯子还在垛口边。"
            jump keep_tower_menu

        # 交叉：门口听过的灯塔传说。【待润色】
        "[hub_mark]":
            if "keep.mark.visited" not in visited:
                $ visited.add("keep.mark.visited")
                "你伸手够了够。印子一圈一圈的，磨得发亮，像是很重的东西在上头吊了很多年。"
                "{think}老人们说的那盏灯，就挂在这儿？{/think}"
            else:
                "木梁上那圈印子还亮着。"
            jump keep_tower_menu

        # ---- 改稿（荆棘堡样板 2026-12-02），旧稿注释在下面 ----
        # [改稿前] "看看……":
        "往远处看看……":
            call screen spell_input("你往哪儿看？", ok_text="看")
            if not isinstance(_return, str) or not normalize(_return):
                jump keep_tower_menu
            $ keep_look = keep_look_key(normalize(_return))
            if keep_look is None:
                "你朝那边望了半天，太远了，看不出什么名堂。"
            elif ("keep.look." + keep_look) in visited:
                "还是刚才那个样子。"
            else:
                $ visited.add("keep.look." + keep_look)
                call expression "keep_look_" + keep_look
            jump keep_tower_menu

        "下去":
            "你顺着墙缝爬了下去。"
            # 2026-12-02：回院子
            jump keep_yard_menu

label keep_look_dock:
    "码头上桅杆一根挨一根，人小得像撒在木板上的芝麻。几条船正往回划，船尾拖着一道白线。小时候你觉得码头就是世界的尽头。后来你从那儿上了船，才知道世界远着呢。"
    return

label keep_look_militia:
    "空地上一排小人在挥棍子，号子声顺着风断断续续地飘上来。嗓门最大的那个，不用看也知道是谁。"
    return

label keep_look_houses:
    "崖下的屋顶一个挨一个，挤得密密的，炊烟东一缕、西一缕。有几间屋子你不认得，木头还是新的，白生生的。你走的这几年，村子不知不觉又多了几户人家。"
    return

label keep_look_square:
    "广场中间的柴堆已经垒好了，比旁边的屋子还高。人一团一团地往那边聚。天黑以后，全村人就在那堆火跟前唱歌。"
    return

label keep_look_forest:
    "村子后面就是林子，绿得发黑，一直连到山脚。有一棵树歪得厉害，树冠几乎横着长，大老远就看得见。是那棵弯腰的老树。九岁那年你们照着歌去找宝藏，第一站就是它。原来从这儿看，它离村子这么近。"
    return

label keep_look_mountain:
    "山比林子远得多，灰蓝灰蓝的，山顶上压着几片云。小时候你们就趴在这儿看它。现在看，它还是那么大，一点没变小。"
    return

label keep_look_sea:
    "海一直铺到天边，亮得晃眼。老人们说，很久以前，出海的人就是望着这座塔往回划的。现在塔上没有灯了，船还是照样回来。"
    return

label keep_look_home:
    "你找了好一会儿，才找到自己家的屋顶。比记忆里矮，烟囱没冒烟。整个下午，好像只有那一处是安静的。"
    return

# ---- 2026-12-06 补的几处（天空、哈根的屋子、草药小屋、晒网场）。作者润色定稿 ----
label keep_look_sky:
    "天晴得发白，海鸥在头顶打转。"
    return

label keep_look_hagen:
    "屋顶比别家矮一截，阁楼小窗黑洞洞的。"
    return

label keep_look_herb:
    "屋顶压着青苔，屋檐下挂满晒干的草，像一排倒挂的扫帚，烟囱冒着细烟。"
    return

label keep_look_netyard:
    "网架像一片晾着的灰帆，底下几个小黑点。"
    return

label keep_look_altar:
    "村里那棵大树最好认，树冠像一把撑开的伞。树底下有人影晃了晃，弯腰放下什么，又走开了。"
    return

# ---------- 荆棘堡：地窖 ----------
# 作者 2026-11-24：地窖里第一次教黑暗（hint_dark）。两条路下去：摸黑, 或者借塔顶贝克林的风灯（夜里她会发现灯油少了一截）。
# 前半截是民兵放东西的地方（绷带、药膏, 拿不拿随你, 不做道德审判）；后半截是灯塔时代的旧油窖, 有一罐陈年灯油（能用几次）。
# 摸黑也拿得到：药膏摸得出来, 油窖靠手摸到墙缝发现；有光用察觉看出来。地窖里锁住地图, 免得从地图走开、或者点火把跳回地点
# 文字全部【待润色】
default keep_cellar_lit = False   # 这次下地窖有没有带风灯

label keep_cellar:
    nvl clear
    if "keep.cellar.seen" not in visited:
        $ visited.add("keep.cellar.seen")
        "院子角落有一块石板塌了下去，底下黑洞洞的，一架木梯斜插在里头。"
        "小时候你们往里扔石头，听半天才听见响。贝克林说底下住着海怪，谁也没敢下去。"
    else:
        "那个黑洞还在院子角落张着嘴。"
    menu:
        "要下去吗？"

        "摸黑下去":
            $ keep_cellar_lit = False
        "借塔顶那盏风灯下去" if "keep.tower" in visited:
            $ visited.add("keep.lamp_borrowed")
            $ keep_cellar_lit = True
            "你上塔把那盏风灯拎了下来，掏出火石点上。火苗在玻璃罩里晃了晃，站稳了。"
        "算了":
            # 2026-12-02：回院子
            jump keep_yard_menu

    $ map_locked = True
    if "keep.cellar.down" not in visited:
        $ visited.add("keep.cellar.down")
        "梯子看着有些年头了。"
        call do_check("athletics", 10, can_reroll=False)
        if _return["result"] == "success":
            "你一级一级试着往下踩，梯子吱呀吱呀地叫，总算撑到了底。"
        else:
            # 突发事件 BGM 先停一下（2026-12-02）
            $ music_pause()
            "踩到第三级，咔嚓一声，梯子断了。你连人带梯子摔了下去，屁股着地，疼得眼前发黑。"
            $ hp = max(hp - 3, 1)
            $ music_unpause()
    else:
        "你踩着剩下那半截梯子下去。"

    if keep_cellar_lit:
        $ torch_lit = True
        "风灯的暖黄晃了两下，照出一间低矮的石室。石壁渗着水，挂满细密的水珠。靠墙码着几只民兵的木箱，最里头阴影里，还立着一排快散架的破木架。"
    else:
        $ torch_lit = False
        # 摸黑下来：左上角出现火把按钮（作者 2026-12-06：第一次教黑暗时就给火把）。地图锁着, 只放开火把；点完回地窖菜单
        # 借风灯下来的不给（灯是风灯, 不是火把）。上去时收掉, 山洞洞口再正式出现（mouth_intro）
        $ light_shown = True
        $ torch_anywhere = True
        $ torch_return = "keep_cellar_menu"
        "头顶那一方天光只够照亮脚边。再往里就什么也看不清了，只闻见一股湿冷的霉味。"
        call hint_dark

label keep_cellar_menu:
    $ tag_box_look = check_tag("perception", 10)
    $ tag_wall_feel = check_tag("investigation", 10, sight=False)
    $ tag_wall_look = check_tag("perception", 12)
    menu:
        "地窖里。"

        "翻翻那几只木箱" if "keep.cellar.box" not in visited:
            $ visited.add("keep.cellar.box")
            if torch_lit:
                "箱子上烙着民兵的记号。打开一看：几卷绷带、一捆火绒，还有一小罐黑乎乎的药膏。"
            else:
                "你伸手往前摸，摸到几只木箱。掀开盖子，里面软的是布卷，硬的是一只小陶罐，凑到鼻子底下一闻，一股烂海草味。药膏。"
            "看样子是民兵备在这儿的。"
            menu:
                "拿一罐药膏和一卷绷带":
                    $ visited.add("keep.cellar.took")
                    $ gain_items({"salve": 1, "bandage": 1})
                    "反正贝克林是民兵。约等于是她给的。"
                "不拿了":
                    "你把盖子盖了回去。"
            # 木材（作者 2026-11-25）：先带一句, 下面再出拆箱板的选项。【待润色】
            "最底下还压着一只散了架的旧箱子。"
            jump keep_cellar_menu

        # 散架的旧箱子：板子刷过松焦油（现实里防潮的做法）, 外头潮, 里头还干。不用检定。【待润色】
        "把那只散了架的旧箱子拆了" if "keep.cellar.box" in visited and "keep.cellar.planks" not in visited:
            $ visited.add("keep.cellar.planks")
            if torch_lit:
                "板子外头刷过一层松焦油，黑亮黑亮的。"
            else:
                "板子摸上去黏糊糊的，凑近一闻，是松焦油。"
            "外面摸着是潮的，掰开里头还干。焦油烧起来旺。你拆了几块，捆在一起。"
            $ gain_item("wood")
            jump keep_cellar_menu

        # 后半截：有光用眼睛看出架子后面还有路；摸黑用手摸出墙缝透风（不靠眼睛, 不劣势）
        # ---- 改稿（荆棘堡样板 2026-12-02：选项不说破“后面”有东西），旧稿注释在下面 ----
        # [改稿前] "看看那排破架子后面 [tag_wall_look]" if torch_lit
        "看看那排破架子 [tag_wall_look]" if torch_lit and "keep.oilroom" not in visited and "keep.wall.tried" not in visited:
            $ visited.add("keep.wall.tried")
            call do_check("perception", 12, can_reroll=False)
            if _return["result"] == "success":
                # 点火把下来的（左上角按钮）不是风灯（2026-12-06）。【待润色】
                if keep_cellar_lit:
                    "风灯的火苗突然往一边歪了过去，看来是架子后面在透风。"
                else:
                    "火把的火苗突然往一边歪了过去，看来是架子后面在透风。"
                call keep_oilroom
            else:
                "架子后面只有湿漉漉的石墙。"
            jump keep_cellar_menu

        "顺着墙摸过去 [tag_wall_feel]" if not torch_lit and "keep.oilroom" not in visited and "keep.wall.felt" not in visited:
            $ visited.add("keep.wall.felt")
            call do_check("investigation", 10, can_reroll=False, sight=False)
            if _return["result"] == "success":
                "你摸到那排破架子后面时，手背忽然觉得一凉，原来墙缝里正往外透风。"
                call keep_oilroom
            else:
                "墙又湿又滑，摸了一手青苔，什么也没摸出来。"
            jump keep_cellar_menu

        "上去":
            $ torch_lit = True
            $ map_locked = False
            # 火把按钮只在地窖里用（2026-12-06）
            $ light_shown = False
            $ torch_anywhere = False
            $ torch_return = None
            # 两样都看过了, 院子里就不再出现这个选项
            if "keep.oilroom" in visited and "keep.cellar.box" in visited and "keep.cellar.planks" in visited:
                $ visited.add("keep.cellar.done")
            if keep_cellar_lit:
                "你爬回院子，吹灭风灯，又把它放回了塔顶。"
            else:
                "你爬回院子。太阳晃得你直眯眼。"
            # 2026-12-02：回院子
            jump keep_yard_menu

label keep_oilroom:
    $ visited.add("keep.oilroom")
    "你把破架子挪开，后头藏着一道窄门，门里是间更小的石室。"
    "墙边立着一排半人高的陶瓮，大多已经碎了，石壁上的烟熏一圈压着一圈，黑得发亮。"
    "只有最里头那只瓮还封着口。你撬开封泥，一股冲鼻的气味猛地扑出来，熏得你直往后仰——陈年灯油，不知搁了多少年。"
    "你找了只完好的小罐，舀了满满一罐。"
    $ gain_item("lamp_oil", 3)
    return

# ---------- 自家门口：烤鱼摊的大婶来敲门（开场改版, 作者 2026-11-29） ----------
# 她刚烤了一笼鱼, 去广场支摊子, 听说你回来了, 顺路给你送烤鱼。
# 推开窗以后来敲门；还没推窗就出门的（at_door）, 一开门正撞见她。
# 中间三问三答、游历四选一照旧（tree_auntie）；她走了以后地图才出现。【待写】是空架子
label home_auntie(at_door=False):
    nvl clear
    # 突发事件 BGM 先停一下（2026-12-02）, 见到是大婶再接着放
    $ music_pause()
    if at_door:
        # 海浪第一次响：一开门（作者 2026-12-02）
        $ visited.add("home.waves")
        $ area_music("village_home")
        "你一拉开门，正撞见烤鱼摊的大婶站在门口。她挎着一篮子烤鱼，另一只手还举在半空，差点敲你脑门上。"
    else:
        # 敲门声照 home_knock：隔一会儿敲一次, 玩家点了才停
        $ renpy.music.play(["audio/sfx/door_knock.ogg", "<silence 1.5>"], channel="sound", loop=True)
        "有人敲门。"
        $ renpy.music.stop(channel="sound", fadeout=0.2)
        "你开了门。门外是烤鱼摊的大婶，挎着一篮子刚烤好的鱼，热气直往屋里冒。"
    $ music_unpause()
    call tree_auntie

    # 原来在 day_home_first（第一次进家）, 挪到这里。“推窗就听见”那句要改说法【待润色】
    nvl clear
    # ---- 改稿（作者润色 2026-12-02，文档「第一章开头：家门口到大婶（现稿）」），旧稿注释在下面 ----
    # [改稿前] "推窗就听见码头那边有人报数。隔了几条街，民兵那头还在喊号子。离点篝火早着呢。"
    # 作者：推窗那段没触发过才加前半句（推过窗的已经听过码头报数）。没推窗是直接出了门, “推窗就听见”改成“码头那边”【待作者确认】
    # 2026-12-02 作者：民兵的号子推窗时就听到了；推过窗的这里只剩最后一句
    if "home.window" not in visited:
        "码头那边有人在报数。隔了几条街，民兵那头还在喊号子。时辰离点篝火还早着呢。"
    else:
        # [改稿前] "隔了几条街，民兵那头还在喊号子。时辰离点篝火还早着呢。"
        "时辰离点篝火还早着呢。"
    # 作者在文档里删了这句（2026-12-02）
    # [改稿前] if "auntie.q.hagen" in visited:
        # [改稿前] "领头那一声，还真听得出来是她。"
    # 原来在大树下“该回家放下行囊了”那里记的第一笔笔记
    $ gain_clue("harvest_festival")
    # 节点地图（作者 2026-12-02）：不再一次全画出来。家旁边的小巷进家时已经画上（enter_location 的 reveal_neighbors）, 其余的走过去才出现
    # [改稿前] $ revealed.update(["village_fire", "village_militia", "village_hagen", "village_tree", "village_netyard", "village_dock", "village_keep", "village_herb"])
    # 地图第一次出现：和提示同时淡入。全游戏第一次见地图的提示只在这里说一次（原来在 village_intro）
    show screen left_panel
    with Dissolve(1.0)
    $ visited.add("hint.map")
    "{size=-6}{color=#9a8f7e}（左边是村子的地图。下午可以在村子里随便走走，出门以后点地图上的地方就能过去。想等到天黑，就回家在床边坐一会儿。）{/color}{/size}"
    return

# ---------- 烤鱼摊的大婶（2026-11-29 起从 home_auntie 调用；名字和 flag "tree.auntie" 没改） ----------
# 方案（作者 2026-11-23）：她来送供品, 先说欢迎的话（体现伊斯平虽然是孤儿, 在村里很受欢迎）,
# 然后三问三答, 问一个在地图上亮一个地点；最后催你先回家。问几个都行, 一个不问也能走。
# 地点亮起来是“今天谁在哪儿、那儿有什么”, 不是“知道了某处在哪”（规矩, 暂定 2026-11-24）。
# 领唱那一问只讲近况、不托付（2026-11-23 改, 作者认可）。台词全部【待润色】
# ---- 改稿（开场改成自家门口 2026-11-29：她改成来敲门, 开头在 home_auntie），旧稿注释在下面 ----
# [改稿前] label tree_auntie:
    # [改稿前] $ visited.add("tree.auntie")
    # [改稿前] nvl clear
    # [改稿前] "迎面过来一个挎着篮子的大婶。她刚在家烤了一笼鱼，正要去广场支摊子，顺路给大树送供品。"
label tree_auntie:
    $ visited.add("tree.auntie")
    # nvl clear 去掉了：接在 home_auntie 的敲门后面, 不清页（2026-11-29）
    # 下面这句是作者润色过的（原来在广场, 挪到这里；“正在支摊子”去掉了）
    # 后半是心声：外部意见里的细节（作者认可）+ 百家饭（候选, 见 08-world 伊斯平的身世）
    # ---- 改稿（作者润色 2026-12-02，文档「第一章开头：家门口到大婶（现稿）」），旧稿注释在下面 ----
    # [改稿前] "“哎哟，这不是伊斯平吗！”她一串烤鱼塞进你手里，“出去这么些年，还以为你在外头饿死了。瘦了瘦了，吃！”{think}鱼尾巴烤糊了一截。小时候也是这样：好的留着卖，糊的塞给你们这帮小崽子。你是吃村里的百家饭长大的。她家的烤鱼，少说占了一半。{/think}"
    "“哎哟，这不是伊斯平吗！我刚刚看你房子这里有动静，还以为是遭贼了，没想到你终于回来了。”她一串烤鱼塞进你手里，“出去这两年，还以为你在外头饿死了。瘦了瘦了，吃！”{think}鱼尾巴烤糊了一截。小时候也是这样：好的留着卖，糊的塞给你们这帮小崽子。你是吃村里的百家饭长大的。她家的烤鱼，少说占了一半。{/think}"
    $ gain_item("grilled_fish")

    # 游历四选一（作者 2026-11-25：从夜聊挪到大婶这里, 下午起技能熟练就生效）。
    # 四句选项照 06-idea-pool, 和 night.rpy 原来那四句一样；大婶的问话照作者的句子, 回应【待润色】
    # ---- 改稿（作者润色 2026-12-02，文档「第一章开头：家门口到大婶（现稿）」），旧稿注释在下面 ----
    # [改稿前] "“今年可算等着你回来过节了。”“这几年到底死哪去了？信也不捎一封！”"
    "“今年可算等着你回来过节了。”“这几年到底死哪去了？咱们这一封信也没收到啊！”"
    # 选游历前的说明（作者 2026-12-02 要的：影响之后的经历, 也影响擅长什么）。不露数值, 不说“出身”。【待润色】
    "{size=-6}{color=#9a8f7e}（这几年在外头做过什么，会让你更擅长一些事；往后碰上某些事情，你也会想到别人想不到的办法。）{/color}{/size}"
    menu:
        "“我跟着朝圣者走过一段，见过一些祭祀。”":
            $ visited.add("origin.pilgrim")
            $ origin = "pilgrim"
            # 问题表 06：她“又塞了一串”, 实际也给一串
            $ gain_item("grilled_fish")
            # ---- 改稿（05），旧稿注释在下面 ----
            # [改稿前] "“朝圣？那一路上有口热饭吃没有？”她又往你手里塞了一串，“难怪瘦成这样。”"
            "“这么多人走一路，连个给我捎口信的都没有？”她又塞给你一串，“拿着。路上可没人追着给你饭吃。”"

        # ---- 改稿（作者润色 2026-12-02，文档「第一章开头：家门口到大婶（现稿）」），旧稿注释在下面 ----
        # [改稿前] "“我抄过一段时间古书。”":
        "“我给人抄过一段时间古书，顺带看了不少杂七杂八的旧事。”":
            $ visited.add("origin.scribe")
            $ origin = "scribe"
            # ---- 改稿（05），旧稿注释在下面 ----
            # [改稿前] "“哎哟，咱们村出了个识文断字的！”她拍拍你的胳膊，“回头帮婶子写块招牌。”"
            # ---- 改稿（作者润色 2026-12-02，文档「第一章开头：家门口到大婶（现稿）」），旧稿注释在下面 ----
            # [改稿前] "“替人抄书倒有空！给婶子写半张呢？”你刚张嘴，她已经把篮子换了只手，“下回寄。字丑我也认。”"
            "“替人抄书倒有空！给婶子写半张呢？”你刚张嘴，她已经把篮子换了只手，“那你不给家里写信。”"

        # ---- 改稿（作者润色 2026-12-02，文档「第一章开头：家门口到大婶（现稿）」），旧稿注释在下面 ----
        # [改稿前] "“我在山野里独自过了一段日子。”":
        "“我在山野里独自过了一段日子，怎么认路、怎么找吃的，全练出来了。”":
            $ visited.add("origin.wilds")
            $ origin = "wilds"
            $ gain_item("grilled_fish")
            # ---- 改稿（05），旧稿注释在下面 ----
            # [改稿前] "“一个人在山里？吃啥？啃树皮？”她又往你手里塞了一串，“吃，多吃点。”"
            # ---- 改稿（作者润色 2026-12-02，文档「第一章开头：家门口到大婶（现稿）」），旧稿注释在下面 ----
            # [改稿前] "“一个人？那你病了谁给你烧口水？”她在篮里挑了条肉厚的，又塞给你，“吃了再走。”"
            "“一个人？那你病了谁给你烧口水？”她在篮里挑了条肉厚的，又塞给你，“多吃点。”"

        # ---- 改稿（作者润色 2026-12-02，文档「第一章开头：家门口到大婶（现稿）」），旧稿注释在下面 ----
        # [改稿前] "“我在集市和码头卖过唱。”":
        "“我在集市和码头卖过唱，三教九流见得多了，学了不少机灵。”":
            $ visited.add("origin.street")
            $ origin = "street"
            # ---- 改稿（05），旧稿注释在下面 ----
            # [改稿前] "“卖唱好啊，饿不着。”她笑起来，“晚上也给婶子唱一个，不收钱的那种。”"
            # ---- 改稿（作者润色 2026-12-02，文档「第一章开头：家门口到大婶（现稿）」），旧稿注释在下面 ----
            # [改稿前] "“哪个码头？就没有咱村的船靠过？”她拿竹签点点你，“今晚倒近。等我收了摊，你给我唱一个。”"
            "“哪个码头？就没有咱村的船靠过？”她拿竹签点点你，“哦对了，你回来了，今晚可看你表现。”"

    # 新手教程（作者 2026-12-02）：和大婶的这段话当教程, 四个问题都问完才能道别。提示只说一次【待润色】
    "{size=-6}{color=#9a8f7e}（问过的话题会从选项里消失。想问的都问完，就可以跟她道别了。）{/color}{/size}"

label tree_auntie_menu:
    menu:
        # ---- 改稿（作者润色 2026-12-02，文档「第一章开头：家门口到大婶（现稿）」），旧稿注释在下面 ----
        # [改稿前] "“今天村里有什么热闹？”" if "auntie.q.fun" not in visited:
        "“今天不是一年一度的节庆吗，村里有什么热闹？”" if "auntie.q.fun" not in visited:
            $ visited.add("auntie.q.fun")
            "“码头上比钓鱼呢！”她朝海那边一指，“一年一回，一帮大老爷们坐成一排，比谁能把鱼王钓上来。”“年年钓不上来，年年比。我家那口子也在里头凑数。”"
            # ---- 改稿（下午主干和热点 2026-12-01），旧稿注释在下面 ----
            # [改稿前] $ revealed.add("village_dock")
            # [改稿前] "{size=-6}{color=#9a8f7e}（地图上标出了：码头）{/color}{/size}"
            # 节点地图（2026-12-02）：大婶说起的地方不再直接画上地图, 要自己走过去
            # [改稿前] $ revealed.add("village_dock")
            $ hot("village_dock")
            jump tree_auntie_menu

        # ---- 改稿（下午主干和热点 2026-12-01），旧稿注释在下面 ----
        # [改稿前] "“哈根老头还在带民兵吗？”" if "auntie.q.hagen" not in visited:
            # [改稿前] $ visited.add("auntie.q.hagen")
            # [改稿前] "“带着呢！膝盖都那样了，还天天往空地上跑。”“现在是贝克林替他吼人。今天下午他们还在民兵空地上练着，说是晚上要给节庆站岗。”"
            # [改稿前] $ revealed.add("village_militia")
            # [改稿前] "{size=-6}{color=#9a8f7e}（地图上标出了：民兵空地）{/color}{/size}"
        # 主干第一步：伊斯平此刻最会问的一句。回答里带出哈根（原来是问哈根带出贝克林, 整改方案 2.1(c)）。
        # 两个 flag 都记：家里窗口那句“领头那一声听得出来是她”看 auntie.q.hagen
        # ---- 改稿（作者润色 2026-12-02，文档「第一章开头：家门口到大婶（现稿）」），旧稿注释在下面 ----
        # [改稿前] "“贝克林呢？”" if "auntie.q.becklin" not in visited:
        "“我兄弟贝克林呢？”" if "auntie.q.becklin" not in visited:
            $ visited.add("auntie.q.becklin")
            $ visited.add("auntie.q.hagen")
            # 第一次听到她的名字, 心声交代她是谁（改稿 04 把大树下那句删了）。【待润色】
            # ---- 改稿（作者润色 2026-12-02，文档「第一章开头：家门口到大婶（现稿）」），旧稿注释在下面 ----
            # [改稿前] "{think}贝克林。从小一块儿长大的，一块儿偷船、一块儿挨揍的那个。{/think}"
            "{think}贝克林。这个小丫头片子是你的发小，你们一起干了很多……破事。{/think}"
            # 下面是原来哈根那一问的回答, 换了个顺序（作者的句子）。【待润色】
            # ---- 改稿（作者润色 2026-12-02，文档「第一章开头：家门口到大婶（现稿）」），旧稿注释在下面 ----
            # [改稿前] "“在民兵空地上吼人呢！”“哈根老头膝盖都那样了，还天天往空地上跑，现在是她替他吼。今天下午他们还在练着，说是晚上要给节庆站岗。”"
            "“在民兵空地上吼人呢！”"
            "“哈根这老家伙膝盖都那样了，还天天往空地上跑，现在全靠贝克林帮他撑着。今天下午他们还在练着，说是晚上要给节庆站岗。”"
            # 节点地图（2026-12-02）：大婶说起的地方不再直接画上地图, 要自己走过去
            # [改稿前] $ revealed.add("village_militia")
            $ hot("village_militia")
            jump tree_auntie_menu

        "“今年谁领唱？”" if "auntie.q.singer" not in visited:
            $ visited.add("auntie.q.singer")
            # 广场上就不再问一遍（square_auntie 的同一问用这个 flag 藏掉）
            $ visited.add("square.auntie.singer")
            $ visited.add("rumor.lute")
            # ---- 改稿（07），旧稿注释在下面 ----
            # [改稿前] "“渔夫家老大。这两年，都是他带着唱的。”“他？他跟我学了三天琴就跑去打鱼了。”“嗯。你走了以后，他又自己捡起来了。”她朝广场那边努了努嘴，“这会儿在台子边上拧琴呢。”"
            "“渔夫家老大。这两年，都是他带着唱的。”"
            # ---- 改稿（作者润色 2026-12-02，文档「第一章开头：家门口到大婶（现稿）」），旧稿注释在下面 ----
            # [改稿前] "“他？”你停下剔鱼刺的手，“跟我学了三天琴就跑去打鱼的那个？”"
            "“他？”你停下剔鱼刺的手，“跟我学了三天琴就无聊跑去打鱼的那个？”"
            # ---- 改稿（作者润色 2026-12-02，文档「第一章开头：家门口到大婶（现稿）」），旧稿注释在下面 ----
            # [改稿前] "“嗯。你走了以后，他又自己捡起来了。”她拿篮子碰了碰你的胳膊，“听。又在拧那根弦了。”"
            "“嗯。你走了以后，他又自己捡起来了。”她拿篮子碰了碰你的胳膊，“当然，比较糟糕。你可能还能听到他在那拧琴。”"
            # ---- 改稿（下午主干和热点 2026-12-01），旧稿注释在下面 ----
            # [改稿前] $ revealed.add("village_fire")
            # [改稿前] "{size=-6}{color=#9a8f7e}（地图上标出了：广场）{/color}{/size}"
            # 节点地图（2026-12-02）：大婶说起的地方不再直接画上地图, 要自己走过去
            # [改稿前] $ revealed.add("village_fire")
            $ hot("village_fire")
            jump tree_auntie_menu

        # 常驻：她催你先回家
        # ---- 改稿（开场改成自家门口 2026-11-29），旧稿注释在下面 ----
        # [改稿前] "“不耽误您了，我先回家放东西。”":
            # [改稿前] "“去吧去吧。晚上广场见！”她挎着篮子，往大树那边去了。"
        # 【待写】谁在帮你打扫（屋里地板干净那句埋的）
        "“我家是谁在帮着扫？”" if "auntie.q.sweep" not in visited:
            $ visited.add("auntie.q.sweep")
            # ---- 改稿（作者润色 2026-12-02，文档「第一章开头：家门口到大婶（现稿）」），旧稿注释在下面 ----
            # [改稿前] "【待写：大婶说是谁在帮你打扫】"
            "“大家轮着来啊，可不能让小伊斯平回来没地方住。”"
            jump tree_auntie_menu

        # ---- 改稿（下午主干和热点 2026-12-01），旧稿注释在下面 ----
        # [改稿前] "“不耽误您了，您忙去吧。”":
            # [改稿前] "“去吧去吧。晚上广场见！”她挎着篮子，往广场那边去了。【待润色】"
        # 新手教程（作者 2026-12-02）：四个都问完才出现。菜单不会空：没问完时至少剩一个问题
        "“不耽误您了，您忙去吧。”" if all(f in visited for f in ("auntie.q.fun", "auntie.q.becklin", "auntie.q.singer", "auntie.q.sweep")):
            # 晒网场以前没人指路（整改方案 2.2）。【待润色】
            # ---- 改稿（作者润色 2026-12-02，文档「第一章开头：家门口到大婶（现稿）」），旧稿注释在下面 ----
            # [改稿前] "“去吧去吧。得空去晒网场转转，那帮老的念叨你一上午了。”"
            "“去吧去吧。得空也去晒网场转转，那帮老的念叨你一上午了。”"
            $ hot("village_netyard")
            "“晚上广场见！”她挎着篮子，往广场那边去了。"
    return

# 供奉：任何自然产物或者钱币都可以（作者已定）。所有检定 +1, 直到下次睡觉（blessed, night_bed 清掉）。
# 叙述不露数值（作者已定）。flag：这一天供过的标记（下午 altar.offer.day, 第二天早上 altar.offer.morning）
# 放什么从随身物品里挑（作者 2026-11-29；原来是固定的四个选项）。写法照山洞洞顶的壁龛（cave/top.rpy）
# 身上穿戴的、往后还用得着的东西不放（ALTAR_KEEP）；别的都能放, 放一件就少一件。效果都一样：所有检定 +1, 睡一觉就没了
label altar_offer(flag):
    call screen belongings(pick=True, only="items")
    $ picked = _return
    # 合上了：什么也没放
    if not isinstance(picked, str):
        return
    # 待润色：
    if picked in EQUIP_INFO or picked in ALTAR_KEEP:
        "你拿着它比划了一下，又收了回去。这个往后还用得着。"
        return
    $ lose_item(picked)
    $ visited.add(flag)
    $ blessed = True
    "你把东西搁在刻像前，和贝壳、干花摆在一块儿。站起身时，手脚轻快了不少。"
    return

# 不往大树下放的东西：装备（EQUIP_INFO 里的）以外, 还有这些往后用得着的（2026-11-29, 候选）
define ALTAR_KEEP = {"treasure_map", "herb_note", "herb_book", "herb_recipes", "legendary_rod"}

# 第二天早上出发前也能来供奉（作者已定）。从 morning_farewell 调用
label altar_morning:
    "清早的大树下没人。刻像前多了几个带水珠的新贝壳。"
    menu:
        "放点东西上去" if "altar.offer.morning" not in visited:
            call altar_offer("altar.offer.morning")
        "摸一摸树皮就走":
            "树皮上沾着夜露，摸上去凉丝丝的。"
    return

# 切磋里“说话”（作者已定 2026-11-23）：提醒他注意呼吸。说完他稳住了架势, 不再闭眼乱抡（recruit_steady）
label spar_talk:
    menu (keep_page=True):
        "提醒他注意呼吸" if "spar.breath" not in talk_used:
            $ talk_used.add("spar.breath")
            $ recruit_steady = True
            "“喘气！别憋着，跟着呼吸走！”"
            # 作者的句子（2026-11-23）
            "你感觉新兵振作了起来，尝试调整呼吸，稳定架势。"
        "再冲他喊两句" if "spar.breath" in talk_used:
            "他已经稳住了，眼睛死死盯着你的棍子。"
        # 不说了：退回“说话”花掉的行动点
        "算了":
            $ ap += 1
    return None
