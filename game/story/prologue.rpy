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
            what=Text("——《丰收之歌》", size=26, color="#9a8f7e"),
            at_list=[Transform(xalign=0.7, ypos=400 + 2 * PROLOGUE_STEP + 20)])
        renpy.with_statement(Dissolve(1.5))
        # 落款出来以后再静一拍（2026-12-02：3 秒改 4 秒）
        renpy.pause(4.0)
    # 夜曲不在这里收：一直放到章节标题淡出, 由 village_intro 收掉（2026-12-02）
    # [改稿前] $ renpy.music.stop(channel="music", fadeout=2.0)
    scene black
    with Dissolve(2.0)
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
