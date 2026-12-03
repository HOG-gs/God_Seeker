# 第一章节庆白天的四条支线：骰子疑云、走了音的琴、鱼王（钓鱼大赛）、两只螃蟹。
# 骨架以 Claude Docs「第一章：节庆白天（骨架）」三到六为准；台词全是 Claude 的草稿, 待润色（作者 2026-11-23：全部先写进去看流程）。
# 入口在 afternoon.rpy（码头、广场、空地）、festival.rpy（晚上的骰子桌、唱歌）、night.rpy（夜聊、回家路上）、morning.rpy（第二天早上）。
#
# 写的 visited 标记：
#   dice.ev.kids / dice.ev.box / dice.ev.brag   骰子疑云的证据：孩子们那颗老是六的骰子 / 船上铁盒里另一副 / 他自己吹是跟小个子换的
#   dice.kids.seen / dice.kids.checked           看过孩子们玩骰子（回回是六）/ 借来看过（成了才算证据 dice.ev.kids）
#   sailor.met / sailor.left                    跟水手打过招呼 / 问过他手气, 他去了广场（船空了）
#   dice.box.tried                              翻过船上的渔网（成没成都只一次）
#   dice.private / dice.told                    私下找他换了骰子 / 告诉了贝克林（民兵把骰子收了）
#   dice.exposed / dice.turned / dice.turn.caught  晚上当众揭穿 / 拿他的骰子反过来赢他 / 换骰子被抓
#   lute.tuned / lute.taught / lute.teased      琴调好了 / 教他弹了一段 / 拿他打趣
#   fish.bait.known / fish.tip.drag / fish.tip.jump / fish.tip.dead / fish.tip.pick   钓鱼前打听到的
#   fish.done                                   钓过鱼王（下午到此为止, 天黑了）
#   fish.landed / fish.released / fish.snapped / fish.escaped / fish.noshow / fish.wet   钓鱼王的结局
#   fish.helper                                 等鱼时跟渔夫或贝克林聊过（最后挣扎时能喊人搭把手）
#   fish.riddle / fish.riddle.won               晚上鲜鱼猜谜
#   crab.seen / crab.pinched / crab.ignored     半夜码头的两只螃蟹：碰上了 / 被夹过 / 没管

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
        "你跳上船，掀开那堆渔网。手往底下一探，摸到一只铁盒。盒子里躺着一副骰子，跟孩子们手里那颗一模一样。"
    else:
        "渔网底下全是鱼鳞和断线头。你翻了个遍，什么也没找到。码头那头有人朝这边看了一眼，你赶紧跳下了船。"
    return

# 问他手气：他吹自己运气好, 不给看骰子, 然后去广场占桌子（船空了）
label dice_sailor:
    "“大婶家那口子呗！”他得意地拍了拍胸口的口袋，“我今天手气旺，挡都挡不住。”"
    menu:
        "“什么好运气，给我瞧瞧？”":
            "“运气哪能给人瞧，瞧跑了怎么办？”他把口袋捂得紧紧的。"
        "“你就不怕大婶拿铲子来找你？”":
            "“愿赌服输！”他嘴上硬，眼睛倒是往广场那边瞟了一下。"
    if current_node == "village_dock":
        $ visited.add("sailor.left")
        "他把梭子往网上一插，跳下了船：“不跟你扯了，我得去广场占桌子。晚上见！”他晃晃悠悠地往广场那边去了。船上那堆渔网就那么摊着。"
    return

# 私下摊牌：至少两样证据（dock_sailor 里）
label dice_private:
    $ visited.add("dice.private")
    "他的笑僵在脸上。"
    "“灌……灌铅？”他从口袋里摸出骰子，往地上一扔。六。又扔一次。还是六。"
    "“妈的，我说怎么回回是六！”"
    "他左右看了看，把骰子塞进你手里：“这玩意儿你拿走，别跟别人说。晚上我用正经骰子。”"
    $ gain_item("loaded_dice")
    "“那大婶家的钱呢？”"
    "“……我还，我还还不行吗！”"
    return

# 空地：告诉贝克林。民兵晚上把他的骰子收了；拿不到骰子
label dice_tell_becklin:
    $ visited.add("dice.told")
    "“缺牙那家伙的骰子有问题，回回都是六。”“又是他？”她把棍子往肩上一扛，“行，晚上我带人去把他的骰子收了。”“你还是那么爱管闲事。”她嘴上这么说，倒是挺高兴的。"
    return

# 晚上广场的骰子桌：按下午做过什么分支（festival.rpy 的 fest_dice 先调用它）。
# 返回 True 表示已经处理完了（桌子散了 / 揭穿了 / 反赢了）, 不再进原来的四种玩法
label dice_night:
    if "dice.told" in visited:
        $ visited.add("fest.dice")
        "骰子桌那边冷冷清清的。缺牙水手的骰子让民兵收了，他蹲在一边生闷气。"
        "“都怪你，伊斯平！”他冲你嚷，“好好一个节！”"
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
    "满桌的人都愣了。缺牙水手拍桌：“拿孩子的东西说我？你问问，这桌上谁见我用过那颗？”"

label dice_expose_menu:
    menu:
        "拿出证据："

        "孩子们那颗老是六的骰子" if "dice.ev.kids" in visited and "kids" not in dice_shown_set:
            $ dice_shown_set.add("kids")
            $ dice_shown += 1
            "你把孩子们的骰子借来往桌上一扔。六。大家抢着试。回回都是六。"
            "起哄声变成了嘀咕声。"
        "他船上铁盒里的那一副" if "dice.ev.box" in visited and "box" not in dice_shown_set:
            $ dice_shown_set.add("box")
            $ dice_shown += 1
            "“他船上的渔网底下还藏着一副，一模一样。”"
            "缺牙水手的脸白了一下。"
        "他自己吹的：骰子是跟小个子换的" if "dice.ev.brag" in visited and "brag" not in dice_shown_set:
            $ dice_shown_set.add("brag")
            $ dice_shown += 1
            "“下午他自己说的，这颗幸运骰子是拿故事跟一个外乡的小个子换的。”"
            "他脸色一变。"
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
    "大婶家那口子把酒碗倒扣在水手手背前：“别收。就试你这颗。”"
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
        "他掷完一把，你借着递酒，把他那颗骰子扣进了自己手心。"
        "轮到你掷。六。再掷。还是六。"
        "缺牙水手的眼珠子都快瞪出来了，又不敢说。"
        $ gain_item("coins", DICE_BET * 3)
        $ gain_item("loaded_dice")
    else:
        $ visited.add("dice.turn.caught")
        "骰子还没扣稳，就从你指缝里掉了出来。"
        "“出千！双倍！”这回拍桌子的是他。"
        $ pay_coins(DICE_BET * 2)
    return True

# ========== 走了音的琴（骨架五） ==========
# 调琴的是渔夫家大儿子：这几年替你领唱的人, 琴是借来的, 越调越走音（作者已定）
label lute_son:
    if "lute.son.met" not in visited:
        $ visited.add("lute.son.met")
        "他抬头看见你，眼睛一亮：“伊斯平！你来得正好，这玩意儿到底哪根不对？”"
        # 2026-11-23（外部意见，作者认可）：他不是等你救场的人, 是你不在这几年撑着领唱的人。台词作者润色过（2026-11-24）
        "他小时候跟在你屁股后面学琴，结果学了三天就跑去打鱼了。没想到你走了以后，倒是他接替了你的任务，硬生生唱了两年。"
    else:
        "渔夫家的大儿子还抱着那把琴，冲你苦着脸。"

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
                "调准后，他一口气把第一段弹了下来。到副歌前，左手却停了一下。"
                "“就是这儿。光唱我能唱，手一换地方，嘴就得等它。”"
            else:
                "越调越怪。他笑骂了一句：“你也不行嘛！”"
                "“再来一次。”"
            jump lute_son_menu

        # ---- 改稿（13），旧稿注释在下面 ----
        # [改稿前] "调好以后教他弹一段" if "lute.tuned" in visited and "lute.taught" not in visited:
            # [改稿前] $ visited.add("lute.taught")
            # [改稿前] "你手把手教了他丰收之歌的头一句。他弹得磕磕绊绊，但学得起劲。"
            # [改稿前] "“再来一遍！再来一遍！”"
            # [改稿前] jump lute_son_menu
        "让他再唱一遍，你只看他的左手" if "lute.tuned" in visited and "lute.taught" not in visited:
            $ visited.add("lute.taught")
            "你把他的小指往里挪了一格。他又弹一遍。这回他唱过去了，自己还低着头盯着那根指头。"
            "“晚上要是跟我弹，先看那堆柴。第一根大柴塌下去再起。你听，后排这会儿连我说话都听不见，都抢鱼呢。”"
            jump lute_son_menu

        # 他比刚回来的你清楚村里人怎么唱（2026-11-23，外部意见）。台词作者润色过（2026-11-24）
        "“正好我听听，这几年，你咋唱的？”" if "lute.how" not in visited:
            $ visited.add("lute.how")
            "“等头一根大柴塌下去再起。早了，后头的人还在抢烤鱼。”他掰着手指头，“第二段别拖，老人们接不上气。副歌那句，大家爱跟着吼，你就放开唱。”"
            "你走的时候，还没有这些讲究。"
            jump lute_son_menu

        "拿他打趣" if "lute.teased" not in visited:
            $ visited.add("lute.teased")
            "“你这哪是调琴，你这是在杀猫。”"
            "他把琴往你怀里一塞：“你行你来。”"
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

    FISH_STR_TEXT = [(6, "水下那东西还凶得很，竿子一下一下往下拽。"),
                     (4, "它跟你拉起了锯，一会儿松一会儿紧。"),
                     (1, "它的劲儿小了，拖得越来越慢。"),
                     (0, "它翻着白肚皮浮了上来。")]

    def fish_str_text():
        for th, t in FISH_STR_TEXT:
            if fish_str >= th:
                return t
        return FISH_STR_TEXT[-1][1]

    # 三条线索：听（线的声音）、看（竿尖、水面、线；天黑以后没有）、手上（竿的分量）
    FISH_CLUES = {
        "charge": ("线的声音越来越尖。", "线斜着往左切开水面。", "一股劲儿往左拽。"),
        "dive":   ("线低低地嗡嗡响。", "竿尖一点点往下弯。", "手上沉甸甸的。"),
        "jump":   ("线忽然没了声音。", "水面鼓起一个包。", "手上一下子轻了。"),
        "dead":   ("什么声音也没有。", "线一动不动。", "像挂在了石头上。"),
        "rest":   ("线的声音平平的。", "线松松地斜着。", "轻，但还有分量。"),
    }
    FISH_NAME = {"charge": "它要往礁石冲", "dive": "它在往下沉", "jump": "它要跳了", "dead": "它在装死", "rest": "它在歇口气"}
    # 问过谁, 对应的线索出现时多一句解释（笔记里的解读规则）
    FISH_RULES = {
        "charge": ("fish.tip.drag", "渔夫们说过：它往礁石冲的时候，线是斜着切水的。"),
        "jump":   ("fish.tip.jump", "老人说过：它要跳之前，线会先静一下，水面鼓个包。"),
        "dead":   ("fish.tip.dead", "孩子们说过：它装死的时候，就跟挂在石头上一样。"),
    }

    # 收 / 放 / 稳住 的结果（骨架的表）。返回 (力气变化, 线变化, 特殊)。特殊："tangle" 缠住、"dive_again" 下回合还是沉
    FISH_TABLE = {
        "charge": {"reel": (0, 1, None), "give": (-1, 0, None), "hold": (0, 0, "tangle")},
        "dive":   {"reel": (0, 1, None), "give": (0, 0, "dive_again"), "hold": (-1, 0, None)},
        "jump":   {"reel": (0, 2, None), "give": (-1, 0, None), "hold": (0, 1, None)},
        "dead":   {"reel": (0, 1, None), "give": (1, 0, None), "hold": (-1, 0, None)},
        "rest":   {"reel": (-1, 0, None), "give": (1, 0, None), "hold": (1, 0, None)},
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
    "你扛着借来的竿子往外走。"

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
        "自己判断 [tag_judge]":
            call do_check("nature", 12, can_reroll=False)
            $ fish_spot_ok = _return["result"] == "success"
        "码头边随便找个地方":
            $ fish_spot_ok = False

    # 饵：大婶说的饵咬得死, 上钩时不用检定；普通鱼饵上钩时要检定一次
    menu:
        "用什么饵？"

        "大婶说的活虾" if "fish.bait.known" in visited:
            $ fish_bait_good = True
            "你跑去大婶摊上讨了几只活虾，挂上了钩。"
        "普通鱼饵":
            "你从渔夫的桶里抓了一把碎鱼，挂上了钩。"

    # 二、开场：心态选项, 不影响数值
    "你在礁石上坐下，把线甩了出去。浮漂在水面上一晃一晃。"
    menu:
        "对着海哼两句。":
            pass
        "想起小时候和贝克林偷划船出去找它。":
            pass
        "骂自己傻，二十出头的人了还跟一条鱼较劲。":
            pass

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
    "午后。几个孩子跑来看热闹，围着你叽叽喳喳。"
    menu:
        "跟他们聊":
            if "fish.tip.dead" not in visited:
                $ visited.add("fish.tip.dead")
                "“鱼王可会装死了！”一个孩子说，“装死的时候，线就跟挂在石头上一样！”"
            else:
                "“你肯定钓不上来！”“我赌他钓不上来！”"
            if "dice.kids.seen" not in visited:
                "一个孩子在你脚边掷骰子玩，回回都是六。“缺牙叔叔给的幸运骰子！”"
                $ visited.add("dice.kids.seen")
            menu:
                "托他们帮你盯着浮漂":
                    $ fish_kids_watch = True
                    "“包在我们身上！”"
                "让他们别吵":
                    pass
        "盯着浮漂":
            "浮漂一晃一晃。什么也没有。"
    return

label fish_wait_fishers:
    nvl clear
    "日头偏西。收网回来的渔夫们从你身后经过。"
    menu:
        "跟他们聊":
            $ visited.add("fish.helper")
            if "fish.tip.drag" not in visited:
                $ visited.add("fish.tip.drag")
                "“它往礁石冲的时候，线是斜着切水的，”大胡子说，“它总往礁石那边拖。”"
            else:
                "“去年老……差一点就钓上来了。”他们损了你两句，“你？还嫩着呢。”"
            if "rumor.crab" not in visited:
                $ visited.add("rumor.crab")
                "缺牙水手跟在后面，又在吹他半夜看见两只大螃蟹打架的事。“别听他吹。”渔夫们说。"
        "盯着浮漂":
            "浮漂一晃一晃。什么也没有。"
    return

label fish_wait_becklin:
    nvl clear
    "黄昏。贝克林巡逻路过，停下来看你。"
    $ fish_dusk_watch = False
    menu:
        "跟她聊":
            $ visited.add("fish.helper")
            "“还记得吗？那次它装死，骗了咱俩一下午。”"
            if "spar.done" in visited and "spar.lost" in visited:
                "“下午输给新兵，这会儿想靠鱼王挣回面子？你这身板，不是抓个鱼都成问题？”"
            else:
                "“钓不上来就别回家吃饭。”"
        "盯着浮漂":
            $ fish_dusk_watch = True
            "你盯着浮漂，连眼都不敢眨。"
    return

# 它在黄昏咬钩：盯着浮漂（或孩子们替你盯着）才稳稳上钩；大婶的饵不用检定, 普通饵过伊斯平察觉 DC 10（作者已定）
label fish_bite:
    nvl clear
    "浮漂猛地一沉。"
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
        "你仓促提竿，线一下子就绷紧了。"
        $ fish_line = 1
    else:
        "你稳稳提竿。钩子吃进去了。"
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
    if fish_act in FISH_RULES and FISH_RULES[fish_act][0] in visited:
        $ fish_rule = FISH_RULES[fish_act][1]
        "（[fish_rule]）"
    call do_check("perception", 10, can_reroll=False, auto_wait=1.0)
    if _return["result"] == "success":
        $ fish_name = FISH_NAME[fish_act]
        "[fish_name]。"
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
            "它的劲儿泄了一点。"
        elif d_str > 0:
            "它缓过来了。"
        if d_line > 0:
            "线又紧了。"
    if fish_special == "dive_again":
        $ fish_act = "dive_again"
        "它沉得更深了。"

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
    "它一头扎进了礁石缝里，线缠住了。"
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
            "你想起埃尔多说的那几截断线，知道该往哪边绕，两下就把线解开了。"
        "绕到礁石另一边去解 [tag_climb]" if "fishking.spot.eldo" not in visited:
            call do_check("acrobatics", 12, can_reroll=False)
            if _return["result"] != "success":
                $ visited.add("fish.wet")
                $ gain_exhaustion()
                "脚下一滑，你“扑通”一声掉进了水里。等你爬上来，线还在。"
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
    "它拼尽最后一口气往礁石冲，把你往水边拖。"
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
            "“搭把手！”渔夫们和贝克林冲过来，一个递抄网，一个拽住你的腰带。"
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
    "它翻着白肚皮浮了上来。好大。比你小时候想的还大。"
    $ tag_drag = check_tag("athletics", 12)
    menu:
        "自己拖上岸 [tag_drag]":
            call do_check("athletics", 12, can_reroll=False)
            if _return["result"] != "success":
                $ fish_str = 1
                "它尾巴一甩，又翻回了水里。"
                jump fish_round_start
            $ visited.add("fish.landed")
            "你把它拖上了礁石。码头那边一下子炸了锅。"
            # 七、拉上来以后：嘴边挂着陈年的鱼钩（候选；带不带去晒网场作者待定, 这里只写描述）
            "它的嘴边挂着好几只锈了的鱼钩，最大的一只是手打的铜钩。是村里人这些年失手留下的。"
            "村长挤过人群，把那根黑亮的鱼竿塞进你手里：“归你了！一年！”"
            $ gain_item("legendary_rod")
        # 仁慈放在你赢了以后（骨架）
        "拆下钩子，放它走":
            $ visited.add("fish.released")
            "你蹲下来，把钩子从它嘴里拆了下来。它在水里停了一会儿，一甩尾巴，沉了下去。"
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
    "天黑了。贝克林沿着码头跑过来：“就知道你在这儿！快回去拿琴，要点篝火了！”"
    # 下午没去民兵空地：这是第一次见她（样子和叙旧共用 afternoon.rpy 的两段, 作者已润色；这句【待润色】）
    if "spar.done" not in visited:
        "她在你跟前站定，喘着气。你这才看清她的样子。"
        call becklin_looks
        call becklin_catchup
    $ visited.add("day.dusk")
    $ map_locked = True
    call move_to("village_home")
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
            "你记得渔夫的话：看眼睛，看鳃。摊主竖起大拇指：“好眼力！”"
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
    "礁石边窸窸窣窣的。你停下脚步。"
    # ---- 改稿（23），旧稿注释在下面 ----
    # [改稿前] "两只大螃蟹，钳子对着钳子，在打架。"
    "两只螃蟹正卡在一条石缝两边，谁也不肯松钳。浪一退，缝里闪了一下。"
    if "rumor.crab" in visited:
        "缺牙那家伙说的，居然是真的？"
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
    return

# 第二天早上去码头一趟（morning.rpy 调用）：拿珍珠给水手看, 或者被他问“看见没”
label crab_morning:
    "清早的码头上，缺牙水手正在船上打哈欠。"
    if has_item("pearl"):
        menu:
            "拿珍珠给他看":
                "“我就说吧！”他一下子跳了起来，冲着渔夫们嚷，“我就说吧！”"
                "渔夫们哑口无言。"
            "不吭声":
                "你冲他点点头，什么也没说。"
    else:
        "“昨晚看见没？”他冲你挤眼睛，“那两只大螃蟹。”"
        "你挠挠头。昨晚是不是喝多了，你也说不清。"
    return
