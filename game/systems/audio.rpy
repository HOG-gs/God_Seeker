# 声音：BGM 和音效。文件在 game/audio/music 和 game/audio/sfx（原件在项目根目录的“音效与音乐”, 不进仓库）
#
# 三条声道：
#   music  BGM, 同一时间只有一首。地区音乐、战斗曲都在这条上
#   audio  普通音效, 可以同时响好几个（Ren'Py 自带的, 音量跟设置里的“音效”走）
#   sound  需要被打断的音效：倒下时的 game over 和复活时的心跳。新的一放, 旧的就停（player_down）
#   ambience  环境音（海浪、风、海鸥）, 一直循环, 和 BGM 同时响。自己注册的（下面）, 音量跟设置里的“音效”走

# 封印门之后算神殿, 其余算洞穴（enter_location 进一个地点就换）
define TEMPLE_NODES = {"cave_sidehall", "cave_tomb", "cave_inner"}
# 换曲规矩（作者已定, 2026-11-20）：每次换掉一首, 把之前的那一行注释留在下面, 换回去去掉注释即可；
# 替换记录也写在 docs/audio-sources.md「替换记录」
# 洞穴：Satie《Gnossienne》第 4 首（2026-11-19 换, 试听中）
define MUSIC_CAVE = "audio/music/commons/cave_gnossienne_4_satie.ogg"
# define MUSIC_CAVE = "audio/music/cave.ogg"
# 神殿：Allegri《求主垂怜》（2026-11-20 换）
define MUSIC_TEMPLE = "audio/music/commons/temple_miserere_allegri.ogg"
# define MUSIC_TEMPLE = "audio/music/commons/temple_gnossienne_7_satie.ogg"   # 2026-11-19 到 11-20
# define MUSIC_TEMPLE = "audio/music/temple_alt.ogg"                          # 最早的
define MUSIC_UNEASE = "audio/music/unease.ogg"
# 战斗曲：开头约 0.9 秒是静音, 从 0.9 秒放起, 循环也回到 0.9 秒（作者：要裁一下, 2026-11-20）。淡入淡出由 play_music 的 fade 管
define MUSIC_BATTLE = "<from 0.9 loop 0.9>audio/music/battle.ogg"
# define MUSIC_BATTLE = "audio/music/battle.ogg"   # 2026-11-20 之前, 没裁
# 史东：问答时 / 开打以后 / 吊坠复活以后（逆转）/ 动摇时
# 问答：换回原来的日系 RPG 曲 boss_before（作者要求, 2026-11-21）。Ravel《悼念公主的帕凡舞曲》留在下面备选
define MUSIC_STONE_TALK = "audio/music/boss_before.ogg"
# define MUSIC_STONE_TALK = "audio/music/commons/stone_pavane_ravel.ogg"              # 2026-11-20 至 11-21, 虚拟钢琴渲染（公有领域）
# define MUSIC_STONE_TALK = "audio/music/commons/alt_stone_pavane_ravel_dussaut.ogg"   # 真人钢琴, CC BY-SA 2.0
# 战斗曲（史东战、复活逆转）先不换（作者已定）, 重选的想法记在 06-idea-pool
define MUSIC_STONE_FIGHT = "audio/music/boss_decisive.ogg"
define MUSIC_STONE_LIGHT = "audio/music/boss_dark.ogg"
define MUSIC_WAVER = "audio/music/temple.ogg"
define MUSIC_GAME_OVER = "audio/music/game_over.ogg"
# 第一章渔村（来源和授权见 docs/audio-sources.md）
define VILLAGE_NODES = {"village_home", "village_fire", "village_gate", "village_militia", "village_hagen", "village_tree", "village_netyard", "village_dock", "village_fishing", "village_keep", "village_herb", "village_lane", "village_shore", "village_slope", "village_cliff"}
define MUSIC_FESTIVAL = "audio/music/commons/festival_branle_des_chevaux.ogg"
define MUSIC_SONG = "audio/music/commons/ancient_cantiga_100_santa_maria.ogg"
define MUSIC_DRINK = "audio/music/commons/drink_pavane_arbeau_piano.ogg"
# 节庆白天（作者 2026-12-02：节庆晚上才开始, 白天不放节庆曲；小声的 BGM + 环境音）。
# 试听中：da Milano《Fantasia》（作者 2026-12-02：要勇者起始之地、世外桃源的感觉）。换一行就行（来源见 docs/audio-sources.md）
define MUSIC_DAY = "audio/music/commons/night_fantasia_da_milano.ogg"
# define MUSIC_DAY = "audio/music/commons/jungle_guardame_las_vacas.ogg"   # 2026-12-02 第一首试听：Narváez《Guárdame las vacas》变奏
# define MUSIC_DAY = "audio/music/commons/festival_basse_danse_attaingnant.ogg" # 备选：慢一点的舞曲, 更像在为晚上排练
# 白天个别地点不放白天曲（作者 2026-12-06）：大树下只留林子里的风声；荆棘堡换 Liszt《Romance oubliée》（被遗忘的浪漫曲）。
# None = 不放音乐。夜里照常是节庆曲, 夜聊是喝酒的曲子
define MUSIC_KEEP = "audio/music/commons/alt_romance_oubliee_liszt.ogg"
define DAY_NODE_MUSIC = {
    "village_tree": None,
    "village_keep": MUSIC_KEEP,
}
# 白天曲的音量（音乐声道的相对音量, 1.0 是原样）。凭感觉, 试玩再调
# 2026-12-02 换成《Fantasia》后作者：海浪太大、BGM 太小。原来 0.35, 环境音原来的音量写在各行后面
define DAY_MUSIC_VOL = 0.7
# 白天各地点的环境音和音量（没列的用海浪）。凭感觉, 试玩再调
define DAY_AMBIENCE = {
    "village_dock": ("audio/ambience/amb_waves_pebble_beach.ogg", 0.25),      # 原来 0.5
    "village_fishing": ("audio/ambience/amb_waves_pebble_beach.ogg", 0.25),   # 原来 0.5
    "village_netyard": ("audio/ambience/amb_waves_beach_long.ogg", 0.18),     # 原来 0.35
    "village_keep": ("audio/ambience/amb_wind_howling.ogg", 0.2),             # 原来 0.35
    "village_herb": ("audio/ambience/amb_forest.mp3", 0.2),                   # 原来 0.3
    # 2026-12-06：大树下不放音乐了, 风吹叶子的声音调回 0.25
    # [改稿前] "village_tree": ("audio/ambience/amb_forest.mp3", 0.15),                  # 原来 0.25
    "village_tree": ("audio/ambience/amb_forest.mp3", 0.25),
    # 民兵空地：嘈杂的人声（作者 2026-12-06）。哈根收工以后民兵散了, 换回默认的海浪（area_music 里判断）
    # 文件还没下载：没有这个文件时也换回默认, 不报错
    "village_militia": ("audio/ambience/amb_crowd.ogg", 0.2),
}
define DAY_AMBIENCE_DEFAULT = ("audio/ambience/amb_waves_beach_long.ogg", 0.1)   # 原来 0.2
# 配乐和剧中音乐分开（作者已定）：有人在演奏的地方用古乐器；伊斯平一个人想事情的地方用钢琴
# 睡前：Satie《裸体舞曲》第 1 首（2026-11-20 换）
define MUSIC_BED = "audio/music/commons/bed_gymnopedie_1_satie.ogg"
# define MUSIC_BED = "audio/music/commons/bed_gnossienne_1_satie.ogg"   # 2026-11-18 到 11-20
# 引子和③夜里的梦用同一首（作者已定）：开头的引子就像一场梦
# 引子和梦：Debussy《月光》（2026-11-20 换）
define MUSIC_NIGHT = "audio/music/commons/dream_clair_de_lune_debussy.ogg"
# define MUSIC_NIGHT = "audio/music/commons/night_fantasia_da_milano.ogg"   # 2026-11-18 到 11-20
# 丛林：凯尔特竖琴（作者已定方向, 2026-11-20）。试听中, 四首备选, 换一行就行（来源见 docs/audio-sources.md）
# 2026-11-20 第四首试听：Kevin MacLeod《Evening Fall (Harp)》（两把竖琴, 纯器乐）
define MUSIC_JUNGLE = "audio/music/commons/jungle_evening_fall_harp_macleod.mp3"
# define MUSIC_JUNGLE = "audio/music/commons/jungle_errigal_macleod.mp3"          # 备选：凯尔特风独奏, 低音持续 + 琶音
# define MUSIC_JUNGLE = "audio/music/commons/jungle_sonatina_harp_luode.mp3"      # 备选：Antti Luode 竖琴小奏鸣曲, 偏古典
# define MUSIC_JUNGLE = "audio/music/commons/jungle_achaidh_cheide_macleod.mp3"   # 第三首试听
# define MUSIC_JUNGLE = "audio/music/commons/jungle_adragante_nature.mp3"        # 第二首, 作者：有歌词, 不好
# define MUSIC_JUNGLE = "audio/music/commons/jungle_skye_cuillin_macleod.mp3"   # 第一首试听
# define MUSIC_JUNGLE = "audio/music/commons/jungle_adragante_harpe_de_reve.mp3"
# 旧的候选（维威拉琴）：audio/music/commons/jungle_guardame_las_vacas.ogg
define SFX_HEARTBEAT = "audio/sfx/heartbeat.ogg"

# 环境音（来源见 docs/audio-sources.md）
define AMB_WAVES = "audio/ambience/amb_waves_beach_long.ogg"
define AMB_WAVES_PEBBLE = "audio/ambience/amb_waves_pebble_beach.ogg"
define AMB_WIND = "audio/ambience/amb_wind_howling.ogg"
define AMB_GULL = "audio/ambience/amb_gull_1.ogg"
define AMB_GULL_FLIGHT = "audio/ambience/amb_gull_flight.ogg"
# 第一章⑤丛林（来源见 docs/audio-sources.md）
define AMB_FOREST = "audio/ambience/amb_forest.mp3"
define AMB_STREAM = "audio/ambience/amb_stream.mp3"

# 环境音声道：新开一条, 循环播放, 归“音效”音量管（mixer="sfx"）。
# init -1：要比用到它的地方先注册
init -1 python:
    renpy.music.register_channel("ambience", mixer="sfx", loop=True)

# 现在在放（或排着要放）的是哪一首, play_music 用它判断要不要换。停掉音乐时清空
default music_now = None

init python:
    # 放一个音效。name 是 game/audio/sfx 里的文件名（带扩展名）, 比如 play_sfx("clue.mp3")
    # 也可以传一个列表, 按顺序一个接一个放：play_sfx(["door_lock.mp3", "door_open.mp3"])（先开锁再开门）
    # 没写（None 或空）就什么也不放, 敌人表里没配音效的招式直接传进来也没事
    def play_sfx(name):
        if not name:
            return
        if isinstance(name, list):
            renpy.music.play(["audio/sfx/" + n for n in name], channel="audio")
        else:
            renpy.music.play("audio/sfx/" + name, channel="audio")

    # 放 BGM。已经在放这一首就不重来（if_changed）, 换曲子时淡出淡入
    # 换曲子时（作者已定）：旧的先淡出, 停 gap 秒, 新的再淡入；所有场景都走这里。
    # 做法：先放一段 "<silence>"（Ren'Py 播放列表里的静音）把旧曲淡出, 再把新曲排在后面（queue）
    def play_music(path, fade=1.5, gap=0.8):
        # 白天曲小声放, 别的曲子（切磋的战斗曲、晚上的节庆曲……）都是原来的音量（2026-12-02）
        renpy.music.set_volume(DAY_MUSIC_VOL if path == MUSIC_DAY else 1.0, delay=fade, channel="music")
        if store.music_now == path and renpy.music.is_playing(channel="music"):
            return
        store.music_now = path
        if gap and renpy.music.is_playing(channel="music"):
            renpy.music.play("<silence %.1f>" % gap, channel="music", loop=False, fadeout=fade)
            renpy.music.queue(path, channel="music", loop=True, fadein=fade)
        else:
            renpy.music.play(path, channel="music", loop=True, fadein=fade)

    # 地区音乐：看 nid 是洞穴还是神殿。
    # 外厅例外：见过尸体（hall.seen）、还没推理（hall.deduced）的时候放不安的曲子, 案子破了才回到洞穴曲
    def area_music(nid, fade=1.5):
        # 洞口的风（作者已定加上, 2026-11-21）：洞穴口、洞顶有风声, 往里走就没有了。音量是试听用的, 试玩再调
        if nid in ("cave_mouth", "cave_top"):
            play_ambience(AMB_WIND, volume=0.3)
        elif nid.startswith("cave_"):
            stop_ambience(fade)
        # 渔村：夜里荆棘堡塔顶是喝酒的曲子, 其余节庆那晚都放节庆曲（以后第二天早上再分）
        # 第二天早上：村子里不放音乐, 只有海浪和海鸥（morning.rpy）
        # 丛林：凯尔特竖琴（作者已定）。迷路区要不要换（比如只剩风声）还没定, 现在照常接着放
        if nid.startswith("jungle_"):
            play_music(MUSIC_JUNGLE, fade)
            return
        if nid in VILLAGE_NODES and "village.morning" in visited:
            store.music_now = None
            renpy.music.stop(channel="music", fadeout=fade)
            return
        # 夜聊（荆棘堡塔顶, 2026-11-24 从旧船挪过来）：刚到时先没有音乐, 游历那段聊完才淡入（作者已定, night_origin）
        # 下午去荆棘堡照常放节庆曲；night.keep 是 festival.rpy 去喝酒前设的
        if nid == "village_keep" and "night.keep" in visited:
            if "night.origin_done" in visited:
                play_music(MUSIC_DRINK, fade)
            else:
                store.music_now = None
                renpy.music.stop(channel="music", fadeout=fade)
            return
        # 夜里从荆棘堡回家：不换回节庆曲, 由 night_end 自己收掉喝酒的曲子、换睡前的
        if nid in VILLAGE_NODES and "night.origin_done" in visited:
            return
        # 节庆白天（天黑以前）：小声的白天曲 + 各地点的环境音（2026-12-02）
        if nid in VILLAGE_NODES and "day.dusk" not in visited:
            # [改稿前] play_music(MUSIC_DAY, fade)
            day_music = DAY_NODE_MUSIC.get(nid, MUSIC_DAY)
            if day_music:
                play_music(day_music, fade)
            else:
                store.music_now = None
                renpy.music.stop(channel="music", fadeout=fade)
            # 开场在自家门口和屋里先没有海浪, 推开窗或者出门才第一次响（作者 2026-12-02；home_window、home_auntie 设 home.waves）
            if nid == "village_home" and "home.waves" not in visited:
                stop_ambience(fade)
                return
            amb, vol = DAY_AMBIENCE.get(nid, DAY_AMBIENCE_DEFAULT)
            # 民兵空地：哈根收了工就没人练了（2026-12-06）；人声文件没放进来也用默认
            if (nid == "village_militia" and hagen_home()) or not renpy.loadable(amb):
                amb, vol = DAY_AMBIENCE_DEFAULT
            play_ambience(amb, volume=vol)
            return
        if nid in VILLAGE_NODES:
            play_music(MUSIC_FESTIVAL, fade)
            return
        # 封印门还关着：站在门前没有音乐, 门开了才放回洞穴曲（seal_open）
        if nid == "cave_seal" and "seal.opened" not in visited:
            renpy.music.stop(channel="music", fadeout=fade)
            return
        # 内厅：还没和他说上话时什么声音都没有（环境描写里写的就是“什么声音都没有”）；
        # 问答过后（还没开打, 或者打到一半逃出去又回来）放问答的曲子；开打时 inner_battle 换成战斗曲
        if nid == "cave_inner":
            if "inner.met" in visited:
                play_music(MUSIC_STONE_TALK, fade)
            else:
                renpy.music.stop(channel="music", fadeout=fade)
            return
        if nid == "cave_hall" and "hall.seen" in visited and "hall.deduced" not in visited:
            play_music(MUSIC_UNEASE, fade)
        elif nid in TEMPLE_NODES:
            play_music(MUSIC_TEMPLE, fade)
        else:
            play_music(MUSIC_CAVE, fade)

    # 停顿：剧情最重的那一句之前把 BGM 淡出, 让那句话在安静里出现
    def music_hush(fade=1.0):
        store.music_now = None
        renpy.music.stop(channel="music", fadeout=fade)

    # 停顿结束：慢慢放回这个地点该放的曲子（从头放）
    def music_resume(fade=3.0):
        area_music(store.current_node, fade)

    # 突发事件（作者 2026-12-02：敲门、东西断了、出了什么事, BGM 都先停一下）：
    # music_pause 是暂停, 不是停掉；环境音照常响。music_unpause 从刚才停的地方接着放, 音量慢慢回到原来
    # （和 home_knock 晚上敲门那段的写法一样）
    def music_pause():
        renpy.music.set_pause(True, channel="music")

    def music_unpause(fade=2.0):
        renpy.music.set_volume(0.0, channel="music")
        renpy.music.set_pause(False, channel="music")
        renpy.music.set_volume(DAY_MUSIC_VOL if store.music_now == MUSIC_DAY else 1.0, delay=fade, channel="music")

    # 放环境音：在 ambience 声道上循环, 和 BGM 一起响。同一段在放就不重来（if_changed）。
    # volume：环境音要压在音乐底下, 默认放一半音量
    def play_ambience(path, fade=2.0, volume=0.5):
        renpy.music.set_volume(volume, delay=fade, channel="ambience")
        renpy.music.play(path, channel="ambience", loop=True, fadein=fade, fadeout=fade, if_changed=True)

    # 停掉环境音
    def stop_ambience(fade=2.0):
        renpy.music.stop(channel="ambience", fadeout=fade)
