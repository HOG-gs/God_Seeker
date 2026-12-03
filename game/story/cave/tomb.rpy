# 墓室：王冠骑士史东的墓。设计见 Claude Docs 的“墓室草稿”。
# 地图节点：cave_tomb，入口 label：tomb_enter，中枢：tomb_menu。第一次走进来才出现在地图上。
# 通向：侧殿（小石门）；封印门（从里面拉开铁闩以后）；内厅（推开后墙暗门以后, inner.rpy）。
# 写的 visited 标记：tomb.seen、tomb.coffin.visited、tomb.epitaph.visited、tomb.wall.visited、tomb.niche.visited、
#                    tomb.scrape.visited、tomb.seal.visited、tomb.backwall.visited、
#                    tomb.effigy.history_tried、tomb.oath.history_tried、tomb.rose.seen、tomb.niche.taken、
#                    tomb.trap.sprung、tomb.door.opened；拉开铁闩时写 seal.opened
# 读写的变量：bones_state（拉开铁闩会吵醒还在沉睡的残骨）、hp
# 给出的线索：empty_tomb、crown_order、knight_oath、solamnic_oath、knight_stone（前两条历史都过了合成）、empty_wall、scrape
# 给出的道具：silver_chalice、ancient_gold、crown_ring（供龛）

label tomb_enter:
    if "tomb.seen" not in visited:
        $ visited.add("tomb.seen")
        # 从哪边进来, 看到的门在不同的方向（last_node 由 enter_location 记下）
        if last_node == "cave_sidehall":
            "寒气迎面而来。门后是一间低矮的拱顶石室，正中央横着一口巨大的石棺。右手边立着一扇高大的石门，你只看得见它的背面。"
        else:
            "石门后面是一间低矮的拱顶石室，正中央横着一口巨大的石棺。左手边还有一扇小一些的石门，虚掩着。这里的温度让你忍不住发抖了。"

label tomb_menu:
    if torch_lit:
        $ tomb_title = "火光照不到拱顶的最高处。"
    else:
        $ tomb_title = "你在黑暗里摸到了冰凉的石棺边缘。"
    $ hub_coffin = hub_text("tomb.coffin")
    $ hub_epitaph = hub_text("tomb.epitaph")
    $ hub_wall = hub_text("tomb.wall")
    $ hub_niche = hub_text("tomb.niche")
    $ hub_scrape = hub_text("tomb.scrape")
    $ hub_backwall = hub_text("tomb.backwall")

    menu:
        "[tomb_title]"

        "[hub_coffin]":
            jump tomb_coffin

        "[hub_epitaph]":
            jump tomb_epitaph

        "[hub_wall]":
            $ visited.add("tomb.wall.visited")
            if has_clue("empty_wall"):
                "铁钩还是空的。"
            else:
                "棺头的墙上钉着一排铁钩，本该挂着他生前的盔甲和兵器。现在全空了，只有墙上留着几块风化得浅一些的印子：看起来是一顶头盔，一面盾，一把长剑。"
                $ gain_clue("empty_wall")
            jump tomb_menu

        "[hub_niche]":
            jump tomb_niche

        "[hub_scrape]":
            $ visited.add("tomb.scrape.visited")
            if has_clue("scrape"):
                "划痕一直延伸到后墙根下。"
            else:
                "地上的灰很厚。石板上有一道细长的划痕，像是剑尖一路拖在地上，从石棺边一直延伸到后墙。"
                $ gain_clue("scrape")
            jump tomb_menu

        # 看过划痕才出现；暗门开了以后变成“走进内厅”
        "[hub_backwall]" if has_clue("scrape") and "tomb.door.opened" not in visited:
            jump tomb_backwall

        "穿过后墙的暗门，走进内厅" if "tomb.door.opened" in visited:
            $ enter_location("cave_inner")
            jump inner_enter

        # 封印门的背面：没开时去拉铁闩, 开了以后直接出去
        "走到那扇高大石门的背面" if "seal.opened" not in visited:
            jump tomb_seal

        # 走小门进来的人可能还没去过外厅, 不写“回到”
        "从封印门出去" if "seal.opened" in visited:
            $ enter_location("cave_seal")
            jump seal_menu

        "穿过小石门，回到侧殿" if "sidehall.seen" in visited:
            $ enter_location("cave_sidehall")
            jump sidehall_enter

        # 走正门进来的人还没见过侧殿
        "推开那扇虚掩的小石门" if "sidehall.seen" not in visited:
            $ enter_location("cave_sidehall")
            jump sidehall_enter

# ---------- 石棺：卧像、棺底的玫瑰 ----------

label tomb_coffin:
    $ visited.add("tomb.coffin.visited")
    if has_clue("empty_tomb"):
        "石棺静静地横在那里，棺盖还是斜搭在棺沿上。{nw}"
    else:
        "棺盖上刻着一个穿全副盔甲的卧像，双手合十，胸前的盾上刻着一顶王冠。棺盖被推开了一半，斜搭在棺沿上。"
        # 停顿：“空的”在安静里出现, 读完再把神殿曲放回来
        $ music_hush()
        "你往里看了一眼——空的。棺盖内侧布满了划痕，是从里面顶开的。"
        # ⑥（作者已定）
        if from_village():
            "昨晚全场哄笑的那一嗓子冒了出来：“骑士醒啦！”哈哈，现在还笑吗，伊斯平。"
        $ gain_clue("empty_tomb")
        $ music_resume()

label tomb_coffin_menu:
    $ tag_history = check_tag("history", 12)

    menu:
        # 只能试一次；灵感重掷就是第二次机会（和篝火的求生一样）
        "端详卧像 [tag_history]" if "tomb.effigy.history_tried" not in visited:
            $ visited.add("tomb.effigy.history_tried")
            call do_check("history", 12, partial=False)
            if _return["result"] == "success":
                "盾上的王冠——你在故事里听过，这是索兰尼亚骑士里王冠骑士团的纹章。"
                $ gain_clue("crown_order")
                call tomb_knight_stone
            else:
                "王冠……好像听说过，但是想不起来。"
            jump tomb_coffin_menu

        "往棺里看" if "tomb.rose.seen" not in visited:
            $ visited.add("tomb.rose.seen")
            "棺底躺着一枝玫瑰。你伸手去捡，指尖刚碰到，它就碎成了一撮灰。"
            jump tomb_coffin_menu

        "先不看了":
            jump tomb_menu

# ---------- 墓志 ----------

label tomb_epitaph:
    $ visited.add("tomb.epitaph.visited")
    # 黑暗里读墓志：和外厅一样只试一次（hall_look）。字是刻的, 没看清可以用手指摸；抄过书的人摸字有优势
    if not has_clue("knight_oath"):
        call hall_look("investigation", "tomb.epitaph.read", touch=True, adv=(origin == "scribe"))
        if not _return:
            jump tomb_menu
        $ visited.add("tomb.epitaph.read")
        if _return == "touch":
            # 作者已润色 2026-11-21
            if origin == "scribe":
                "因为你过去临摹过一些古代文字的经历，辨别这些刻痕并不是难事。"
            "你用指尖顺着棺身，一个字一个字地摸过去。刻痕很深："
        else:
            "棺身四周刻着一圈字："
        "史东。荣耀即是吾命。"
        $ gain_clue("knight_oath")
    else:
        "史东。荣耀即是吾命。{nw}"

label tomb_epitaph_menu:
    $ tag_history = check_tag("history", 12)

    menu:
        "想想这句话 [tag_history]" if "tomb.oath.history_tried" not in visited:
            $ visited.add("tomb.oath.history_tried")
            call do_check("history", 12, partial=False)
            if _return["result"] == "success":
                "“荣耀即是吾命”——这是索兰尼亚骑士的誓词。"
                $ gain_clue("solamnic_oath")
                call tomb_knight_stone
            else:
                "这句话虽然很酷，但是你却毫无印象。"
            jump tomb_epitaph_menu

        "先不看了":
            jump tomb_menu

# 两个历史检定都过了：合成“王冠骑士史东”。在拿到第二条的地方调用, 拿齐了才会说话
label tomb_knight_stone:
    if has_clue("crown_order") and has_clue("solamnic_oath") and not has_clue("knight_stone"):
        "你明白了，这里葬着的是一位索兰尼亚的王冠骑士，史东。"
        "这是一位伟大的骑士，伊斯平。"
        $ gain_clue("knight_stone")
    return

# ---------- 供龛：陪葬品, 可以拿走 ----------

label tomb_niche:
    $ visited.add("tomb.niche.visited")
    if "tomb.niche.taken" in visited:
        "供龛已经空了。"
        jump tomb_menu

    "棺脚的墙上凿着一个小龛，堆满了当年的供品：一只发黑的银圣杯，杯沿镶着几颗小宝石；一只绣着王冠的钱袋，里面是古金币；还有一枚刻着王冠的金戒指。"

    menu:
        "都拿走":
            $ visited.add("tomb.niche.taken")
            $ gain_items({"silver_chalice": 1, "ancient_gold": 12, "crown_ring": 1})
            "你把供品一样一样收进了包里。"
            jump tomb_menu

        "还是算了":
            jump tomb_menu

# ---------- 后墙：暗门和暗箭 ----------

label tomb_backwall:
    $ visited.add("tomb.backwall.visited")
    "划痕在后墙根下断掉了。墙上刻着一个展开双翼的人像，翅膀的右边覆盖着灰尘。{nw}"

label tomb_backwall_menu:
    menu:
        "按下左翼":
            $ visited.add("tomb.door.opened")
            $ play_sfx("door_open.mp3")
            # ---- 改稿（36），旧稿注释在下面 ----
            # [改稿前] "石翼哔地陷了进去，整面墙沉沉地转开了一道缝。"
            "石翼往里沉了一指。缝里落下一线灰，接着，整面墙慢慢转开。"
            # 进门前的预感：让玩家知道后面是 Boss, 该先去休息、把线索找齐
            "门缝里传来很轻的甲片碰撞声。"
            $ revealed.add("cave_inner")
            jump tomb_menu

        # 经典的墓穴暗箭：只射一次。选项上不标检定, 不然一眼就看穿是陷阱
        "按下右翼" if "tomb.trap.sprung" not in visited:
            $ visited.add("tomb.trap.sprung")
            "哔嗒一声，人像的双眼里射出两支锈蚀的短箭！"
            call do_check("acrobatics", 12, partial=False, sight=True)
            if _return["result"] == "success":
                "你一偏头，箭擦着你的耳朵钉进了对面的墙里。"
            else:
                "箭扑地扎进了你的肩膀。"
                # 冲突外的伤最多扣到 1, 不会在这里倒下
                $ hp = max(hp - 3, 1)
                $ play_sfx("map_hurt.mp3")
            jump tomb_backwall_menu

        "按下右翼" if "tomb.trap.sprung" in visited:
            "右翼又陷了进去，什么也没发生。箭已经射完了。"
            jump tomb_backwall_menu

        "先不动它":
            jump tomb_menu

# ---------- 封印门的背面：从里面拉开铁闩 ----------

label tomb_seal:
    $ visited.add("tomb.seal.visited")
    "门的背面什么都没有，只横着一根粗大的铁闩。"

    menu:
        "拉开铁闩":
            $ visited.add("seal.opened")
            # 从里面拉开也算封印门开了, 和 seal_open 一样推进主线
            $ story_stage = max(story_stage, STAGE_SEAL_OPEN)
            $ revealed.add("cave_seal")
            $ play_sfx(["door_lock.mp3", "door_open.mp3"])
            # 在外面见过这扇门的人才认得门外的路
            # ---- 改稿（36），旧稿注释在下面 ----
            # [改稿前] if "seal.seen" in visited:
                # [改稿前] "你咬着牙把铁闩拉了出来。石门吁的一声向外荡开，门外是你走过的那条黑暗通路。"
            # [改稿前] else:
                # [改稿前] "你咬着牙把铁闩拉了出来。石门吁的一声向外荡开，门外是一条漆黑的通路。"
            "你把铁闩从槽里一点点拖出来。闩头一脱，门往外荡了半尺，门底一路磨着石地。"
            if "seal.seen" in visited:
                "门外是你走过的那条黑暗通路。"
            else:
                "门外是一条漆黑的通路。"
            # 动静太大：外厅那堆骨头要是还在沉睡, 就被吵醒了, 下次走进外厅直接开打（hall_enter）
            if bones_state == "dormant":
                $ bones_state = "awake"
                $ visited.add("hall.bones.seal_woken")
            jump tomb_menu

        "先不动它":
            jump tomb_menu

