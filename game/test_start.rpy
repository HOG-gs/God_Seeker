# 调试入口：跳过开场, 直接从第一章下午的某个地点开始（script.rpy 的 START_LABEL 指到这里）。
# 下午的状态照“回过家、地图全开”摆好：下午的地点都画出来, 背包打开, 吊坠、钱、长剑、皮甲在身上。
# 要一个一个地点调试：在 TEST_PLACES 里加一行（地图节点 id, 选项上写的字）就行。
# 调试完把 START_LABEL 改回 "village_intro"（或者山洞 Demo 的 "mouth_intro"）。

define TEST_PLACES = [
    ("village_herb", "婆婆的草药小屋"),
    ("village_home", "家里（自由逛，可以等到天黑）"),
]

label test_start:
    scene black
    # 和 village_intro 一样的开局状态（不放引子和章节标题）
    $ current_node = None
    $ current_place = "渔村"
    $ inventory["pendant"] = 1
    $ inventory["coins"] = 10
    $ inventory["longsword"] = 1
    $ inventory["travel_armor"] = 1
    $ equipped["offhand"] = None
    $ divine_sight = False
    $ insp_shown = False
    $ torch_lit = True
    # 下午：回过家（afternoon.rpy 的 day_home_first 做的事）, 看过身上的东西
    # 2026-11-29：大婶改到家门口来敲门, 见过她（tree.auntie）家里才有“离开家门”
    $ visited.update(["day.home", "home.self", "hint.map", "tree.auntie", "home.waves"])
    $ bag_unlocked = True
    $ revealed = set(VILLAGE_DAY)
    $ revealed.discard("village_fishing")   # 钓鱼处到过码头才画
    # 节点地图（2026-12-02）：调试时当作都走过了, 去过的可以直接点过去
    $ nodes_entered.update(revealed)

    # 游历：大婶那里选的（影响婆婆反过来问你那一句, 和两项技能熟练）
    menu:
        "（调试）这几年在外头做什么？"

        "朝圣":
            $ origin = "pilgrim"
        "抄书":
            $ origin = "scribe"
        "山野":
            $ origin = "wilds"
        "市井":
            $ origin = "street"
    $ visited.add("origin." + origin)

    $ test_menu = [(name, nid) for nid, name in TEST_PLACES]
    # 选项是从表里拼出来的, menu 语句写不了, 直接用 NVL 菜单
    $ test_dest = nvl_menu([("（调试）从哪里开始？", None)] + test_menu)

    $ play_music(MUSIC_FESTIVAL, fade=2.0)
    show screen status_bar
    show screen left_panel
    with Dissolve(0.5)
    nvl clear
    $ enter_location(test_dest)
    $ renpy.jump(MAP_NODES[test_dest]["label"])
