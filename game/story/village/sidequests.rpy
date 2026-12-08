# 第一章节庆白天的四条支线：骰子疑云、走了音的琴、鱼王（钓鱼大赛）、两只螃蟹。
# 骨架以 Claude Docs「第一章：节庆白天（骨架）」三到六为准；台词全是 Claude 的草稿, 待润色（作者 2026-11-23：全部先写进去看流程）。
# 入口在 afternoon.rpy（码头、广场、空地）、festival.rpy（晚上的骰子桌、唱歌）、night.rpy（夜聊、回家路上）、morning.rpy（第二天早上）。
#
# 写的 visited 标记：
#   dice.ev.kids / dice.ev.box / dice.ev.brag   骰子疑云的证据：孩子们那颗老是六的骰子 / 船上铁盒里另一副 / 他自己吹是跟小个子换的
#   dice.kids.seen / dice.kids.checked           看过孩子们玩骰子（回回是六）/ 仔细看过（成了才算证据 dice.ev.kids；市井【已知】直接算）
#   dice.kids.origin / .played / .got           问过骰子哪来的 / 自己掷过 / 骰子要到了手（2026-12-06 回填）
#   kids.scared / dock.kids.tale                威吓过孩子（成败都算, 之后不理你）/ 给孩子们讲过故事
#   sailor.c.* / sailor.dodge                   跟水手寒暄过 / 洞悉看出他拿螃蟹岔开话题（不用听大婶抱怨也能问手气）
#   sailor.met / sailor.left                    跟水手打过招呼 / 问过他手气, 他去了广场（船空了）
#   dice.box.tried                              翻过船上的渔网（成没成都只一次）
#   dice.private / dice.told                    私下找他换了骰子 / 告诉了贝克林（民兵把骰子收了）
#   dice.exposed / dice.turned / dice.turn.caught  晚上当众揭穿 / 拿他的骰子反过来赢他 / 换骰子被抓
#   lute.tuned / lute.taught / lute.teased      琴调好了 / 教他弹了一段 / 拿他打趣
#   fish.bait.known / fish.tip.drag / fish.tip.jump / fish.tip.dead / fish.tip.pick   钓鱼前打听到的
#   fish.tip.how                     渔夫教过什么时候收、什么时候放（2026-12-06）
#   fish.done                                   钓过鱼王（下午到此为止, 天黑了）
#   fish.landed / fish.released / fish.snapped / fish.escaped / fish.noshow / fish.wet   钓鱼王的结局
#   fish.helper                                 等鱼时跟渔夫或贝克林聊过（最后挣扎时能喊人搭把手）
#   fish.riddle / fish.riddle.won               晚上鲜鱼猜谜
#   crab.seen / crab.pinched / crab.ignored     半夜码头的两只螃蟹：碰上了 / 被夹过 / 没管
#   crab.got                         掏到了珍珠（之后供掉了也算）

# 水手拿螃蟹岔开话题时的洞悉被动（暗骰；作者 2026-11-26 定）
define SAILOR_INSIGHT_DC = 10

init python:
    # 骰子疑云：手上有几样像样的证据
    def dice_evidence():
        return sum(1 for k in ("dice.ev.kids", "dice.ev.box", "dice.ev.brag") if k in visited)

    # 他今晚还在出千：没被私下摆平、没被民兵收走骰子
    def dice_rigged():
        return "dice.private" not in visited and "dice.told" not in visited

# ========== 骰子疑云（骨架三） ==========
# 钩子：大婶抱怨她男人去年把修船钱输给了缺牙水手（afternoon.rpy 广场）；埃尔多的本子。（贝克林“手气好得邪门”那句 2026-11-28 删了：骰子是他今天才换的）
# 反转（候选）：他自己也不知道是灌铅的, 只当是“幸运骰子”。不做道德审判（作者已定）

# 骰子疑云的步子（作者 2026-11-23：原来听贝克林提一嘴、去码头两下就拿到骰子, 太快）：
#   ① 听说（大婶、贝克林、埃尔多的本子）→ ② 码头看孩子们玩, 回回是六 → ③ 借来看看（调查）才知道灌了铅
#   → ④ 问水手手气, 他不给看骰子, 去广场占桌子 → ⑤ 船空了才能翻渔网（调查）→ ⑥ 两样证据才能私下摊牌
#   （第三样证据：问他见没见过小个子, 他说骰子是跟小个子换的。只有在找吊坠时问得到）

# 码头：翻船上的渔网（调查）。他去了广场, 船上没人
label dice_boat:
    $ visited.add("dice.box.tried")
    call check_hint
    call do_check("investigation", 12, can_reroll=False)
    if _return["result"] == "success":
        $ visited.add("dice.ev.box")
        "你翻身上船，掀开船头那团湿漉漉的渔网。手往底下一探，碰着只铁盒。打开一看，里头躺着一副骰子，跟孩子们手里那颗一模一样。"
    else:
        "渔网底下全是腥臭的鱼鳞和断线头。你翻了一通，什么也没摸着。码头那头有人朝这边投来一眼，你只好赶紧跳下船。"
    return

# 问他手气：他吹自己运气好, 不给看骰子, 然后去广场占桌子（船空了）
label dice_sailor:
    if "rumor.dice" in visited:
        "“烤鱼摊那口子呗。”他拍了拍胸口衣袋，一脸得意，“手气来了，挡都挡不住。”"
    else:
        "“还能是什么，今天手气好，赢了烤鱼摊那口子呗。”他拍了拍胸口衣袋，一脸得意，“手气来了，挡都挡不住。”"
    menu:
        "“什么好运气，给我瞧瞧？”":
            "“运气哪有给人瞧的？瞧跑了算谁的。”他手掌往胸口一按，护得严严实实。"
        "“你就不怕大婶拿铲子来找你？”":
            "“愿赌服输。”他嘴上硬，眼睛倒是往广场那边瞟了一眼。"
    if current_node == "village_dock":
        $ visited.add("sailor.left")
        "他把梭子往渔网上一插，拍拍裤腿跳下船：“不跟你扯了，得去广场占个好座。晚上见！”他晃晃悠悠往广场去了。船头那堆渔网还敞着。"
    return

# 私下摊牌：至少两样证据（dock_sailor 里）
label dice_private:
    $ visited.add("dice.private")
    "他脸上的笑停住了。"
    "“灌……灌铅？”"
    "他半信半疑地从兜里摸出那颗骰子，往木板上一扔。六。捡起来再扔。还是六。"
    "周围静了一瞬。"
    "“妈的，”他低声骂了一句，“我说今儿怎么邪门。”"
    "他左右飞快扫了一圈，确认没人往这边看，一把把骰子塞进你手里：“这玩意儿你拿着，别往外说。晚上我换正经的。”"
    $ gain_item("loaded_dice")
    "“那大婶家的钱呢？”"
    "他脸一垮，半天才从牙缝里挤出一句：“……还，我还行了吧。”"
    return

# 空地：告诉贝克林。民兵晚上把他的骰子收了；拿不到骰子
label dice_tell_becklin:
    $ visited.add("dice.told")
    "“缺牙那家伙的骰子有问题，回回都是六。”"
    "“又是他？”贝克林把短棍往肩上一扛，“行，晚上我带人去收了。”她瞥你一眼，“还是那么爱管闲事。”"
    return

# 晚上广场的骰子桌：按下午做过什么分支（festival.rpy 的 fest_dice 先调用它）。
# 返回 True 表示已经处理完了（桌子散了 / 揭穿了 / 反赢了）, 不再进原来的四种玩法
label dice_night:
    if "dice.told" in visited:
        $ visited.add("fest.dice")
        "骰子桌那边冷冷清清。缺牙水手蹲在墙根生闷气，见你路过，冲你嚷了一嗓子：“都怪你，伊斯平！好好一个节！”"
        return True
    if not dice_rigged() or dice_evidence() == 0:
        return False
    # 他在出千, 而你知道（下午至少找到一样像样的证据）
    menu:
        "缺牙水手冲你晃了晃手里的骰子。"

        "当众揭穿他":
            jump dice_expose
        "{color=#e8c170}【已知】{/color}拿他的骰子反过来赢他" if "dice.ev.box" in visited or "dice.ev.brag" in visited:
            jump dice_turn
        "先看看再说":
            return False

# 当众揭穿：出示证据（作者已定：不用 timer, 也不用完整的推理问卷；普通菜单, 找到的证据各是一个选项）
label dice_expose:
    $ visited.add("fest.dice")
    $ dice_shown = 0
    $ dice_shown_set = set()
    "“他出千！”"
    # ---- 改稿（16），旧稿注释在下面 ----
    # [改稿前] "满桌的人都愣了。缺牙水手一拍桌子：“凭什么？”"
    # 2026-12-06 作者：“拿孩子的东西说我？”挪到拿出孩子们那颗骰子之后（没拿那颗的人, 这句接不上）
    # [改稿前] "满桌的人都愣了。缺牙水手拍桌：“拿孩子的东西说我？你问问，这桌上谁见我用过那颗？”"
    # 待润色：
    "满桌的人都愣了。缺牙水手一拍桌子：“凭什么？”"

label dice_expose_menu:
    menu:
        "拿出证据："

        "孩子们那颗老是六的骰子" if "dice.ev.kids" in visited and "kids" not in dice_shown_set:
            $ dice_shown_set.add("kids")
            $ dice_shown += 1
            "你把孩子们那颗骰子往桌上一扔。六。周围人抢着试，回回都是六。起哄声一下子变成了交头接耳。"
            "缺牙水手又一拍桌子：“拿孩子的东西说我？你问问，这桌上谁见我用过那颗？”"
        "他船上铁盒里的那一副" if "dice.ev.box" in visited and "box" not in dice_shown_set:
            $ dice_shown_set.add("box")
            $ dice_shown += 1
            "“他船头渔网底下还藏着一副，一模一样。”"
            "缺牙水手的脸白了半分。"
        "下午他亲口说的，骰子是跟外乡小个子换的" if "dice.ev.brag" in visited and "brag" not in dice_shown_set:
            $ dice_shown_set.add("brag")
            $ dice_shown += 1
            "“下午他亲口说的，这颗‘幸运骰子’是拿故事跟外乡小个子换的。”"
            "他脸色一变，手猛地往兜里一缩。"
        "就这些了":
            jump dice_expose_end
    if dice_shown >= 2:
        jump dice_expose_end
    jump dice_expose_menu

label dice_expose_end:
    if dice_shown == 1:
        call check_hint
        call do_check("persuasion", 12, can_reroll=False)
        if _return["result"] != "success":
            "“就这？”缺牙水手把骰子揣回兜里，“一颗骰子能说明什么。”"
            "大家看看你，又看看他，慢慢散回了桌边。"
            return True
    elif dice_shown == 0:
        "“拿不出东西来就别瞎嚷嚷！”"
        "满桌的人笑成一片。"
        return True
    # ---- 改稿（16），旧稿注释在下面 ----
    # [改稿前] $ visited.add("dice.exposed")
    # [改稿前] "缺牙水手瞪着那颗骰子，半天说不出话。"
    # [改稿前] "“妈的，我说怎么回回是六！”"
    # [改稿前] "“老规矩！”有人喊，“出千双倍！”"
    $ visited.add("dice.exposed")
    # 16：证据只够逼他交出正在用的那颗；当众试骰才定案
    "大婶家那口子一把按住水手要往回缩的手腕：“别急着收。就试你手里这颗。”"
    "骰子在碗底滚了几圈。六。他换只手。还是六。第三回，大伙都凑近了。大婶家那口子捏起骰子，掂了掂，又把自己那颗放在掌心一比。“你自己掂掂。”缺牙水手没伸手。"
    "“老规矩！”有人喊，“出千双倍！”"
    "他骂骂咧咧地把钱袋倒了个底朝天。大婶家那口子一把抓起自己那份，乐得直搓手。"
    "灌了铅的骰子被扔到你面前：“你揭的，归你。”"
    $ gain_item("loaded_dice")
    return True

# 拿他的骰子反过来赢他：趁他不注意换骰子（巧手）。赢了拿大钱、骰子归你；被抓就是你赔双倍
label dice_turn:
    $ visited.add("fest.dice")
    if not has_item("coins", DICE_BET):
        "你摸了摸钱袋，空的。还是算了。"
        return True
    call check_hint
    call do_check("sleight_of_hand", 12, can_reroll=False)
    if _return["result"] == "success":
        $ visited.add("dice.turned")
        "他掷完一把，你借着递酒碗，指尖一扣，把他那颗骰子换进了自己掌心。"
        "轮到你掷。六。再掷。还是六。"
        "缺牙水手的眼珠子瞪得滚圆，嘴张了张，到底没敢吭声。"
        $ gain_item("coins", DICE_BET * 3)
        $ gain_item("loaded_dice")
    else:
        $ visited.add("dice.turn.caught")
        "骰子还没扣稳，先从你指缝里滑了出来，在桌上骨碌碌滚了两圈。"
        "“出千！双倍！”这回拍桌子的是他。"
        $ pay_coins(DICE_BET * 2)
    return True

# ========== 走了音的琴（骨架五） ==========
# 调琴的是渔夫家大儿子：这几年替你领唱的人, 琴是借来的, 越调越走音（作者已定）
label lute_son:
    if "lute.son.met" not in visited:
        $ visited.add("lute.son.met")
        "他抬头看见你，脸上松了口气：“伊斯平！来得正好，这玩意儿到底哪根不对？”"
        "他小时候跟在你屁股后头学琴，学了三天就嫌闷跑去打鱼了。没想到你走了这两年，反倒是他硬着头皮撑起了领唱。"
    else:
        "渔夫家的大儿子还抱着那把琴，见你过来，苦着一张脸。"

label lute_son_menu:
    $ tag_tune = check_tag("performance", 10)
    menu:
        "帮他调" if "lute.tuned" not in visited:
            "你接过琴，先拨了一遍。"
            # 演奏小游戏“靠耳朵学”的低难度版：听一遍标准音, 找出走音的那根弦。点“不弹了”改成表演检定
            call perform("tune", by_ear=True)
            if _return["result"] == "cancel":
                call check_hint
                call do_check("performance", 10, can_reroll=False)
            if _return["result"] == "success":
                $ visited.add("lute.tuned")
                "你拧了两圈弦轴，再一拨，音正了。"
                # ---- 改稿（13），旧稿注释在下面 ----
                # [改稿前] "“神了！”他抢过琴，乱弹了几下，“可恶，我从中午拧到现在！”"
                "“神了！”他抢过琴，乱弹了几下，“可恶，我从中午拧到现在！”"
                "调准后，他一口气把第一段弹了下来。到副歌前，左手卡了一下。"
                "“就是这儿。光唱没事，一换把位，嘴就跟不上了。”"
            else:
                "越拧越怪，弦发出几声惨叫。他笑骂了一句：“行了，你也手生。”"
                "“再来一遍。”"
            jump lute_son_menu

        "让他再唱一遍，你只看他的左手" if "lute.tuned" in visited and "lute.taught" not in visited:
            $ visited.add("lute.taught")
            "你把他的小指往里挪了一格。他又弹一遍，这回顺过去了，低头盯着那根指头乐了半天。"
            "“晚上你要帮着弹，看那堆柴就行。头一根大柴烧塌了再起头，早了后排全在抢鱼，没人听。”"
            jump lute_son_menu

        "“正好我听听，这几年，你咋唱的？”" if "lute.how" not in visited:
            $ visited.add("lute.how")
            "“哪有什么讲究。头一根大柴塌了再起，不然大伙全在烤鱼摊挤着。老人们气短，第二段稍微带快点——反正到副歌他们自己就会跟着吼，你嗓门压不住的。”"
            "你走的时候，台下还没这么乱。"
            jump lute_son_menu

        "拿他打趣" if "lute.teased" not in visited:
            $ visited.add("lute.teased")
            "“你这哪是调琴，你这是在掐猫脖子。”"
            "他干脆把琴往你怀里一塞：“你行你来。”"
            jump lute_son_menu

        "不管他，走开":
            return
    return

# ========== 鱼王（骨架四） ==========
# 参考 RD 的奔鸟和无毛狼, 只学道理不搬零件。只有伊斯平的察觉 DC 10 是作者定的, 其余数值候选（骨架“数值”表）。
# 很花时间：钓完天就黑了（作者已定）。没有游戏结束, 不需要存档重来
define FISH_STRENGTH = 8
define FISH_DARK_ROUND = 5
# 线：0 稳 → 1 竿尖弯了 → 2 线在发响 → 3 手心被勒得生疼 → 4 断
define FISH_LINE_TEXT = ["线还稳。", "竿尖弯了下去。", "线在发响。", "手心被线勒得生疼。"]

default fish_str = 8
default fish_line = 0
default fish_round = 0
default fish_spot_ok = False
default fish_bait_good = False
default fish_last_done = False
default fish_act = None

init python:
    # 它这回合做什么：按力气分档抽（骨架：狂暴 往礁石冲/往下沉；拉锯 要跳/装死/歇口气；疲了 歇口气/装死）
    def fish_pick():
        if fish_str >= 6:
            pool = ["charge", "dive"]
        elif fish_str >= 4:
            pool = ["jump", "dead", "rest"]
        else:
            pool = ["rest", "dead"]
        return renpy.random.choice(pool)

    FISH_STR_TEXT = [(6, "水下那东西凶得很，竿子一下一下往海里沉。"),
                     (4, "它跟你拉起了锯，线一会儿松，一会儿绷得死紧。"),
                     (1, "它的劲儿泄了大半，拖得越来越慢。"),
                     (0, "它终于翻着白肚皮，浮上了水面。")]

    def fish_str_text():
        for th, t in FISH_STR_TEXT:
            if fish_str >= th:
                return t
        return FISH_STR_TEXT[-1][1]

    # 三条线索：听（线的声音）、看（竿尖、水面、线；天黑以后没有）、手上（竿的分量）
    FISH_CLUES = {
        "charge": ("线绷得尖声直响。", "线斜着往左切水。", "一股劲猛往左拽。"),
        "dive":   ("线低低地嗡嗡响。", "竿尖一寸寸往下弯。", "手上死沉。"),
        "jump":   ("嗡嗡声忽然停了。", "前面水面鼓起个包。", "手上一空。"),
        "dead":   ("一点动静也没有。", "线垂着不动。", "沉得像挂底了。"),
        "rest":   ("只剩风吹过线的响声。", "线松松地斜着。", "竿头一松，鱼还挂在线上。"),
    }
    FISH_NAME = {"charge": "它要往礁石冲", "dive": "它在往下沉", "jump": "它要跳了", "dead": "它在装死", "rest": "它在歇口气"}
    # 认出它在干什么时，【已知】或被动生存检定成功的完整念头。和 FISH_TABLE 里力气 -1 的那一项对上
    # 不知道诀窍时, 每回合被动生存检定的难度（作者 2026-12-06）
    FISH_HOW_DC = 14
    FISH_HOW = {
        "charge": "它正拼命往礁石那边钻，现在硬拽只会把线绷断，你得先放线。",
        "dive":   "它在底下死命往下沉，你现在不能乱拉，只能先稳住竿子跟它耗。",
        "jump":   "看这架势它要跳出水面了，你得赶紧松一把线，免得线直接绷断。",
        "dead":   "它八成是在水底下装死，你别急着扯，稳住竿子等它自己憋不住。",
        "rest":   "水底下的力道终于松下来了，你正好趁它歇气往回收线。",
    }
    # 问过谁, 对应的线索出现时多一句解释（笔记里的解读规则）
    FISH_RULES = {
        "charge": ("fish.tip.drag", "渔夫们说过：它往礁石冲的时候，线是斜着切水的。"),
        "jump":   ("fish.tip.jump", "老人说过：它要跳之前，线会先静一下，水面鼓个包。"),
        "dead":   ("fish.tip.dead", "孩子们说过：它装死的时候，就跟挂在石头上一样。"),
    }

    # 收 / 放 / 稳住 的结果（骨架的表）。返回 (力气变化, 线变化, 特殊)。特殊："tangle" 缠住、"dive_again" 下回合还是沉
    # 2026-12-06 作者：选错就让线变紧, 力气不再往回涨（原来选错会 +1 力气, 涨回 6 又回到“凶得很”, 像回到第一步）
    # [改稿前] "dive":   {... "give": (0, 0, "dive_again") ...}
    # [改稿前] "dead":   {... "give": (1, 0, None) ...}
    # [改稿前] "rest":   {... "give": (1, 0, None), "hold": (1, 0, None)}
    FISH_TABLE = {
        "charge": {"reel": (0, 1, None), "give": (-1, 0, None), "hold": (0, 0, "tangle")},
        "dive":   {"reel": (0, 1, None), "give": (0, 1, "dive_again"), "hold": (-1, 0, None)},
        "jump":   {"reel": (0, 2, None), "give": (-1, 0, None), "hold": (0, 1, None)},
        "dead":   {"reel": (0, 1, None), "give": (0, 1, None), "hold": (-1, 0, None)},
        "rest":   {"reel": (-1, 0, None), "give": (0, 1, None), "hold": (0, 1, None)},
    }

# 码头“我能试试吗”→“现在就去”从这里进。竿子跟渔夫借, 一定借得到（作者已定）
label fish_start:
    $ visited.add("fish.done")
    $ fish_str = FISH_STRENGTH
    $ fish_line = 0
    $ fish_round = 0
    $ fish_last_done = False
    $ fish_spot_ok = False
    $ fish_bait_good = False
    $ fish_kids_watch = False
    nvl clear
    "你扛着借来的旧竹竿往礁石走。"

    # 一、去哪儿钓
    call check_hint
    $ tag_gull = check_tag("perception", 10)
    $ tag_judge = check_tag("nature", 12)
    menu:
        "去哪儿钓？"

        "渔夫们说的北边礁石那片" if "dock.fisher" in visited:
            $ fish_spot_ok = True
        "埃尔多脚下那片礁石" if "fishking.spot.eldo" in visited:
            $ fish_spot_ok = True
        "小时候和贝克林划船，见过它的那片水":
            "你记不太清了，只记得那片水比别处黑。"
            $ fish_spot_ok = True
        "看海鸥在哪片水上打转 [tag_gull]":
            call do_check("perception", 10, can_reroll=False)
            $ fish_spot_ok = _return["result"] == "success"
            if fish_spot_ok:
                "海鸥都绕着北边那片水转，一只都不肯落。"
            else:
                "海鸥到处都是，你看花了眼，随便挑了个地方。"
        "沿礁石看看潮水，自己挑一处 [tag_judge]":
            call do_check("nature", 12, can_reroll=False)
            $ fish_spot_ok = _return["result"] == "success"
        "码头边随便找个地方":
            $ fish_spot_ok = False

    # 饵：大婶说的饵咬得死, 上钩时不用检定；普通鱼饵上钩时要检定一次
    if "fish.bait.known" in visited:
        $ fish_bait_good = True
        "你跑去大婶摊上讨了几只活虾，挂上了钩。"
    else:
        "你从渔夫的桶里抓了一把碎鱼，挂上了钩。"

    # 二、开场：心态选项, 不影响数值
    "你在礁石上坐下，甩出线。浮漂落在浪尖上，一沉一浮。"
    menu:
        "对着海面哼两句曲子。":
            "你随口哼起在酒馆里学来的小调，哼到一半忘了词，只好接着胡乱吹起口哨。"
        "想起小时候和贝克林偷划船出来找它。":
            "那时候你们俩连桨都划不齐，鱼影还没见着，破木船倒先灌进了半舱海水。"
        "暗骂自己傻，二十出头了还跟一条鱼较劲。":
            "你嘴上骂着自己犯傻，两只手却还是把竹竿攥得死紧。"

    # 三、等它：午后、日头偏西、黄昏, 每个时段一拨人路过
    call fish_wait_kids
    call fish_wait_fishers
    call fish_wait_becklin

    if not fish_spot_ok:
        $ visited.add("fish.noshow")
        "太阳一点点沉进了海里。浮漂一动不动。"
        "它好像不在这儿。"
        "收网回来的渔夫拍了拍你的肩膀：“别灰心，我们钓了一辈子也没钓着。”"
        jump fish_dusk
    jump fish_bite

label fish_wait_kids:
    nvl clear
    "日头正毒。几个孩子顺着石阶摸过来，蹲在你身后看热闹，叽叽喳喳。"
    menu:
        # 威吓过孩子们, 他们不过来（2026-12-06）
        "跟他们聊" if "kids.scared" in visited:
            "孩子们远远站着，不肯过来。"
        "跟他们聊" if "kids.scared" not in visited:
            if "fish.tip.dead" not in visited:
                $ visited.add("fish.tip.dead")
                "“鱼王可会装死了！”一个孩子比画着，“装死的时候，线不动，跟挂在石头上一样！”"
            else:
                "“你肯定钓不上来！”“我赌他钓不上来！”"
            if "dice.kids.seen" not in visited:
                "一个孩子在你脚边掷骰子玩，回回都是六。“缺牙叔叔给的幸运骰子！”"
                $ visited.add("dice.kids.seen")
            menu:
                "托他们帮你盯着浮漂":
                    $ fish_kids_watch = True
                    "“放心吧，浮漂一动我们就喊！”"
                "让他们别吵":
                    pass
        "盯着浮漂":
            "浪头推着浮漂晃了两下。水面静悄悄的。"
    return

label fish_wait_fishers:
    nvl clear
    "日头偏西，海面泛起一层刺眼的白光。收网回来的渔夫们扛着篓子从身后经过。"
    menu:
        "跟他们聊":
            $ visited.add("fish.helper")
            if "fish.tip.drag" not in visited:
                $ visited.add("fish.tip.drag")
                "“它往礁石冲的时候，线是斜着切水的，”大胡子停下脚，“那家伙精得很，专门往石缝里钻。”"
            else:
                "“去年我可是都快把它拖到礁石边上了，眼看着抄网都要扣下去了，谁想到它尾巴一甩，线啪地就断了。”他冲你撇撇嘴，“就你？还嫩着呢。”"
            if "rumor.crab" not in visited:
                $ visited.add("rumor.crab")
                "缺牙水手跟在后面，又在吹他半夜看见两只大螃蟹打架的事。“别听他吹。”渔夫们说。"
        "盯着浮漂":
            "浮漂在水面一晃一晃，半天没动静。"
    return

label fish_wait_becklin:
    nvl clear
    "天边压下一层橘红。贝克林巡逻路过，双手抱胸停在你后头。"
    $ fish_dusk_watch = False
    menu:
        "跟她聊":
            $ visited.add("fish.helper")
            "“还记得吗？有一回它装死，把咱俩骗得在船上干坐了一下午。”"
            if "spar.done" in visited and "spar.lost" in visited:
                "“下午输给新兵，这会儿想靠鱼王找场子？就你这身板，别反被鱼拖下海。”"
            else:
                "“钓不上来，晚上别蹭饭。”"
        "盯着浮漂":
            $ fish_dusk_watch = True
            "你死盯着浮漂，眼都不敢眨。"
    return

# 它在黄昏咬钩：盯着浮漂（或孩子们替你盯着）才稳稳上钩；大婶的饵不用检定, 普通饵过伊斯平察觉 DC 10（作者已定）
label fish_bite:
    nvl clear
    "浮漂猛地一沉，整根消失在水面下。"
    $ hasty = True
    if fish_dusk_watch or fish_kids_watch:
        if fish_kids_watch and not fish_dusk_watch:
            "“动了！动了！”孩子们尖叫起来。"
        if fish_bait_good:
            $ hasty = False
        else:
            call do_check("perception", 10, can_reroll=False, auto_wait=1.5)
            $ hasty = _return["result"] != "success"
    if hasty:
        "你仓促一提竿，鱼线瞬间绷得死紧。"
        $ fish_line = 1
    else:
        "你手腕一抖，稳稳把竿一提。钩子吃进了肉里。"
    $ play_music(MUSIC_BATTLE, fade=1.0)

# 四、遛鱼：每回合 叙述（力气 + 听/看/手上）→ 伊斯平察觉 DC10 自动掷, 成了心声说破 → 收 / 放 / 稳住 / 情报和冒险的做法
label fish_round_start:
    $ fish_round += 1
    if fish_act != "dive_again":
        $ fish_act = fish_pick()
    else:
        $ fish_act = "dive"
    $ hear, see, hand = FISH_CLUES[fish_act]
    nvl clear
    $ fish_str_line = fish_str_text()
    "[fish_str_line]"
    "[hear]"
    if fish_round < FISH_DARK_ROUND:
        "[see]"
    elif fish_round == FISH_DARK_ROUND:
        "天暗下来了，水面上什么也看不清。"
    "[hand]"
    # 2026-12-06 作者：问来的说法不在钓鱼时提醒, 要玩家自己记住。旧稿注释在下面
    # [改稿前] if fish_act in FISH_RULES and FISH_RULES[fish_act][0] in visited:
    # [改稿前]     $ fish_rule = FISH_RULES[fish_act][1]
    # [改稿前]     "（[fish_rule]）"
    call do_check("perception", 10, can_reroll=False, auto_wait=1.0)
    if _return["result"] == "success":
        $ fish_name = FISH_NAME[fish_act]
        "[fish_name]。"
    # 该怎么办（作者 2026-12-06）：山野游历的, 认出它在干什么就知道（【已知】）；
    # 其余情况过一次被动生存检定, 成败都显示；成功就连它在干什么一起知道。问渔夫学来的不在这里提醒, 要玩家自己记。【待润色】
    $ fish_how = FISH_HOW[fish_act]
    if _return["result"] == "success" and origin == "wilds":
        "{color=#e8c170}【已知】{/color}[fish_how]"
    else:
        $ fish_how_ok = passive_check("survival", FISH_HOW_DC)
        $ ptag = passive_tag("survival", fish_how_ok)
        if fish_how_ok:
            "[ptag]{think}[fish_how]{/think}"
        else:
            "[ptag]{think}水底下乱搅成一团，你一时实在摸不清它想干什么，也不知道该收还是该放。{/think}"
    $ fish_line_text = FISH_LINE_TEXT[min(fish_line, 3)]
    "[fish_line_text]"
    $ tag_yank = check_tag("athletics", 12)
    menu:
        "收线":
            $ fish_choice = "reel"
        "放线":
            $ fish_choice = "give"
        "稳住":
            $ fish_choice = "hold"
        "放一点再往外带" if fish_act == "charge" and "fish.tip.drag" in visited:
            $ fish_choice = "drag"
        "猛收一把 [tag_yank]" if fish_act == "rest":
            $ fish_choice = "yank"

    $ fish_special = None
    if fish_choice == "drag":
        $ fish_str -= 2
        "你先放出一截线，等它冲过了劲，再把它往外带。它被你带离了礁石。"
    elif fish_choice == "yank":
        call do_check("athletics", 12, can_reroll=False)
        if _return["result"] == "success":
            $ fish_str -= 2
            "你趁它歇气，猛地一收。它被拽出去好大一截。"
        else:
            $ fish_line += 1
            "你猛地一收，它却缓过劲来，线差点崩断。"
    else:
        $ d_str, d_line, fish_special = FISH_TABLE[fish_act][fish_choice]
        $ fish_str += d_str
        $ fish_line += d_line
        if d_str < 0:
            "它挣得没刚才那么凶了。"
        elif d_str > 0:
            "坏了，让它喘过气来了。"
        if d_line > 0:
            "鱼线一下子绷紧了。"
    if fish_special == "dive_again":
        $ fish_act = "dive_again"
        "线放出去一截，它反倒顺势往更深的地方扎了下去。"

    if fish_line >= 4:
        jump fish_snap
    if fish_special == "tangle":
        jump fish_tangle
    if fish_str <= 0:
        jump fish_belly
    if fish_str <= 3 and not fish_last_done:
        jump fish_last
    jump fish_round_start

# 缠住：它冲到了礁石边
label fish_tangle:
    "它一头扎进礁石缝，线死死卡住了。"
    $ tag_pull = check_tag("athletics", 12)
    $ tag_climb = check_tag("acrobatics", 12)
    $ tag_wait = check_tag("perception", 10)
    menu:
        "硬拉 [tag_pull]":
            call do_check("athletics", 12, can_reroll=False)
            if _return["result"] != "success":
                jump fish_snap
            "线从石缝里挣了出来。"
        # 听埃尔多说过礁石上缠着断线（原来是孩子们说的“石头底下是空的”, 那条 2026-11-28 删了）
        "绕到礁石另一边去解" if "fishking.spot.eldo" in visited:
            "你想起埃尔多提过的那几截断线，摸清了暗礁的走向，踩着石头绕过去，两下把线顺了出来。"
        "绕到礁石另一边去解 [tag_climb]" if "fishking.spot.eldo" not in visited:
            call do_check("acrobatics", 12, can_reroll=False)
            if _return["result"] != "success":
                $ visited.add("fish.wet")
                $ gain_exhaustion()
                "脚下青苔一滑，“扑通”一声，你整个人栽进了浅水里。爬上来时浑身直滴水，好在竿子还攥在手里。"
            else:
                "你踩着湿石头绕过去，把线解开了。"
        "等它自己游出来 [tag_wait]":
            call do_check("perception", 10, can_reroll=False)
            if _return["result"] != "success":
                $ fish_line += 1
                "你等得太久，线越绷越紧。"
            else:
                "线一松，它自己游了出来。"
    if fish_line >= 4:
        jump fish_snap
    jump fish_round_start

# 五、最后挣扎（力气降到 3 时, 只发生一次）
label fish_last:
    $ fish_last_done = True
    nvl clear
    "它拼尽最后一口气往暗礁猛冲，拽着你一步步滑向水边。"
    $ tag_jump = check_tag("athletics", 12)
    menu:
        "跳进浅水抓住它 [tag_jump]":
            call do_check("athletics", 12, can_reroll=False)
            if _return["result"] == "success":
                $ fish_str = 0
                "你扑进浅水里，一把抱住了它。"
            else:
                $ visited.add("fish.wet")
                $ gain_exhaustion()
                "你扑了个空，浑身湿透。它还挂在线上。"
                jump fish_round_start
        "喊人搭把手" if "fish.helper" in visited:
            $ fish_str = 0
            "“搭把手！”守在边上的渔夫和贝克林立刻冲过来，一个递抄网，一个死死扯住你的腰带。"
        "硬收" if fish_line < 2:
            $ fish_str = 0
            "你咬着牙一寸一寸地收。它终于没了力气。"
        "硬收（线已经在发响）" if fish_line >= 2:
            jump fish_snap
        "松手":
            $ visited.add("fish.escaped")
            "你松开了手。竿子一轻，它跑了。"
            jump fish_end
    jump fish_belly

# 六、翻白
label fish_belly:
    nvl clear
    "它翻着白肚皮浮了上来。很大，比你小时候吹牛比画的还要大上一圈。"
    $ tag_drag = check_tag("athletics", 12)
    menu:
        "自己拖上岸 [tag_drag]":
            call do_check("athletics", 12, can_reroll=False)
            if _return["result"] != "success":
                $ fish_str = 1
                "它尾巴一甩，又翻回了水里。"
                jump fish_round_start
            $ visited.add("fish.landed")
            "你咬牙把它拖上礁石。码头那边静了一拍，紧接着炸开了锅。"
            "鱼嘴边挂着好几只生锈的旧钩，最大那只是手打的铜钩，也不知在它嘴里挂了多少年。"
            "村长挤过人群，把那根黑亮的鱼竿塞进你手里：“归你了！管一年！”"
            $ gain_item("legendary_rod")
        # 仁慈放在你赢了以后（骨架）
        "拆下钩子，放它走":
            $ visited.add("fish.released")
            "你蹲下身，把钩子从它嘴里小心拆了下来。它在浅水里停了片刻，尾巴一甩，悄无声息地沉了下去。"
            "“它明年还在。”身后的渔夫说。"
    jump fish_end

label fish_snap:
    $ visited.add("fish.snapped")
    "“啪。”"
    "线断了。你握着空竿子，坐在礁石上。"
    jump fish_end

# ---- 改稿（白天不放节庆曲, 2026-12-02），旧稿注释在下面 ----
# [改稿前] label fish_end:
    # [改稿前] $ play_music(MUSIC_FESTIVAL, fade=2.0)
label fish_end:
    # 遛完鱼回到码头该放的（白天曲 + 环境音）；钓到天黑的, fish_dusk 进家时自然换成节庆曲
    $ music_resume(2.0)

# 九、天黑：贝克林在码头找到你, 直接接晚上那段（作者已定方向）。吊坠还没拿回来的话, 埃尔多照旧会在广场上找到你
label fish_dusk:
    nvl clear
    if "fish.wet" in visited:
        "你浑身湿透，牙齿打颤。"
    "天暗透了。贝克林沿着码头跑过来，老远就喊：“就知道你耗在这儿！快回去拿琴，要起篝火了！”"
    # 下午没去民兵空地：这是第一次见她（样子和叙旧共用 afternoon.rpy 的两段, 作者已润色）
    if "spar.done" not in visited:
        "她在你面前刹住脚，扶着膝盖喘了口气，抬头看你。"
        call becklin_looks
        call becklin_catchup
    $ visited.add("day.dusk")
    $ map_locked = True
    # [改稿前] call move_to("village_home")
    call move_to("village_home", hint=True)
    jump home_menu

# 鲜鱼猜谜（晚上广场的摊子）：一排鱼里认出最好的那条。下午跟渔夫们打听过挑鱼的门道, 就有【已知】
label fish_riddle:
    $ visited.add("fish.riddle")
    "广场边上摆着一排鲜鱼，谁挑出最好的那条，就送一串烤鱼。"
    menu:
        "哪条最好？"

        "个头最大的那条，鳞片亮闪闪的":
            "摊主一翻鳃：黑的。“死了三天了。”"
        "眼睛清亮、鳃红红的那条" if "fish.tip.pick" not in visited:
            $ visited.add("fish.riddle.won")
            "摊主竖起大拇指：“好眼力！”"
        "{color=#e8c170}【已知】{/color}眼睛清亮、鳃红红的那条" if "fish.tip.pick" in visited:
            $ visited.add("fish.riddle.won")
            "你照着渔夫说的，先看眼睛再翻鳃。摊主竖起大拇指：“好眼力！”"
        "肚子鼓鼓的那条":
            "一按，软塌塌的。“这条胀气了。”"
    if "fish.riddle.won" in visited:
        $ gain_item("grilled_fish")
    return

# ========== 两只螃蟹（骨架六） ==========
# 夜聊完沿着码头回家时撞见（night.rpy 的 night_end 调用）。全是叙述加检定, 不用战斗界面（作者已定）。
# 真相（作者已定）：东西不在螃蟹肚子里, 是一颗珍珠, 卡在两块礁石缝里, 它们在抢
label crab_night:
    $ visited.add("crab.seen")
    "礁石缝里窸窸窣窣响个不停。你停下脚步。"
    "两只海碗大的螃蟹正卡在石缝两边，钳子死死绞在一起，谁也不肯松。浪一退，缝里漏出一点冷光。"
    if "rumor.crab" in visited:
        "缺牙那家伙满嘴胡吹的，居然是真的？"
    "你刚跟贝克林喝完，脑袋也有点晕。"
    $ crab_easy = False
    $ tag_look = check_tag("perception", 10)
    $ tag_grab = check_tag("sleight_of_hand", 12)
    $ tag_fight = check_tag("athletics", 12)

label crab_menu:
    menu:
        "蹲下来看清楚 [tag_look]" if not crab_easy and "crab.looked" not in visited:
            $ visited.add("crab.looked")
            call do_check("perception", 10, can_reroll=False)
            if _return["result"] == "success":
                $ crab_easy = True
                # ---- 改稿（23），旧稿注释在下面 ----
                # [改稿前] "它们中间的石缝里，有一点东西一闪一闪的。"
                "亮点在左边那只肚皮底下。等它横过来，你就够得着。"
            else:
                "黑乎乎的，看不清。"
            jump crab_menu
        "伸手去掏" if crab_easy:
            "你瞅准它们扭打的空当，手一伸，把那点亮光抠了出来。"
        "趁它们打得凶，伸手去掏 [tag_grab]" if not crab_easy:
            call do_check("sleight_of_hand", 12, can_reroll=False)
            if _return["result"] != "success":
                $ visited.add("crab.pinched")
                "一只钳子夹住了你的手指。你疼得直甩手，手里却攥着个硬东西。"
            else:
                "你手一伸一缩，攥住了一个硬东西。"
        "扔点吃的把它们引开" if has_item("grilled_fish") or has_item("smoked_fish"):
            if has_item("grilled_fish"):
                $ lose_item("grilled_fish")
            else:
                $ lose_item("smoked_fish")
            "你扔了点鱼过去。两只螃蟹立刻丢下对方去抢。你慢慢把石缝里的东西掏了出来。"
        "下去跟它们打 [tag_fight]":
            call do_check("athletics", 12, can_reroll=False)
            if _return["result"] != "success":
                $ visited.add("crab.pinched")
                "你被夹了好几下，总算把它们赶开了。"
            else:
                "你三两下把它们拨到一边。"
        "不管，回家睡觉":
            $ visited.add("crab.ignored")
            "你摇摇头，接着往家走。"
            return
    # ---- 改稿（23），旧稿注释在下面 ----
    # [改稿前] "是一颗珍珠。卡在石缝里，被月光一照，一闪一闪的。"
    "你摊开手。掌心里滚着一颗湿漉漉的珍珠。"
    $ gain_item("pearl")
    # 早上码头看这个, 不看手里还有没有珍珠（珍珠可能已经供在大树下了, 2026-12-06）
    $ visited.add("crab.got")
    return

# 第二天早上去码头一趟（morning.rpy 调用）：拿珍珠给水手看, 或者被他问“看见没”
label crab_morning:
    "清早的码头上，缺牙水手正靠在船帮上打哈欠。"
    # 2026-12-06 作者：原来只看手里有没有珍珠, 掏到了又供在大树下的话会被当成没看见。改成看 crab.got, 旧稿注释在下面
    # [改稿前] if has_item("pearl"):
    if "crab.got" in visited and has_item("pearl"):
        menu:
            "拿珍珠给他看":
                "他盯着你掌心愣了一拍，猛地蹦起来，冲着旁边收网的渔夫大喊：“我就说吧！我就说吧！”"
                "几个渔夫面面相觑，一时没接上话。"
            "不吭声":
                "你冲他点点头，什么也没说。"
    # 掏到了, 但珍珠已经不在手里（供在大树下, 或者别处用掉了）。【Claude 补的, 待润色】
    elif "crab.got" in visited:
        "“昨晚看见没？”他冲你挤眼睛，“两只这么大的螃蟹。”"
        menu:
            "“看见了。石缝里还卡着颗珍珠。”":
                "他一拍大腿站了起来：“珍珠呢？！”"
                "“……没了。”"
                "他张着嘴愣了半天，气得直拍大腿：“我就说吧！你倒是留着给他们看啊！”旁边收网的渔夫们笑成了一团。"
            "不吭声":
                "你冲他点点头，什么也没说。"
    else:
        "“昨晚看见没？”他冲你挤眼睛，“两只这么大的螃蟹。”"
        "你揉了揉发胀的太阳穴。昨晚喝成那样，是不是真看见了，你也说不准。"
    return
