# 第一章 ③：节庆之夜, 荆棘堡塔顶上和贝克林喝酒（2026-11-24 从码头尽头的旧船挪过来, 作者：爬墙上了塔顶, 看着星空聊） → 回家睡前独白 → 梦。
# 内容以 Claude Docs「第一章：丰收节」的「③ 正文草稿」为准（作者已润色）。
# 进程：喝酒寒暄 → 游历（下午跟大婶说过, 这里她接着问）→ 挑吊坠给她看（教程：第一次从笔记、背包里挑一件跟人聊）→ 自己挑着聊：
#       今天的异相（那个声音第一次出现、「我感觉」）/ 小时候找过 / 她的骑士梦（接中心城的传闻）
#       → 三段都聊完, 酒喝完了 → 回家 → 睡前独白 → 梦 → 敲门声（④第二天早上, 还没写）
# 默契（systems/companions.rpy）：和她聊天, 每聊完一段涨一次, 不论怎么答（作者已定）。
#   涨的地方：游历、吊坠、那首老歌和藏宝图（没聊过小时候就交给小时候那段涨）、外乡人、异相、小时候、骑士梦。兜底回应不涨, 它可以重复挑。
# 想法：只有骑士梦那里动。默契悄悄涨, 只有骑士梦（remember）弹“贝克林记住了这一刻”。
# 写的 visited 标记：
#   night.pendant_shown        教程：吊坠给她看过了（talk_notes 也会记 talked.becklin_n_pendant）
#   night.omen                 聊过今天的异相；night.feel.good 「我感觉」成功
#   night.childhood            聊过小时候找宝藏（挑「那首老歌」也会接到这里）
#   night.knight               聊过她的骑士梦和中心城的传闻；night.knight.good / .roam / .stick 回的是哪一句
# 标了“待润色”的是 Claude 补的, 文档里没有。

# 那个声音（驭光者, 玩家现在不知道）：和旁白分开的颜色
define VOICE_COLOR = "#cfe0ee"

# ---------- 喝酒寒暄 ----------
label drink_enter:
    # 音乐：刚到时先没有, 游历选完才淡入（作者已定）。海浪用早上那段, 压低（作者觉得原来太大声）
    $ play_ambience(AMB_WAVES_PEBBLE, volume=0.25)
    # 旧船版（作者润色过, 2026-11-24 地点挪到荆棘堡, 留着备查）：
    # "码头尽头有条翻过来的旧船，船底朝天，被海风吹得发白。小时候你们在这儿分赃、吵架、躲大人的骂。"
    # "不知道是不是有善良的大人一直在修补这艘废船，这么多年过去了，这个小秘密基地似乎没什么变化。"
    # "贝克林一屁股坐上船底，把一大杯酒塞进你手里。远处广场的篝火还在烧，歌声断断续续地飘过来。"
    # 荆棘堡版【待润色】。下午没来过的, 先补一句这是哪儿（门口的传说只在下午讲）
    if "keep.seen" not in visited:
        "荆棘堡蹲在崖顶，黑黢黢的一团。小时候，这儿是你和贝克林的地盘。"
    "贝克林没走门洞，把两大杯酒往你怀里一塞，脚尖踩着墙缝就往塔上爬。"
    "“愣着干嘛？小时候不都是这么上的。”"
    "你护着两杯酒，跟在她后头翻上了塔顶。"
    # 下午垛口边那盏风灯和毯子是她的：今晚轮她守塔（作者 2026-11-24）。作者润色过（调侃那两句也定了）
    "垛口边搁着风灯和一卷毯子。贝克林摸出火石，把风灯点上了。"
    # 下午借风灯下过地窖（afternoon.rpy 的 keep_cellar）
    if "keep.lamp_borrowed" in visited:
        "她晃了晃灯罩，眉头一皱：“怪了，灯油怎么少了一截？”"
        "你仰起头，专心看星星。"
    if "keep.ask.lamp" in visited:
        "“说了今晚轮我守塔。”她把毯子往地上一铺，“守夜嘛，在哪儿喝不是喝。”"
    else:
        "“今晚轮我守塔。”她把毯子往地上一铺，“守夜嘛，在哪儿喝不是喝。”"
    "“守夜还喝酒？你可别喝醉了，从塔上栽下去。”"
    "“你这吉利东西，栽下去也先砸你脑袋上。”"
    "风比下面大得多。头顶上的星星密密麻麻的，今晚亮得格外清楚。远处广场的篝火还在烧，歌声和笑声顺着风断断续续飘上来。"
    "贝克林往垛口上一靠，拿回一杯，另一杯塞进你手里。"
    "“干了。”“干了。”"

    # ---- 改稿（20），旧稿注释在下面 ----
    # [改稿前] # 下午的事（afternoon.rpy）。待润色：
    # [改稿前] if "spar.trick" in visited:
        # [改稿前] "“下午骗人家新兵回头那一下，亏你干得出来。”"
    # [改稿前] elif "spar.won" in visited:
        # [改稿前] "“赢个新兵，你还想让我夸你？”"
    # [改稿前] elif "spar.lost" in visited:
        # [改稿前] "“下午被新兵打趴下，你在外面这几年光长个子了？”"
    # [改稿前] elif "spar.refused" in visited:
        # [改稿前] "“下午连棍子都不敢接，最后还是我替你教的。”"
    # [改稿前] # 认输逃跑原来没有一句（2026-11-28 排查）。待润色：
    # [改稿前] elif "spar.fled" in visited:
        # [改稿前] "“下午打到一半就举手投降，我能笑一年。”"
    # [改稿前] # 下午的垃圾话：她学给你听（玩家打的字, 要转义）。待润色：
    # [改稿前] if spar_taunt:
        # [改稿前] $ spar_taunt_safe = spar_taunt.replace("[", "[[").replace("{", "{{")
        # [改稿前] "“还有你下午冲人家新兵喊的那句，‘[spar_taunt_safe]’？”她学着你的腔调，“还是以前那一套啊伊斯平，嘴上功夫，你这家伙。”"
    # [改稿前] if "hagen.told_becklin" in visited:
        # [改稿前] "“还有，哈根说你下午翻他箱子？多大的人了。”"
    # [改稿前] # 下午的支线（sidequests.rpy）。待润色：
    # [改稿前] if "fish.landed" in visited:
        # [改稿前] "“鱼王！你居然真把鱼王钓上来了！”她拿杯子撞了一下你的杯子，“小时候差点淹死都没钓着。”"
    # [改稿前] elif "fish.released" in visited:
        # [改稿前] "“听说你把鱼王拉上来又放了？你脑子进水了吧？”"
    # [改稿前] if "dice.exposed" in visited:
        # [改稿前] "“听说你把缺牙那家伙的老底掀了？”"
    # [改稿前] elif "dice.turned" in visited:
        # [改稿前] "“你今天可把那帮水手得罪惨了。”"
    # [改稿前] elif "dice.told" in visited:
        # [改稿前] "“骰子我们收了。你还是那么爱管闲事。”"

    # [改稿前] # 广场上赌骰子的结果
    # [改稿前] if "fest.dice.caught" in visited:
        # [改稿前] "“出千还被抓，你可真给唱歌的丢人。”"
    # [改稿前] elif "fest.dice.won" in visited:
        # [改稿前] "“听说你从水手那儿赢了钱？”她瞅瞅你的钱袋，“那记得把上次欠的钱还了。”"
        # [改稿前] "“行行行，很快，很快就还。”"
    # [改稿前] elif "fest.dice.lost" in visited:
        # [改稿前] # 作者已润色 2026-11-21：
        # [改稿前] "“听说你把钱都输给水手了？”她瞅瞅你的钱袋，“那上次欠我的钱，什么时候还？”"
        # [改稿前] "“行行行，很快，很快就还。”"
    # [改稿前] else:
        # [改稿前] "“出去几年，希望你酒量至少比之前变强了些？”"
    # 20：开头只挑她最有理由问的一件（问题表改稿预览）。别的下午的事先不提（旧稿注释在上面）
    if "fish.landed" in visited:
        "她把酒杯往你手里一磕：“小时候差点让它拖海里去。今天拉它上岸的时候，你想没想起那一回？”"
    elif "dice.told" in visited:
        "“缺牙那家伙蹲了半晚上。我们把骰子收走，他还想借我两个铜子翻本。”"
    elif "dice.exposed" in visited:
        "“听说你晚上当众把缺牙那家伙的老底掀了？大婶家那口子乐得差点把酒碗摔了。”"
    elif "spar.trick" in visited:
        "“下午骗人家新兵回头那一下，亏你干得出来。”"
    elif "spar.won" in visited:
        "“赢个新兵，你还想让我夸你？”"
    elif "spar.lost" in visited:
        "“下午被新兵打趴下，你在外面这几年光长个子了？”"
    elif "spar.refused" in visited:
        "“下午连棍子都不敢接，最后还是我替你教的。”"
    elif "spar.fled" in visited:
        "“下午打到一半就举手投降，我能笑一年。”"
    else:
        "“来，让我看看你在外头练出点酒量没有。”"

# ---------- 游历 ----------
# 作者 2026-11-25：游历四选一挪到下午离开大树下时的烤鱼摊大婶（afternoon.rpy 的 tree_auntie）。
# 这里不再让你选：她问一句, 你把跟大婶说的那句再说一遍, 她的回应照旧（作者已润色 2026-11-21）。
# origin 还是 None（从夜里直接开局测试）时, 退回原来的四选一。
# 选了哪个记在 origin（两项技能熟练已经生效, 见 checks.rpy 的 ORIGIN_SKILLS；“会注意到”的东西写在各个场景里）, 也在 visited 里记一份：
#   visited 里的 origin.pilgrim / origin.scribe / origin.wilds / origin.street。
label night_origin:
    "她晃了晃杯子：“说说，这几年在外面，你都学了些什么？”"
    if origin is None:
        menu:
            "“我跟着朝圣者走过一段，见过一些祭祀。”":
                $ visited.add("origin.pilgrim")
                $ origin = "pilgrim"
            "“我抄过一段时间古书。”":
                $ visited.add("origin.scribe")
                $ origin = "scribe"
            "“我在山野里独自过了一段日子。”":
                $ visited.add("origin.wilds")
                $ origin = "wilds"
            "“我在集市和码头卖过唱。”":
                $ visited.add("origin.street")
                $ origin = "street"
    elif origin == "pilgrim":
        "“我跟着朝圣者走过一段，见过一些祭祀。”"
    elif origin == "scribe":
        "“我抄过一段时间古书。”"
    elif origin == "wilds":
        "“我在山野里独自过了一段日子。”"
    else:
        "“我在集市和码头卖过唱。”"

    if origin == "pilgrim":
        "“朝圣者？那帮天天念叨神的怪人？”她眯起眼睛，“你可别也陷进去了。”"
    elif origin == "scribe":
        "“你？抄书？”她差点把酒喷出来，“就你那手字，谁敢要。”"
    elif origin == "wilds":
        "“一个人？难怪瘦成这样，你居然没饿死在野外。”"
        "“你还是这么会说话，贝克林。”"
    else:
        "“那不就是要饭嘛。”"
        "“是卖唱。”"
        "“一个意思。”"

    $ bond_up("becklin")
    # 游历选完, 喝酒的曲子才淡入（作者已定）
    $ visited.add("night.origin_done")
    $ play_music(MUSIC_DRINK, fade=3.0)

# ---------- 挑东西聊（教程） ----------
label night_tutorial:
    "她盯着你的手：“你从刚刚开始就时不时摸一下胸口，藏什么好东西了？拿出来看看。”"
    "{size=-6}{color=#9a8f7e}（从笔记或随身物品里挑一件，跟她说说。）{/color}{/size}"

label night_tutorial_menu:
    menu:
        "{color=#e8c170}【笔记】{/color}从笔记或随身物品里挑一件给她看":
            # 教程里她只要吊坠（作者已定, 2026-11-20）：挑别的, 哪怕是有剧情的（老歌、外乡人、藏宝图）, 也只说“不对”,
            # 不展开那个话题（不然刚说完不对就聊起来了, 很怪）。那几样留到教程之后“自己挑着聊”再讲。
            # 所以这里不走 talk_notes 的分发, 自己打开随身物品；挑对了照 talk_notes 的规矩记下“讲过了”
            call screen belongings(pick=True, tab="items")
            $ picked = _return
            # 什么都没挑就合上了, 直接回到选项
            if not isinstance(picked, str):
                jump night_tutorial_menu
            if picked == "pendant":
                $ topic_picked = picked
                $ visited.add("talked.becklin_n_pendant")
                call becklin_n_pendant
                jump night_menu
            # 挑错一次, 她就多说一句, 越来越不耐烦（作者已定）
            $ tutorial_wrong += 1
            if tutorial_wrong == 1:
                "“我说的是这个，胸前的这个。”"
            elif tutorial_wrong == 2:
                "“你是不是在做梦，是这个。”她指了指你胸口。"
            else:
                "“你差不多得了。”"
            jump night_tutorial_menu
    jump night_menu

# 教程里挑错了几次（她的回应一次比一次不耐烦）
default tutorial_wrong = 0

# 夜聊里挑到表里没有的东西：用通用回应（教程那一步不走这里, 见 night_tutorial_menu）
label becklin_n_other:
    call becklin_on_other
    return

# 挑白金吊坠
label becklin_n_pendant:
    $ visited.add("night.pendant_shown")
    # 之前挑错过（作者已定）
    if tutorial_wrong > 0:
        "“这还差不多。”"
    "你把吊坠从领口扯出来，它已经不烫了。"
    "“你还戴着这个？”贝克林凑过来，“就那个怪老头送的？他走的时候只给了你，我记得我至少哭了三天。”"
    "“刚才山里发出响声的时候，我感觉它突然烫了我一下。”"
    "“烫？”她上下打量你，“是你唱得太投入，做梦了罢。”"
    if "fest.pendant_flash" in visited:
        "“其实我感觉好像还闪了一下。”"
        "“那是篝火，你是不是蠢。”"
    $ bond_up("becklin")
    return

# 挑「那首老歌」：接到“小时候找过”
label becklin_n_song:
    "“又是这首。”她哼了两句副歌，跑调跑得厉害。“你知道吗，我小时候真以为山里有个骑士，天天坐在那儿等人。”"
    "“谁说不是呢，现在想起来感觉自己蠢得要命。”"
    # 接到小时候那段时由它涨默契, 免得一次聊天弹两回提示
    if "night.childhood" not in visited:
        call night_childhood
    else:
        $ bond_up("becklin")
    return

# 挑「藏宝图」：接到“小时候找过”, 和「那首老歌」一样（作者已润色）
label becklin_n_map:
    "“你还留着这个？”她一把抢过去，对着火光看了半天，“‘不在’……谁写的？”"
    "“你说呢。”"
    if "night.childhood" not in visited:
        call night_childhood
    else:
        $ bond_up("becklin")
    return

# 挑「外乡人」：她端酒回来时只看见他的背影（她没跟他说过话, 第二天早上他才去找她问路）。作者已润色
label becklin_n_stranger:
    "“那个跟你聊歌的外乡人？”贝克林想了想，“我端酒回来他就走了，就看见个背影。”"
    "“你还别说，他居然会唱古调，而且一字不差。”"
    "“那段？”她摊摊手，“那他口味够怪的。毕竟全村就你一个还肯唱那段。”"
    $ bond_up("becklin")
    return

# ---------- 自己挑着聊：三段都聊完, 酒就喝完了 ----------
# ---- 改稿（21），旧稿注释在下面 ----
# [改稿前] label night_menu:
    # [改稿前] if "night.omen" in visited and "night.childhood" in visited and "night.knight" in visited:
        # [改稿前] jump night_end
    # [改稿前] menu:
label night_menu:
    # 21：山响和骑士梦必经（她主动问）, 童年寻宝、墙缝的钱、笔记话题可选, 随时能“陪她把这杯喝完”
    if "night.omen" not in visited:
        call night_omen
    if "night.knight" not in visited:
        call night_knight
    menu:
        "你们还能聊点什么？"

        # 能聊的（吊坠、那首老歌）都聊过了, 这一项就不出现
        "{color=#e8c170}【笔记】{/color}从笔记或随身物品里挑一件说" if topics_left("becklin_night"):
            call talk_notes("becklin_night", tab="notes")
            jump night_menu

        # 选项文字作者已润色 2026-11-21：
        # ---- 改稿（21），旧稿注释在下面 ----
        # [改稿前] "聊聊刚才山里那一声" if "night.omen" not in visited:
            # [改稿前] call night_omen
            # [改稿前] jump night_menu

        # [改稿前] "聊聊小时候照着歌去找宝藏" if "night.childhood" not in visited:
            # [改稿前] call night_childhood
            # [改稿前] jump night_menu

        # [改稿前] "问问她这几年在村里过得怎么样" if "night.knight" not in visited:
            # [改稿前] call night_knight
            # [改稿前] jump night_menu
        # 2026-12-06 作者：没在家里翻到藏宝图的, 不该说“那张藏宝图”。没图时换回改稿前那句（旧稿 21 注释里的）
        "说起九岁那张藏宝图" if "night.childhood" not in visited and has_item("treasure_map"):
            call night_childhood
            jump night_menu
        "聊聊小时候照着歌去找宝藏" if "night.childhood" not in visited and not has_item("treasure_map"):
            call night_childhood
            jump night_menu

        # 塔顶的星空（作者 2026-12-02：伊斯平开启话题；埋第三章“英雄的星星”, 见 06-idea-pool“塔顶的星空与大地的裂痕”）
        "“这两年村里的星星，都像今晚这么亮吗？”" if "night.stars" not in visited:
            call night_stars
            jump night_menu

        "陪她把这杯喝完，再回家":
            "你们在垛口上又坐了一会儿。下面的人唱到最后一句，没人起头接下一首。贝克林拿靴尖碰了碰你。“走吧。我送你下墙。”"
            jump night_end

        # 下午在荆棘堡墙缝里翻出了你们小时候攒的钱（afternoon.rpy 的 keep_stash；作者 2026-11-24：晚上多一个选项）
        "关于墙缝找到的那包钱。" if "keep.stash" in visited and "night.stash" not in visited:
            call night_stash
            jump night_menu

# ---------- 塔顶的星空（作者 2026-12-02 提, 文字全部【待润色】） ----------
# 作者给的骨架：伊斯平起话头 → 星空描写 → 心声讲村里的老规矩（海葬；海的那一边和天连在一起, 人死后都到了天上；想谁了就看星星）。
# Claude 补的（06-idea-pool 的候选）：贝克林只说听来的——星名是渔夫认路用的土名, “英雄变成北边一颗星”是哈根讲的故事, 她半信半疑；
# 伊斯平心里闪一下诗人也念过星星的名字（不说内容, 留给第七章）；最后照贝克林的基调互损, 三句都涨默契。
# 星名：作者定为“永明星”（2026-12-02；原来占位“守夜人”）。和 08-world“路通到哪, 村里人说不清”对一下：这里只是老人的说法, 没人真说得清
label night_stars:
    $ visited.add("night.stars")
    "“这两年村里的星星，都像今晚这么亮吗？”"
    "“哪有。平时不是起雾就是落雨，守塔守得我眼皮直打架。”贝克林仰起脸，“今晚算沾了节庆的光。”"
    "你也抬起头。头顶上满是星星，一直连到海那边去，水面上也跟着映出一点一点的亮光。"
    "{think}村里人走了，要送上船推去海里。老人们说，海的尽头连着天，船一直漂，漂到边上，人就上天了。想谁了，抬头看星星就行。{/think}"
    "{think}小时候你不太信。可每回有船出海没回来，大人们夜里总在门口站很久，仰着头，谁也不说话。村长点篝火时那句“照个亮”，大概也是这个意思。{/think}"
    "贝克林朝北边一指：“瞧见没？最亮那颗，永明星。出海迷了路，就对着它往回划。”"
    "你顺着她指的方向看过去，北边天上那颗星确实比旁边的亮出一大截。"
    "{think}那个弹琴的老头，好像也给你们念过星星的名字，一颗一颗的。叫什么，你记不清了。{/think}"
    "“哈根说，那是古时候一个英雄，斩了大怪物，死了以后就挂在那儿，替人守着北边。”"
    "“哈根讲的故事，十个里有九个是编的。”"
    "“剩下那个呢？”"
    "“他膝盖上那一箭。”"
    "她哼了一声，又盯着那颗星看了片刻：“哪天我要是死了，也要挂得那么亮。”"
    menu:
        "“那我一抬头就得挨你瞪。”":
            "“知道就好。你在外头敢不学好，我天天瞪你。”"
        "“你这么吵，挂上去也得被踢下来。”":
            "她抬脚就踹。你护着酒杯往旁边一闪，差点从垛口上翻出去。"
        "“别急着挂，先把酒喝了。”":
            "“……行。”她跟你碰了一下杯。"
    $ bond_up("becklin")
    return

# ---------- 墙缝里的钱 ----------
# 默契照规矩怎么答都涨。分一半是 2 个（钱数是占位, 和 keep_stash 的 4 个一起定）。【待润色】
label night_stash:
    $ visited.add("night.stash")
    "你把那只油布小包往她面前的石头上一搁。"
    "“哎？这不是咱们小时候攒的？”她一下坐直了，“你还记得藏哪儿？”"
    "“第三个垛口底下。你打的死结，我拿牙咬开的。”"
    "“里头一半是我的。”她摊开手，“刮鱼鳞的活儿，全是我干的。”"
    menu:
        "数一半给她" if has_item("coins", 2):
            $ lose_item("coins", 2)
            "你数了一半放进她掌心。她借着风灯一枚一枚照了照，揣进怀里。"
            "“这还差不多。船买不成了，够喝两顿。”"
        "“谁找到归谁。”":
            "“你这家伙！”她伸手要掐你脖子，你护着酒杯往后一仰。"
            "“行，记账上了。哪天发了财，连本带利还我。”"
    $ bond_up("becklin")
    return

# ---------- 今天的异相（作者已定） ----------
label night_omen:
    $ visited.add("night.omen")
    "她往山的方向扬了扬下巴：“说真的，刚才那一声，你怎么想的？”"
    "“落石吧。渔夫们不都这么说。”"
    "“嘴上说落石，”她用杯子戳戳你，“你唱完那一下，脸都白了。”"
    "你没接话。你也说不清自己信不信。"

    # 那个声音第一次出现。它就是驭光者, 玩家现在不知道（作者已定）
    # 那个声音出来时, 音乐和海浪一起淡出（作者已定）
    $ music_hush()
    $ stop_ambience(fade=1.5)
    "{color=[VOICE_COLOR]}伊斯平，你怎么想的呢？{/color}"

    # 「我感觉」：就是掷一个 d20, 11 以上成功, 不加调整值（作者已定）。不是技能, 所以不走 do_check
    menu:
        # 选项文字作者已润色 2026-11-21：
        # ---- 改稿（22），旧稿注释在下面 ----
        # [改稿前] "闭上眼睛，听听自己怎么想 {image=gui/icons/dice.png}[[我感觉]":
            # [改稿前] $ feel_roll = renpy.random.randint(1, 20)
            # [改稿前] $ play_sfx("dice.mp3")
            # [改稿前] if feel_roll >= 11:
                # [改稿前] $ visited.add("night.feel.good")
                # [改稿前] "{image=gui/icons/dice.png}[[我感觉] {color=#7fc77f}成功{/color}"
                # [改稿前] "不知道是不是错觉。自从台上那一曲之后，你的脑子轻快了许多，好像前面有什么东西在等你，一步之遥。"
            # [改稿前] else:
                # [改稿前] "{image=gui/icons/dice.png}[[我感觉] {color=#d9604a}失败{/color}"
                # [改稿前] "你深深吸了一口气，清除了脑中的杂念。“算了，就算要想这个事情也太晚了，会睡不着的。”"
        "屏住呼吸，再听一会儿 {image=gui/icons/dice.png}[[我感觉]":
            $ feel_roll = renpy.random.randint(1, 20)
            $ play_sfx("dice.mp3")
            # 22：骰子决定听没听清第二声, 不评价伊斯平想得对不对
            if feel_roll >= 11:
                $ visited.add("night.feel.good")
                "{image=gui/icons/dice.png}[[我感觉] {color=#7fc77f}成功{/color}"
                "你还没来得及开口，那声音又叫了一次你的名字。贝克林正在喝酒，嘴唇贴着杯沿。"
            else:
                "{image=gui/icons/dice.png}[[我感觉] {color=#d9604a}失败{/color}"
                "你只听见风从垛口里过去。刚刚那句究竟是谁问的，你拿不准。"
    menu:
        "问贝克林：“刚才你叫我了？”":
            "“我问你喝不喝。怎么了？”"
        "先喝口酒":
            "她用杯子碰了一下你的。"

    $ music_resume()
    $ play_ambience(AMB_WAVES_PEBBLE, volume=0.25)
    "“喝，发什么呆。”贝克林又给你满上了。"
    $ bond_up("becklin")
    return

# ---------- 小时候找过（作者已定要有） ----------
# 会唱歌的石头就是⑤丛林里那道山壁窄缝, 这里先埋下；第二章重逢时可以互损
label night_childhood:
    $ visited.add("night.childhood")
    "“还记得吗？我们九岁那年，还真照着这首歌去山里找宝藏。”"
    "“背着大海走，走进深林中……”你哼了一句。"
    "“然后你对着一块会响的石头，唱了整整一个下午。”她笑得酒都洒了，“什么都没发生，倒是把你的嗓子干劈了。”"
    "“停停停，搞得好像这是我自己的黑历史一样。那是谁说‘再唱一遍说不定就开了’？”"
    "“……反正不是我。”"
    "那天你们一直找到天黑，只看见一面光秃秃的山壁。回来以后，两个人都挨了一顿打。"
    $ bond_up("becklin")
    return

# ---------- 她的骑士梦 → 中心城的传闻 ----------
label night_knight:
    $ visited.add("night.knight")
    # ---- 改稿（21），旧稿注释在下面 ----
    # [改稿前] if "night.childhood" in visited:
        # [改稿前] "笑完了，她安静了一会儿，盯着杯子里的酒。"
    # [改稿前] else:
        # [改稿前] # 作者已润色 2026-11-21：
        # [改稿前] "她安静了一会儿，盯着杯子里的酒。"
    # [改稿前] "“伊斯平，你在外面……真见过骑士吗？不是你编来骗小孩的那种。”"
    "她看你回过神来，才慢慢说：“台下那孩子问你骑士的事，我也想问。你在外面，真见过他们吗？”"
    "“见过几个。”"
    # 2026-12-06 作者：夜聊也说说骑士的样子（和哈根家商路图那段心声对上）。她最喜欢骑士, 一听就坐直了。【Claude 补的, 待润色】
    "“什么样？”她一下子坐直了，“快说。”"
    "“马高得你得仰着头看。”你比画了一下，“从头到脚一身板甲，太阳底下晃得人睁不开眼。腰上挂长剑，鞍边插长枪，盾上画着各家的纹章，胸口还都别着一枚银剑徽章。”"
    "“然后呢？”"
    "“然后我就缩在路边，等他们过去。”"
    "她听完，半天没吭声，连酒都忘了喝。"
    "“我就每天巡夜，偶尔帮别人修渔网，拿的是一根短棍，甚至连个野兽都没打过。”她把杯子放下，“有时候我想，要是哪天能拿到一把真正的剑，在古老的守则和众人的注视下，立下誓言……”"
    "她话说到一半就停了，自己先笑出声：“行了，当我没说。喝多了。”"
    # 骑士梦：音乐和海浪全淡出（作者已定）, 答完再回来
    $ music_hush(fade=2.0)
    $ stop_ambience(fade=2.0)

    # 默契和想法的第一个实例（作者写的）。三句都涨默契；想法：
    #   “好骑士”“海边自在” +1 偏自己的路, “短棍” 0 不变。remember 记下这一句, 第五章可能引用
    menu:
        "“你会是个好骑士的。”":
            $ visited.add("night.knight.good")
            $ bond_up("becklin")
            $ lean("becklin", 1)
            $ remember("becklin", "night.knight", "good")
            "她愣了一下，给了你一拳：“这么认真干什么。”"

        "“骑士哪有海边自在。”":
            $ visited.add("night.knight.roam")
            $ bond_up("becklin")
            $ lean("becklin", 1)
            $ remember("becklin", "night.knight", "roam")
            "“你这种到处跑的人还好意思说。”"

        "“你那根短棍打人也挺疼的。”":
            $ visited.add("night.knight.stick")
            $ bond_up("becklin")
            $ lean("becklin", 0)
            $ remember("becklin", "night.knight", "stick")
            "“要不要现在试试？”她伸手，抓住了腰间的短棍。"
            "你赶紧往后退了一步：“别别别。”"

    $ music_resume()
    $ play_ambience(AMB_WAVES_PEBBLE, volume=0.25)
    # 中心城的传闻：只留一点念想, 不说她要去（第二章“她为什么来”留给重逢时问）。她没进过城, 只转述商队的话
    "“对了，上个月来过一支商队。”她很快又来了精神，“他们说中心城里的骑士，高大威猛，盔甲亮得能照人，骑的马比我们村里的牛还高。”"
    $ hear_city("becklin")
    # 2026-12-06：你刚说过亲眼见过, 这里不再说“商队的话你也信”。旧稿注释在下面。【待润色】
    # [改稿前] "“商队的话你也信？”"
    "“这回商队倒没吹。”"
    # 原句“这里什么也看不见”在旧船上；塔顶往北看得见山（keep_inside）, 改成看见山。
    "“说说而已。”她往北边的山望了一眼。天太黑了，北边的山影黑黢黢一片，什么也看不清。"
    return

# ---------- 酒喝完了 ----------
label night_end:
    nvl clear
    "杯子见了底。广场那边的歌声早停了，只剩海浪一下一下拍着崖底。"
    "“你回去睡吧，我得守到天亮。”她把毯子往肩上一裹，“明早走前记得跟我说一声，听见没？不过就你这德性，早上多半也起不来。”"
    "“行，明天见。”"
    "你拍拍裤腿起身，顺着墙缝翻了下去。"

    # 自己点地图走回家（加提示, 2026-12-07）
    # [改稿前] call move_to("village_home")
    call move_to("village_home", hint=True)
    # 路上：喝酒的曲子慢慢收掉（作者要多一点回家的描写；以下三句 Claude 写的, 作者已润色 2026-11-21）
    $ music_hush(fade=3.0)
    # 加了“顺着海崖的小路下来”（2026-11-24 挪到荆棘堡）, 还是沿码头走, 螃蟹照旧
    "你一个人顺着海崖的小路下来，沿着码头往回走。广场上的篝火只剩一堆红炭，几个醉汉靠着渔网打呼噜。"
    "海风凉了下来。你回头望了一眼山的方向，黑沉沉的，什么也看不见。"
    # 两只螃蟹（骨架六, sidequests.rpy）：沿码头回家时撞见
    call crab_night
    "推开家门，屋里还是那股潮气。"
    # 热闹散了, 只剩他自己：换成睡前的钢琴。到家以后海浪几乎听不见（作者已定）
    $ play_music(MUSIC_BED, fade=2.0)
    $ play_ambience(AMB_WAVES_PEBBLE, volume=0.08)
    nvl clear

# ---------- 睡前独白（两个点作者已定） ----------
label night_bed:
    # 睡一觉：大树下供奉的加成没了（作者已定：直到下次睡觉；afternoon.rpy 的 altar_offer）
    $ blessed = False
    # 睡一觉：力竭全部恢复（作者 2026-11-28：挪哈根的箱子、钓鱼王累出来的力竭, 睡觉恢复）
    $ exhaustion = 0
    "你躺在小时候睡的床上，脚已经伸到床外面了。"
    "窗外静悄悄的，月光从窗缝里照进来。"
    "我在的日子，我不在的日子，村子年年都在节庆唱歌，怎么偏偏是今天？"
    "大概是巧合。你翻了个身。"
    "可是——就算是巧合，不管是不是落石，这都是你这辈子能碰上的最有意思的事情。我真要放着这个不管吗？"
    "你就这么睁着眼，听着海浪，不知道什么时候睡着了。"

# ---------- 梦：第一次见到诗人（作者已定：每次重大推进都梦到一段, 系列见 08-world「梦到诗人」）----------
# 和引子同一首曲子, 黑底一行一行淡入。第一段只是远远地看着他（作者已定）, 到这里就醒
# 文字作者已定
define DREAM_LINES = [
    "你梦见了小时候。",
    "那年秋天，山里响过一声之后没多久，村里来了个唱歌的老头。",
    "他总坐在码头边最大的那块礁石上，弹一把旧琴。金色的小鸟绕着他飞，落在他的肩上、琴头上。",
    "你躲在渔网后，悄悄地听着。",
]

label night_dream:
    # 梦里什么都听不见：海浪慢慢收掉
    $ stop_ambience(fade=3.0)
    window hide
    hide screen left_panel
    hide screen status_bar
    # 梦的音乐先起, 淡入短一点；每句多停一会儿, 最后一句停够了再敲门（作者：原来音乐进得慢、梦太短）
    $ play_music(MUSIC_NIGHT, fade=1.0)
    scene black
    with Dissolve(2.0)
    $ show_fading_lines(DREAM_LINES, top=160, wait=4.5)
    $ renpy.pause(4.0)

    # 敲门声把你叫醒（和①贝克林砸门是同一个音效）。音乐一下子断掉
    $ renpy.music.stop(channel="music")
    $ renpy.music.play(["audio/sfx/door_knock.ogg", "<silence 1.5>"], channel="sound", loop=True)
    scene black
    $ renpy.pause(1.5, hard=True)
    show screen status_bar
    show screen left_panel
    with Dissolve(0.5)
    window show
    "有人在砸门。"
    $ renpy.music.stop(channel="sound", fadeout=0.2)
    jump morning_wake
