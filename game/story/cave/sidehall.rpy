# 侧殿：祭司的居所、举行葬礼的地方、供奉的小殿。设计见 Claude Docs 的“侧殿草稿”。
# 地图节点：cave_sidehall，入口 label：sidehall_enter，中枢：sidehall_menu。第一次走上来才出现在地图上。
# 通向：隐藏侧道（回洞穴通道）；石门通往墓室（tomb.rpy）。
# 从侧道进来不用和外厅残骨战斗。
# 写的 visited 标记：sidehall.seen、sidehall.desk.visited、sidehall.bier.visited、sidehall.altar.visited、
#                    sidehall.door.visited、sidehall.ritual.done
# 给出的线索：priest_booklet、bier、altar_pages
# 学会的神术：初光（仪式, sidehall_ritual）

label sidehall_enter:
    if "sidehall.seen" not in visited:
        $ visited.add("sidehall.seen")
        # 从墓室那边进来：石门在身后；另一头的窄道就是隐藏侧道, 顺手把它显示在地图上
        if last_node == "cave_tomb":
            "小石门后面是一间方正的石殿。殿中央是一方长长的石台；右手边的墙下，立着一座小小的祭坛；左手边靠墙摆着一张石床和一张书桌，旁边有一条窄道弯弯曲曲地往下去了。"
            $ revealed.add("cave_side")
            # 通道那头的石板从里面一推就开, 以后在通道里也能直接“走进左边的侧道”
            $ visited.add("path.side.opened")
            # 石门就是刚走进来的那扇, 选项直接用“穿过石门去墓室”的说法
            $ visited.add("sidehall.door.visited")
            jump sidehall_menu
        "门后是一间方正的石殿。靠近你的这一侧摆着一张石床和一张书桌；殿中央是一方长长的石台；最里面的墙下，立着一座小小的祭坛。右手边还有一扇紧闭的石门。"

label sidehall_menu:
    if torch_lit:
        $ sidehall_title = "火光在侧殿的石壁上晃动。"
    else:
        $ sidehall_title = "你在黑暗里摸索着侧殿的墙壁。"
    $ hub_desk = hub_text("sidehall.desk")
    $ hub_bier = hub_text("sidehall.bier")
    $ hub_altar = hub_text("sidehall.altar")
    $ hub_door = hub_text("sidehall.door")

    menu:
        "[sidehall_title]"

        "[hub_desk]":
            jump sidehall_desk

        "[hub_bier]":
            if "sidehall.bier.visited" in visited:
                "石台还是空的。"
            else:
                $ visited.add("sidehall.bier.visited")
                "石台长得刚好能躺下一个穿着盔甲的人。台面上留着油渍，四角各刻着一道光芒。"
                $ gain_clue("bier")
            jump sidehall_menu

        "[hub_altar]":
            jump sidehall_altar

        "[hub_door]":
            if "sidehall.door.visited" not in visited:
                $ visited.add("sidehall.door.visited")
                "石门沉得很，但只是虚掩着。门后一股冷气扑面而来。"
            $ enter_location("cave_tomb")
            jump tomb_enter

        "顺着侧道回到洞穴通道":
            $ enter_location("cave_path")
            jump path_enter

# ---------- 书桌：祭司的遗言 ----------

label sidehall_desk:
    if "sidehall.desk.visited" in visited:
        "册子还摊在那一页。"
        jump sidehall_menu

    $ visited.add("sidehall.desk.visited")
    "石床上叠着一件褪了色的祭袍。书桌上摊着一本薄薄的泛黄册子，似乎只剩下了最后一页，墙上还有一盏早就干了的油灯。"
    # 停顿：祭司的遗言不配音乐, 读完再把神殿曲放回来
    $ music_hush()
    "泛黄的纸张上整整齐齐地写着："
    "[PRIEST_LETTER]"
    $ gain_clue("priest_booklet")
    $ music_resume()
    # 已经把残骨打碎了的话, 才想到外厅那堆骨头（从侧道进来的人可能还没见过它）
    if bones_state == "destroyed":
        "外厅那堆骨头……不会就是他吧。"
        "我去，那我真是大不敬了。您行行好，我不是故意的。"
    jump sidehall_menu

# ---------- 祭坛：残页和仪式 ----------

label sidehall_altar:
    $ visited.add("sidehall.altar.visited")
    if "sidehall.ritual.done" in visited:
        "祭坛静静地立在那里。吊坠贴在你的胸口，温温的。{nw}"
    else:
        # ---- 改稿（31），旧稿注释在下面 ----
        # [改稿前] "祭坛只到你的腰。台面上刻着和洞口石碑上一样的光芒，光芒下压着几张残页。{nw}"
        if "mouth.stele.looked" in visited:
            "你认得那几道朝上托举的线。洞口石碑上也有。线条下沿压着几张卷了边的纸。{nw}"
        else:
            "祭坛只到你腰间。几道向上舒展的线刻在石面上，下沿压着几张卷了边的纸。{nw}"

label sidehall_altar_menu:
    # 黑暗里读残页：和外厅一样只试一次, 没读出来就要等有光（hall_look）。墨写的字摸不出来, 不给摸索
    $ tag_look = look_tag("investigation", "sidehall.pages.read")

    menu:
        "拿起残页读一读 [tag_look]" if not has_clue("altar_pages"):
            call hall_look("investigation", "sidehall.pages.read")
            if _return:
                $ visited.add("sidehall.pages.read")
                "黑暗已经在侵蚀我。我必须效仿古老的仪式。跪于光前，以负光者之名请求。"
                "“为什么没有用？”"
                "后面的字迹越来越乱，反反复复写着同一句话："
                "[SPELL_DAWN]"
                "要不要试一试呢，伊斯平？"
                $ gain_clue("altar_pages")
            jump sidehall_altar_menu

        "跪在祭坛前，念出残页上的咒文" if has_clue("altar_pages") and "sidehall.ritual.done" not in visited:
            jump sidehall_ritual

        "先不看了":
            jump sidehall_menu

# 仪式：学会初光。第一次打字：玩家输入咒文（screens/spell_input.rpy）, 比对前去掉空格和标点（normalize）。
# 学会以后的法术规则在 systems/spells.rpy 和 systems/conflict.rpy。
label sidehall_ritual:
    call screen spell_input("你跪在祭坛前。要念出什么呢？")
    $ said = _return

    # 先看是不是点了“返回”（不是字符串）, 再 normalize：只有字符串能逐字遍历
    if not isinstance(said, str):
        jump sidehall_altar_menu
    if normalize(said) != normalize(SPELL_DAWN):
        "你念完了，什么也没有发生。"
        jump sidehall_ritual

    "你一字一句地念道："
    "[SPELL_DAWN]"
    "胸口微微一烫。你低头一看，那枚从小戴到大的白金吊坠正发着光。"
    "吓我一跳，这玩意儿……居然会亮？"
    "光慢慢暗了下去，但你发现，只要再念一遍，光芒就会回来。"
    "恭喜你，伊斯平。"
    $ visited.add("sidehall.ritual.done")
    $ learn_spell("dawn")
    jump sidehall_altar_menu
