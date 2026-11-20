# 话题表：NPC id → {线索或物品 id → 回应 label}。几条线索可以指向同一个回应；
# "_default" 是兜底：挑到表里没有的东西时用。
# 回应 label 里可以读 topic_picked（这次挑的是哪一条）, 几条共用一个回应时按它换开场白。
define TOPICS = {
    "becklin": {
        "forerunner": "becklin_on_forerunner",
        "hall_deduction": "becklin_on_forerunner",   # 那个人的死：也是讲外乡人
        "prayer_first": "becklin_on_prayer",         # 祷文：哪一段都讲“跟我那首歌对得上”, 开场白按挑的那段说
        "prayer_second": "becklin_on_prayer",
        "prayer_third": "becklin_on_prayer",
        "prayer_lightbearer": "becklin_on_prayer",
        "knight_stone": "becklin_on_stone",
        "crown_order": "becklin_on_crest",           # 王冠纹章 / 王冠金戒指：她只知道街上见过的骑士盾上不是王冠
        "crown_ring": "becklin_on_crest",
        "knight_oath": "becklin_on_oath",            # 墓志铭
        "empty_wall": "becklin_on_hooks",            # 空着的铁钩
        "priest_booklet": "becklin_on_priest",       # 祭司的册子
        "skeleton": "becklin_on_skeleton",
        "_default": "becklin_on_other",              # 挑到表里没有的：“你拿这个给我看干嘛？”
    },
    # 第一章节庆夜里, 码头尽头的旧船上（story/village/night.rpy）
    "becklin_night": {
        "pendant": "becklin_n_pendant",
        "harvest_song": "becklin_n_song",
        "stranger": "becklin_n_stranger",
        "treasure_map": "becklin_n_map",
        "_default": "becklin_on_other",
    },
}

# 这次从笔记里挑的是哪一条（线索或道具 id）, talk_notes 写, 回应 label 读
default topic_picked = None

init python:
    def topic_label(npc, tid):
        if tid in TOPICS[npc]:
            return TOPICS[npc][tid]
        else:
            return TOPICS[npc]["_default"]

    # 手里还有没讲过的话题吗：有这条线索（或这件东西）、对应的回应还没讲过。兜底不算
    def topics_left(npc):
        for tid, lbl in TOPICS[npc].items():
            if tid != "_default" and (has_clue(tid) or has_item(tid)) and ("talked." + lbl) not in visited:
                return True
        return False

    # 讲过的话题：按话题表里的顺序列出回应 label, 不重复
    def topics_told(npc):
        told = []
        for lbl in TOPICS[npc].values():
            if ("talked." + lbl) in visited and lbl not in told:
                told.append(lbl)
        return told

# 从笔记里挑一件说：所有 NPC 共用。讲过的回应不再重复，兜底可以重复。
# 返回 True = 讲了一件新的事（第 5 步 F 段“她开始不信”要靠它来数）
# tab：打开时先显示哪一页（"notes" 笔记 / "items" 随身物品）。两页都能挑
label talk_notes(npc, tab="notes"):
    # 1. 打开笔记本挑一条
    call screen belongings(pick=True, tab=tab)
    $ picked = _return
    if not isinstance(picked, str):
        return False

    # 2. 查话题表
    $ topic_picked = picked
    $ lbl = topic_label(npc, picked)
    $ is_default = (lbl == TOPICS[npc]["_default"])

    # 3. 讲过了就不再讲
    if not is_default and ("talked." + lbl) in visited:
        # 待润色：
        "这件事你刚才已经说过了。"
        return False

    # 4. 回应还没写的先挡住（第 3 步写完就用不到了，留着当保险）
    if not renpy.has_label(lbl):
        "（还没写：[lbl]）"
        return False

    # 5. 跳过去讲，讲完记下来
    call expression lbl
    if is_default:
        return False
    $ visited.add("talked." + lbl)
    return True
