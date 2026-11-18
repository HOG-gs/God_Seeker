# 声音：BGM 和音效。文件在 game/audio/music 和 game/audio/sfx（原件在项目根目录的“音效与音乐”, 不进仓库）
#
# 三条声道：
#   music  BGM, 同一时间只有一首。地区音乐、战斗曲都在这条上
#   audio  普通音效, 可以同时响好几个（Ren'Py 自带的, 音量跟设置里的“音效”走）
#   sound  需要被打断的音效：倒下时的 game over 和复活时的心跳。新的一放, 旧的就停（player_down）

# 封印门之后算神殿, 其余算洞穴（enter_location 进一个地点就换）
define TEMPLE_NODES = {"cave_sidehall", "cave_tomb", "cave_inner"}
define MUSIC_CAVE = "audio/music/cave.ogg"
define MUSIC_TEMPLE = "audio/music/temple_alt.ogg"
define MUSIC_UNEASE = "audio/music/unease.ogg"
define MUSIC_BATTLE = "audio/music/battle.ogg"
# 史东：问答时 / 开打以后 / 吊坠复活以后（逆转）/ 动摇时
define MUSIC_STONE_TALK = "audio/music/boss_before.ogg"
define MUSIC_STONE_FIGHT = "audio/music/boss_decisive.ogg"
define MUSIC_STONE_LIGHT = "audio/music/boss_dark.ogg"
define MUSIC_WAVER = "audio/music/temple.ogg"
define MUSIC_GAME_OVER = "audio/music/game_over.ogg"
# 第一章渔村（来源和授权见 docs/audio-sources.md）
define VILLAGE_NODES = {"village_home", "village_fire", "village_drink"}
define MUSIC_FESTIVAL = "audio/music/commons/festival_branle_des_chevaux.ogg"
define MUSIC_SONG = "audio/music/commons/ancient_cantiga_100_santa_maria.ogg"
define MUSIC_DRINK = "audio/music/commons/drink_pavane_arbeau_piano.ogg"
# 配乐和剧中音乐分开（作者已定）：有人在演奏的地方用古乐器；伊斯平一个人想事情的地方用钢琴
define MUSIC_BED = "audio/music/commons/bed_gnossienne_1_satie.ogg"
# 引子和③夜里的梦用同一首（作者已定）：开头的引子就像一场梦
define MUSIC_NIGHT = "audio/music/commons/night_fantasia_da_milano.ogg"
define MUSIC_JUNGLE = "audio/music/commons/jungle_guardame_las_vacas.ogg"
define SFX_HEARTBEAT = "audio/sfx/heartbeat.ogg"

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
        # 渔村：码头尽头的旧船是喝酒的曲子, 其余节庆那晚都放节庆曲（以后第二天早上再分）
        if nid == "village_drink":
            play_music(MUSIC_DRINK, fade)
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
