screen lute_play(song_id):
    default played = []
    $ song = SONGS[song_id]
    $ motif = song["motif"]
        # 弹错了 / 弹满了：两种都算结束, 结束以后琴弦不能再按
    $ wrong = played != motif[:len(played)]
    $ done = wrong or len(played) == len(motif)

    modal True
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
            hbox:
                spacing 24
                for i, s in enumerate(motif):
                    text str(s) color ("#e8c170" if i < len(played) else "#6a6a72")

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
                        action [Play("audio", "audio/notes/%s/%d.ogg" % (song_id, k)), SetScreenVariable("played", played + [k])]
                        hbox:
                            spacing 24
                            yalign 0.5
                            text str(k) size 28 color "#c9b48a" yalign 0.5
                            # 低音弦粗一点、高音弦细一点：1 号弦 6 像素, 往后每根细一像素
                            add Solid("#8a7a5a", xsize=700, ysize=7 - k) yalign 0.5
                    # 键盘照旧
                    if not done:
                        key ("K_%d" % k) action [Play("audio", "audio/notes/%s/%d.ogg" % (song_id, k)), SetScreenVariable("played", played + [k])]
            # 先判断弹错, 再判断弹满：弹错优先
    if wrong:
        timer 0.4 action Return(False)
    elif done:
        timer 0.6 action Return(True)