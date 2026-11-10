# 封印门：外厅往里走的大石门。设计见 Claude Docs 的“封印门草稿”。
# 地图节点：cave_seal，入口 label：seal_enter，中枢：seal_menu。在外厅选“往前走”、第一次走到这里才出现在地图上。
# 通向：外厅。门开了之后通往墓室（还没做, 现在显示“未完待续”）。隐藏侧道绕到侧殿, 不经过这里。
# 写的 visited 标记：seal.seen，seal.opened
# 读写的变量：seal_runes（亮了几枚符文）、exhaustion
# 给出的线索：prayer_third
#
# 开门的四种方式（结果暂时一样）：
#   钥匙：从随身物品里选 bone_key。
#   祷文：按顺序选三段祷文（prayer_first → prayer_second → prayer_third），三枚符文一颗一颗亮起；
#         顺序错了, 已经亮的全部熄灭, 从头再来。
#   撬门：选洞穴口拿到的手杖，不用检定，一定撬开，得到 1 级力竭。
#   隐藏侧道：在洞穴通道那边, 不在这里。

# 三段祷文的顺序：选到第几段, 就要是这张表里的第几个
define SEAL_PRAYERS = ["prayer_first", "prayer_second", "prayer_third"]


label seal_enter:
    if "seal.opened" in visited:
        jump seal_menu
    if "seal.seen" not in visited:
        $ visited.add("seal.seen")
        "你走到通路的尽头。一扇高过头顶的石门堵住了去路，门缝里嵌着暗淡的三枚符文。门中央有一个锁孔。"

label seal_menu:
    if "seal.opened" in visited:
        # 待设计：墓室
        "（门已经开了。未完待续：墓室。）"
        jump hall_menu_from_seal

    menu:
        "石之门一动不动。"

        # 第三段祷文刻在门顶, 直接能读
        "门顶的字" if not has_clue("prayer_third"):
            "[PRAYER_3]"
            "你念完最后一个字，后颈一凉。门后面，或者更遥远的地方，有什么东西在看着你。"
            $ gain_clue("prayer_third")
            jump seal_menu

        "你要怎么做呢？":
            call screen belongings(pick=True)
            $ picked = _return
            if picked is None:
                jump seal_menu
            elif picked == "bone_key":
                "你把钥匙插进锁孔。你使劲一拧，哔嗒一声，门打开了。"
                jump seal_open
            elif picked == "pilgrim_staff":
                "你把手杖卡进门缝，一点一点地撬。不知过了多久，门终于让开了一道只够侧身的缝。"
                "你累得两臂发麻。"
                $ gain_exhaustion(1)
                jump seal_open
            elif picked in SEAL_PRAYERS:
                jump seal_prayer
            else:
                "什么也没有发生。"
                jump seal_menu

        # 不用地图的人也能回去
        "往回走，回到外厅":
            $ enter_location("cave_hall")
            jump hall_menu

# 念祷文：选对了下一段, 亮一枚符文；选错了, 全部熄灭
label seal_prayer:
    if picked == SEAL_PRAYERS[seal_runes]:
        $ seal_runes += 1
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
    $ seal_runes = 0
    jump seal_menu

# 门开了之后先回到这里：墓室还没做, 暂时只能回外厅
label hall_menu_from_seal:
    $ enter_location("cave_hall")
    jump hall_menu
