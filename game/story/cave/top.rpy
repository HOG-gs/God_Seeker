# 洞顶：岩厅左上方石壁上的平台。隐藏地点, 爬上来才出现在地图上（mouth_climb）。
# 地图节点：cave_top，入口 label：top_enter。
# 通向：洞穴口（mouth_menu）。
# 写的 visited 标记：top.seen，top.niche.searched，top.branches.searched，top.view.perception_tried
# 读写的变量：inspiration、inventory（壁龛供奉）
# 给出的线索：pilgrim_path
# 给出的道具：wood

label top_enter:
    if "top.seen" not in visited:
        $ visited.add("top.seen")
        "你翻上石台，喘了口气。这里比下面干燥但是凉快，你能感到风从石缝里钻过来。靠里的石壁上凿着一个小小的壁龛，而在角落里堆着些干枯的枝条。感觉很久很久没人来过了……"
        "你似乎发现了个好地方。"
    else:
        "你又回到了这块石台上。"

label top_menu:
    $ tag_perception = check_tag("perception", 12)
    $ hub_niche = hub_text("top.niche")
    $ hub_branches = hub_text("top.branches")

    menu:

        "[hub_niche]":
            $ visited.add("top.niche.visited")
            if "top.niche.searched" in visited:
                "壁龛里什么都没有了。"
                "但是你好像能做点什么……"
            else:
                $ visited.add("top.niche.searched")
                "壁龛里积着厚厚的灰。"
                "特地凿在这么高的地方，这当初的人还真是虔诚。"
            jump top_menu

        # 翻过壁龛才出现。从背包里选一件放进去；效果只有古旧的钱币。
        "在壁龛里放点什么" if "top.niche.searched" in visited and inventory:
            call screen belongings(pick=True, only="items")
            $ picked = _return
            if not isinstance(picked, str):
                "你想了想，还是把背包合上了。"
            elif picked != "old_coins":
                # ---- 改稿（29），旧稿注释在下面 ----
                # [改稿前] "你把它放进壁龛，等了一会儿。但是什么也没有发生。"
                # [改稿前] "啧。"
                # [改稿前] "好好想想，伊斯平。"
                "你把它放在灰上。等了一会儿，洞里只听得见风声。你伸手把它揣了回来。"
            elif inspiration >= INSPIRATION_MAX:
                # ---- 改稿（29），旧稿注释在下面 ----
                # [改稿前] "你拿着钱币比划了一下，又收了回去。"
                # [改稿前] "别当傻子！伊斯平。"
                "钱币刚碰到石面，你就收了手。刚才爬上来时那股清明劲儿还在。先留着吧。"
            else:
                $ lose_item("old_coins")
                $ inspiration += 1
                # ---- 改稿（29），旧稿注释在下面 ----
                # [改稿前] "钱币落在厚厚的灰上，接着变成了灰的一部分。你觉得脑子清醒了些。"
                # [改稿前] "这是什么戏法，开什么玩笑！"
                "钱币在石面上转了半圈。等你伸手去按，指腹底下只剩下一层灰。方才想不通的那一点，忽然有了头绪。"
            jump top_menu

        "[hub_branches]":
            $ visited.add("top.branches.visited")
            if "top.branches.searched" in visited:
                "只剩下一些一碰就碎的渣子。"
            else:
                $ visited.add("top.branches.searched")
                "不知道是什么东西留下的窝。但是这些枯枝还能派上些用处。"
                $ gain_item("wood", 2)
            jump top_menu

        # 只能试一次；灵感重掷就是第二次机会
        "俯瞰岩厅 [tag_perception]" if "top.view.perception_tried" not in visited:
            $ visited.add("top.view.perception_tried")
            call do_check("perception", 12, partial=False)
            $ check = _return
            if check["result"] == "success":
                "你在下面的时候完全没发现，不过从这里看就很明显了。地面上有一道浅浅的磨痕，从洞口经过石碑，一直通向深处。"
                $ gain_clue("pilgrim_path")
            else:
                "你看了半天，只看出下面是一片黑乎乎的地面。"
            jump top_menu

        "爬下去":
            $ enter_location("cave_mouth")
            "你扒着石缝，一点一点蹭回了地面。"
            jump mouth_menu
