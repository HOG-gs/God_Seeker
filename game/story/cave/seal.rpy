# 封印门：外厅往里走的大石门。设计见 Claude Docs 的“封印门草稿”。
# 地图节点：cave_seal，入口 label：seal_enter，中枢：seal_menu。在外厅选“往前走”、第一次走到这里才出现在地图上。
# 通向：外厅。门开了之后通往墓室（tomb.rpy）。隐藏侧道绕到侧殿, 不经过这里。
# 门也能从墓室那边拉开铁闩打开（tomb_seal）, 写的是同一个 seal.opened。
# 写的 visited 标记：seal.seen，seal.opened
# 读写的变量：seal_runes（亮了几枚符文）、exhaustion
# 给出的线索：prayer_third
#
# 开门的四种方式（结果暂时一样）：
#   钥匙：从随身物品里选 bone_key。
#   祷文：按顺序选三段祷文（prayer_first → prayer_second → prayer_third），三枚符文一颗一颗亮起；
#         顺序错了, 已经亮的全部熄灭, 从头再来。
#   撬门：选洞穴口拿到的手杖，不用检定，一定撬开，得到 1 级力竭。动静太大, 会吵醒外厅还在沉睡的残骨。
#   隐藏侧道：在洞穴通道那边, 不在这里。

# 三段祷文的顺序：选到第几段, 就要是这张表里的第几个
define SEAL_PRAYERS = ["prayer_first", "prayer_second", "prayer_third"]


label seal_enter:
    if "seal.opened" in visited:
        jump seal_menu
    if "seal.seen" not in visited:
        $ visited.add("seal.seen")
        "你走到通路的尽头。一扇高过头顶的石门堵住了去路，门缝里嵌着暗淡的三枚符文。门中央有一个锁孔。"
        # ⑥ 第一眼（作者已定）：副歌里“石头砌的门”
        if from_village():
            "“石头砌的门……”"

label seal_menu:
    if "seal.opened" in visited:
        jump seal_open_menu
    # 门还关着：没有音乐（area_music）。读档、重载时人已经在门前, 这里再对一下
    $ area_music("cave_seal")

    menu:
        "石之门一动不动。"

        # 第三段祷文刻在门顶, 直接能读
        "门顶的字" if not has_clue("prayer_third"):
            "[PRAYER_3]"
            "你念完最后一个字，后颈一凉。门后面，或者更遥远的地方，有什么东西在看着你。"
            $ gain_clue("prayer_third")
            call seal_song_missing
            jump seal_menu

        # ---- 改稿（34），旧稿注释在下面 ----
        # [改稿前] "你要怎么做呢？":
        "从行囊或笔记里找个办法开门":
            call screen belongings(pick=True)
            $ picked = _return
            if not isinstance(picked, str):
                jump seal_menu
            elif picked == "bone_key":
                $ play_sfx(["door_lock.mp3", "door_open.mp3"])
                "你把钥匙插进锁孔。你使劲一拧，哔嗒一声，门打开了。"
                jump seal_open
            elif picked == "pilgrim_staff":
                $ play_sfx("door_open.mp3")
                "你把手杖卡进门缝，一点一点地撬。不知过了多久，门终于让开了一道只够侧身的缝。"
                "你累得两臂发麻。"
                # 改稿（35）：撬开的门只开一道缝, 后面的说明和按钮跟着变
                $ visited.add("seal.pried")
                $ gain_exhaustion(1)
                # 撬门的动静把外厅那堆骨头吵醒了, 回外厅时直接开打（hall_enter）
                if bones_state == "dormant":
                    $ bones_state = "awake"
                    $ visited.add("hall.bones.seal_woken")
                    "身后的外厅里传来一阵骨头碰撞的声响。"
                jump seal_open
            elif picked in SEAL_PRAYERS:
                jump seal_prayer
            else:
                "什么也没有发生。"
                jump seal_menu

        # 不用地图的人也能回去。走 hall_enter：残骨被吵醒的话一进门就开打
        "往回走，回到外厅":
            $ enter_location("cave_hall")
            jump hall_enter

# 念祷文：选对了下一段, 亮一枚符文；选错了, 全部熄灭
label seal_prayer:
    if picked == SEAL_PRAYERS[seal_runes]:
        $ seal_runes += 1
        # 每念对一段, 一个成功的声音。门是“无声地滑开”的, 不放开门声
        $ play_sfx("inspiration.mp3")
        if seal_runes == 1:
            "你念出第一段。第一枚符文亮了起来。"
        elif seal_runes == 2:
            "你接着念出第二段。第二枚符文也亮了。"
        else:
            "你念出最后一段。三枚符文全亮了，门无声地滑开了。"
            jump seal_open
    else:
        $ seal_runes = 0
        "符文闪了一下，又一颗一颗全暗了下去。好像不是这么念的。"
    jump seal_menu

label seal_open:
    $ visited.add("seal.opened")
    # 主线推进到“封印门开了”。用 max 只升不降：已经走得更远的进度不会被拉回来
    $ story_stage = max(story_stage, STAGE_SEAL_OPEN)
    $ seal_runes = 0
    # 门开了：洞穴曲慢慢回来
    $ music_resume()
    jump seal_menu

# 门开着：往里是墓室, 往外是外厅。从墓室拉开铁闩出来的人可能还没去过外厅, 选项换个说法
# ---- 改稿（35），旧稿注释在下面 ----
# [改稿前] label seal_open_menu:
    # [改稿前] menu:
        # [改稿前] "石门敞开着。"
label seal_open_menu:
    # 撬开的只有一道缝（35）, 待润色
    if "seal.pried" in visited:
        $ seal_cap = "石门还卡在那儿。侧过肩，刚好能挤过去。"
        $ seal_go = "侧身挤进墓室"
    else:
        $ seal_cap = "石门已经敞开。"
        $ seal_go = "穿过石门，走进墓室"
    menu:
        "[seal_cap]"

        # 从里面开门的人也能读到门顶的第三段祷文
        "门顶的字" if not has_clue("prayer_third"):
            "[PRAYER_3]"
            "你念完最后一个字，后颈一凉。门后面，或者更遥远的地方，有什么东西在看着你。"
            $ gain_clue("prayer_third")
            call seal_song_missing
            jump seal_open_menu

        # ---- 改稿（35），旧稿注释在下面 ----
        # [改稿前] "穿过封印门，走进墓室":
        "[seal_go]":
            $ enter_location("cave_tomb")
            jump tomb_enter

        "往回走，回到外厅" if "cave_hall" in revealed:
            $ enter_location("cave_hall")
            jump hall_enter

        "顺着门外的通路走下去" if "cave_hall" not in revealed:
            $ enter_location("cave_hall")
            jump hall_enter


# 老歌里少了的一段（作者已定加入, 2026-11-21）：只在第一章（从村子来）有。
# 丰收之歌的古调只有创世的前两段（SONG_ANCIENT 到“护之，而不驱之”就完了）, 门顶这一句（幽者不肯起誓）歌里一个字都没有。
# 对上 08-world“那首老歌的写法”：整段缺的第三段就是新信息。文字是 Claude 的占位, 作者已润色 2026-11-21
label seal_song_missing:
    if from_village() and has_clue("harvest_song") and not has_clue("song_missing_verse"):
        "你在心里把那首歌从头唱到尾。好像根本没有这一句。"
        "不论你怎么回想，那个老头教的古调到“护之，而不驱之”就结束了。"
        $ gain_clue("song_missing_verse")
    return
