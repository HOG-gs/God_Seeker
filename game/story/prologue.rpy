# 引子：开游戏最先看到的一段“正史”。黑底上一行一行淡入, 最后在右下角写出处, 再整段淡出, 接第一章的大字标题。
# 这段是“大家以为的”历史（中心城的正史, 古老者改过的大典新卷）, 故意是错的：
#   说神是先民编出来的、人自己赶走了黑暗、帝国是自己垮的。真相要到后面几章才翻过来（见 08-world“世界观揭示的节奏”）。
#   只用正史的叫法（“黎明之战”“光辉帝国”）, 不出现魔网、圣域、薄暮之战这些伊斯平还不该知道的词。
# 文字是 Claude 的候选, 待作者润色。

define PROLOGUE_LINES = [
    "太初之时，大地荒芜，诸族蒙昧。",
    "先民畏惧雷火与长夜，便造出种种神明，向它们跪拜、献祭，只求一夜安眠。",
    "直到黎明之战，人以自己的双手驱散了黑暗。",
    "此后光辉帝国立于大地中央，开渠、筑城、通商，千年不衰。人不再向天空乞求什么。",
    "三百年前，帝国因骄奢与内乱倾颓，世界陷入长夜。",
    "是古老者守住了最后的城墙，在废墟上重建秩序。今日所有，皆出于人之手。",
]
define PROLOGUE_SOURCE = "——《大典》新卷·序"

# 排版：第一行的高度、每行的间距、每行停多久（点一下可以提前）。秒数凭感觉, 试玩再调
define PROLOGUE_TOP = 180
define PROLOGUE_STEP = 120
define PROLOGUE_WAIT = 4.0

init python:
    # 黑底上一行一行淡入（引子和③的梦共用）。显示完不收, 由调用的地方用 scene black 一起清掉。
    # Ren'Py 脚本没有 for 循环, 所以用 Python 写：
    #   renpy.show(名字, what=要显示的东西, at_list=[位置])  相当于 show expression ... as 名字 at 位置
    #   renpy.with_statement(Dissolve(1.5))                相当于 with Dissolve(1.5)
    def show_fading_lines(lines, top=PROLOGUE_TOP, step=PROLOGUE_STEP, wait=PROLOGUE_WAIT):
        for i, line in enumerate(lines):
            renpy.show("fading_line_%d" % i,
                what=Text(line, size=34, color="#d8cfc0", text_align=0.5, xmaximum=1300),
                at_list=[Transform(xalign=0.5, ypos=top + i * step)])
            renpy.with_statement(Dissolve(1.5))
            renpy.pause(wait)

# ---------- 扉页：老年伊斯平的邀请函（作者 2026-12-07） ----------
# 整本书的框架：一个老人回头讲的故事。在章节标题和题词之前, 只在渔村开局放一次（village_intro）。
# 和每卷结尾老伊斯平写信那段接上（06-idea-pool“每卷一段”）。“绿盾”第六章才知道来历。音乐是《月光》, 一直接到题词
define INVITATION_LINES = [
    "我是老东西伊斯平·绿盾。",
    "或许我们有着共同的朋友，又或许我们曾经有过一段惊险的历程。",
    "总之，我邀请所有友人，来与我一同享受节日。",
]

label invitation:
    scene black
    window hide
    $ renpy.pause(1.0, hard=True)
    $ play_music(MUSIC_NIGHT, fade=3.0)
    $ show_fading_lines(INVITATION_LINES, top=380, wait=5.0)
    $ renpy.pause(2.0)
    scene black
    with Dissolve(2.0)
    $ renpy.pause(1.0, hard=True)
    return

# ---------- 第一章的题词（作者 2026-12-01） ----------
# 歌的末句（SONG_END, systems/clues.rpy）黑底淡入。和引子、梦用同一首曲子。出处作者 2026-12-02 定为《丰收之歌》（诗人十几年前编的歌, 末句就是他加的那句预言）
label epigraph:
    scene black
    window hide
    $ renpy.pause(1.0, hard=True)
    $ play_music(MUSIC_NIGHT, fade=3.0)
    # 作者 2026-12-02：放慢节奏。每行停 6 秒（引子是 4 秒）
    # [改稿前] $ show_fading_lines(SONG_END.split("\n"), top=400)
    $ show_fading_lines(SONG_END.split("\n"), top=400, wait=6.0)
    python:
        renpy.show("prologue_source",
            # ---- 改稿（作者 2026-12-02：落款写“由村庄传说编撰”的意思），旧稿注释在下面 ----
            # [改稿前] what=Text("——丰收之歌", size=26, color="#9a8f7e"),
            # [改稿前] what=Text("——据渔村传说编撰", size=26, color="#9a8f7e"),
            # [改稿前] what=Text("——《丰收之歌》", size=26, color="#9a8f7e"),
            # 作者 2026-12-07：落款加上作者“我的老师”。和结尾“——伊斯平《苏醒之歌》”一对：老师的歌, 学生续写。
            # 用“我”是老伊斯平的口吻, 接扉页邀请函；老头始终不留名字
            what=Text("——我的老师《丰收之歌》", size=26, color="#9a8f7e"),
            at_list=[Transform(xalign=0.7, ypos=400 + 2 * PROLOGUE_STEP + 20)])
        renpy.with_statement(Dissolve(1.5))
        # 落款出来以后再静一拍（2026-12-02：3 秒改 4 秒）
        renpy.pause(4.0)
    # 夜曲不在这里收：一直放到章节标题淡出, 由 village_intro 收掉（2026-12-02）
    # [改稿前] $ renpy.music.stop(channel="music", fadeout=2.0)
    scene black
    with Dissolve(2.0)
    return

# ---------- 第一章结尾：《苏醒之歌》（作者 2026-12-07 定稿） ----------
# 安息结局出洞以后（inner.rpy 的 inner_finale）。和开头题词（epigraph）同一种黑底淡入：开头是别人的歌, 结尾是伊斯平自己续写的歌。
# 一段一页, 段与段之间清屏；读过侧殿祭司遗书（priest_booklet）多出祭司那一段。末句和落款照题词的排法。
# 音乐：换成开头题词的《月光》, 首尾一样（作者 2026-12-07）。原来是安息结局里神殿曲一直放到这里, 旧写法见下面注释
define AWAKE_STANZAS = [
    ["后来山门合，长夜漫过石墙，", "誓言比死长，铁甲落满霜。", "忘了自己的名，忘了天亮什么样，", "只剩一柄剑，守着冷清的殿堂。"],
    ["门外石厅冷，白骨也守长廊，", "册页写到尽，灯油早干光。", "等不到回音，也不肯离门墙，", "陪着那骑士，一直等到天亮。"],
    ["骑士啊骑士，守光的骑士，", "石头砌的门，铁打的心肠，", "等的人来了，光已回到家乡。"],
]
define AWAKE_END = ["等骑士睡去的那个早晨，", "海崖的塔上，又亮起了灯。"]
define AWAKE_SOURCE = "——伊斯平《苏醒之歌》"
# 每行停几秒（题词是 6 秒, 一首歌太长, 先用 4 秒, 试玩再调）
define AWAKE_WAIT = 4.0

label awake_song:
    window hide
    hide screen left_panel
    hide screen status_bar
    scene black
    with Dissolve(2.0)
    # [改稿前]（不换曲, 神殿曲接着放）
    $ play_music(MUSIC_NIGHT, fade=3.0)
    $ renpy.pause(1.5, hard=True)
    python:
        for i, stanza in enumerate(AWAKE_STANZAS):
            # 第二段是祭司那段：没读过遗书就跳过
            if i == 1 and not has_clue("priest_booklet"):
                continue
            show_fading_lines(stanza, top=300, wait=AWAKE_WAIT)
            renpy.pause(1.5)
            # 清屏后要把黑底放回去：renpy.scene() 只清空, 不像 scene black 那样带黑底（2026-12-07 修：副歌之后露出了底下的画面）
            renpy.scene()
            renpy.show("black")
            renpy.with_statement(Dissolve(1.5))
            renpy.pause(1.0, hard=True)
    # 末句和落款：照开头题词的排法
    $ show_fading_lines(AWAKE_END, top=400, wait=6.0)
    python:
        renpy.show("prologue_source",
            what=Text(AWAKE_SOURCE, size=26, color="#9a8f7e"),
            at_list=[Transform(xalign=0.7, ypos=400 + 2 * PROLOGUE_STEP + 20)])
        renpy.with_statement(Dissolve(1.5))
        renpy.pause(4.0)
    scene black
    with Dissolve(2.0)
    $ renpy.pause(1.0, hard=True)
    # 第一章，完（作者 2026-12-07）。排法照开头的章节标题（festival.rpy 的 village_intro）, “完”的样子待作者定
    show expression Text("{size=30}{color=#9a8f7e}第一章{/color}{/size}\n\n{size=60}渔村 · 丰收节{/size}\n\n\n{size=36}{color=#9a8f7e}完{/color}{/size}", text_align=0.5, color="#e8c170") as chapter_title at truecenter
    with Dissolve(1.5)
    $ renpy.pause(4.0)
    $ renpy.music.stop(channel="music", fadeout=3.0)
    hide chapter_title
    with Dissolve(2.0)
    $ renpy.pause(1.0, hard=True)
    return

# ---------- 正史引子 ----------
# 作者 2026-12-01：挪到第二章进城的那一刻（玩家刚从山洞出来, 读到“造出种种神明”就知道是错的）。
# 进城那段还没写, 现在没有地方调用它；写进城时在开头 call prologue
label prologue:
    scene black
    window hide
    $ renpy.pause(1.0, hard=True)
    $ play_music(MUSIC_NIGHT, fade=3.0)

    $ show_fading_lines(PROLOGUE_LINES)

    python:
        # 出处：小一号、暗一点, 靠右
        renpy.show("prologue_source",
            what=Text(PROLOGUE_SOURCE, size=26, color="#9a8f7e"),
            at_list=[Transform(xalign=0.8, ypos=PROLOGUE_TOP + len(PROLOGUE_LINES) * PROLOGUE_STEP + 20)])
        renpy.with_statement(Dissolve(1.5))
        renpy.pause(3.0)

    # scene black 会把上面这些一起清掉；整段慢慢淡出, 音乐也收掉, 接第一章标题
    $ renpy.music.stop(channel="music", fadeout=2.0)
    scene black
    with Dissolve(2.0)
    return
