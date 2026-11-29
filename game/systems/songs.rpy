# 曲谱表：id -> 名字、录音、几根弦、要弹的那一句、弹对后录音从第几秒接上。
# 按钮音由 docs/tools/song_tool.py 生成, 放在 audio/notes/<id>/1.ogg …
define SONGS = {
    "harvest": {
        "title": "丰收之歌",
        "music": "audio/music/commons/ancient_cantiga_100_santa_maria.ogg",
        "strings": 6,
        "motif": [5, 4, 2, 4, 5],
        "resume": 5.45,
    },

    # 修琴（第一章下午, sidequests.rpy 的 lute_son）：靠耳朵学的低难度版, 听一遍标准音, 找出走音的那根弦（候选）
    "tune": {
        "title": "调琴",
        "notes": "harvest",
        "strings": 6,
        "motif": [3],
        "hear": [3],
        "tries": 2,
    },

    "stone": {
        "title": "石头的低音",
        "notes": "harvest",     # 按钮音借用丰收之歌那套（audio/notes/harvest/1–6.ogg）
        "strings": 6,
        "motif": [1],# 1 号弦是最低的那根（占位, 以后再定）
        "hear": [5, 4, 1],
        "tries": 3,           
    },
}



default known_songs = {"harvest"}

label perform(song_id, by_ear=False):
    $ song = SONGS[song_id]
    # 弹之前先把背景音乐收掉, 让玩家只听得到自己的琴
    $ music_hush(0.5)
    call screen lute_play(song_id, by_ear)

    if _return is True:
        $ perform_result = "success"
        # 录音从这一句结束的地方接上；loop 0 的意思是放完以后从头循环, 不是从 resume 那里循环
        if "music" in song:
            $ store.music_now = song["music"]
            $ renpy.music.play("<from %s loop 0>%s" % (song["resume"], song["music"]), channel="music", fadein=0.3)
        else:
            # 没有原曲（靠耳朵学的那种）：放回这个地点原来的音乐
            $ music_resume()
    elif _return is False:
        $ perform_result = "fail"
        # 弹错了：曲子照常从头放
        if "music" in song:
            $ play_music(song["music"])
        else:
            $ music_resume()
    else:
        # 点了“不弹了”：交回给调用的地方, 让它回到选项（可以改选掷骰）
        if "music" in song:
            $ play_music(song["music"])
        else:
            $ music_resume()
        return {"result": "cancel", "natural": 0}

    # 结果那一行：颜色和文字直接用检定系统的 ROLL_INFO, 和掷骰的结果长得一样
    $ result_text, result_color = ROLL_INFO[perform_result]
    "{image=gui/icons/dice.png}[[演奏] {color=[result_color]}[result_text]{/color}"
    return {"result": perform_result, "natural": 0}