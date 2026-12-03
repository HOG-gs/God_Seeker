# 坍塌通道：外厅右手边碎石窄口里的储藏室。设计见 Claude Docs 的“坍塌通道与隐藏侧道草稿”。
# 地图节点：cave_collapse，入口 label：collapse_enter，中枢：collapse_menu。第一次挤进来才出现在地图上。
# 通向：外厅。先行者想逃到这里, 其实是条死路。
# 写的 visited 标记：collapse.seen、hall.gap.visited、collapse.crates.visited、collapse.bags.visited、collapse.wall.visited
# 给出的道具：wood ×2、bandage ×1、rations ×2
# 给出的线索：dead_end

label collapse_enter:
    # 外厅那个选项换成“之后”的说法
    $ visited.add("hall.gap.visited")
    if "collapse.seen" not in visited:
        $ visited.add("collapse.seen")
        "你侧过身，把盾牌抱在胸前，一点一点地从碎石之间挤了过去。"
        "缝隙后面是一间低矮的石室。靠墙摆着几只木箱，墙上钻了一排木桩，挂着几个布袋。石室尽头的整面墙都塌了下来。看样子是个储藏室。"
        "可以休息一下了，伊斯平。"

label collapse_menu:
    $ hub_crates = hub_text("collapse.crates")
    $ hub_bags = hub_text("collapse.bags")
    $ hub_wall = hub_text("collapse.wall")

    menu:
        "储藏室里很安静。"

        "[hub_crates]":
            if "collapse.crates.visited" in visited:
                "箱子已经空了。"
            else:
                $ visited.add("collapse.crates.visited")
                "箱子里码着几捆木柴，居然还很干燥。"
                $ gain_item("wood", 2)
            jump collapse_menu

        "[hub_bags]":
            if "collapse.bags.visited" in visited:
                "布袋已经空了。"
            else:
                $ visited.add("collapse.bags.visited")
                # ---- 改稿（33），旧稿注释在下面 ----
                # [改稿前] "布袋里是几卷绷带和用油纸包好的干粮。"
                "布袋里是几卷绷带和用油纸包好的干粮。油纸还封得严实。你掰下一角，饼硬得硌牙。泡开还能吃。"
                $ gain_items({"bandage": 1, "rations": 2})
            jump collapse_menu

        "[hub_wall]":
            if "collapse.wall.visited" in visited:
                "墙还是那面墙，堵得严严实实。"
            else:
                $ visited.add("collapse.wall.visited")
                "碎石从地面一直堵到顶上，这里已经被堵死了。"
                $ gain_clue("dead_end")
            jump collapse_menu

        "挤回外厅":
            $ enter_location("cave_hall")
            jump hall_menu
