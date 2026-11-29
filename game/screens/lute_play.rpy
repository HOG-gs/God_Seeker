screen lute_play(song_id, by_ear=False):
    default played = []
    $ song = SONGS[song_id]
    # 还能试几次（靠耳朵学）。要用到 song, 所以放在它下面；没写 "tries" 的歌只有 1 次
    default tries_left = song.get("tries", 1)
    $ notes = song.get("notes", song_id)
    $ motif = song["motif"]
    # 弹错了 / 弹满了：两种都算结束, 结束以后琴弦不能再按
    $ wrong = played != motif[:len(played)]
    $ done = wrong or len(played) == len(motif)
    $ hear = song.get("hear", motif)

    modal True
    if by_ear:
        on "show" action Play("audio", [ "audio/notes/%s/%d.ogg" % (notes, k) for k in hear ])
    zorder 60
    frame:
        # 照 spell_input：盖住右栏, 左边地图不动
        padding (0, 0)
        xpos 960
        ypos 75
        xsize 960
        ysize 1005
        background Solid("#2a231a")

        vbox:
            xpos 40
            ypos 120
            spacing 48

            # ① 曲谱：已经弹到的变亮
            # 靠耳朵学：提示和“再听一遍”（只在 by_ear 时出现）
            if by_ear:
                hbox:
                    spacing 32
                    text "伊斯平，尝试听一下。"
                    text "还能试 [tries_left] 次" size 24 color "#9a8f7e"
                    textbutton "再听一遍" action Play("audio", [ "audio/notes/%s/%d.ogg" % (notes, k) for k in hear ])

            # ① 曲谱：已经弹到的变亮
            hbox:
                spacing 24
                for i, s in enumerate(motif):
                    text (str(s) if (not by_ear or i < len(played)) else "?") color ("#e8c170" if i < len(played) else "#6a6a72")

            # ② 琴弦：一根弦一行。左边是编号, 右边一条细线当弦；整行都能点
            vbox:
                spacing 8
                for k in range(1, song["strings"] + 1):
                    button:
                        xsize 820
                        ysize 56
                        sensitive not done
                        # 鼠标移上去, 这一行微微亮一点
                        hover_background Solid("#ffffff12")
                        action [Play("audio", "audio/notes/%s/%d.ogg" % (notes, k)), SetScreenVariable("played", played + [k])]
                        hbox:
                            spacing 24
                            yalign 0.5
                            text str(k) size 28 color "#c9b48a" yalign 0.5
                            # 低音弦粗一点、高音弦细一点：1 号弦 6 像素, 往后每根细一像素
                            add Solid("#8a7a5a", xsize=700, ysize=7 - k) yalign 0.5
                    # 键盘照旧
                    if not done:
                        key ("K_%d" % k) action [Play("audio", "audio/notes/%s/%d.ogg" % (notes, k)), SetScreenVariable("played", played + [k])]
            # 先判断弹错, 再判断弹满：弹错优先
    if wrong:
        if tries_left > 1:
            timer 0.4 action [SetScreenVariable("played", []), SetScreenVariable("tries_left", tries_left - 1)]
        else:
            timer 0.4 action Return(False)
    elif done:
        timer 0.6 action Return(True)