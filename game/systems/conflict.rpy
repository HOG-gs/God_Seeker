# 冲突框架：规则见 docs/spec/02-systems.md 第 6 节

# 敌人表：id -> 名字、生命、AC、攻击加值、伤害、阶段表。预兆、话题、败北 label 等用到时再加。
# damage 是 (骰子个数, 骰子面数, 固定加值), (1, 6, 2) 就是 1d6+2。
# stages 从高往低排：(这一档的生命下限, 阶段名字)。

define PLAYER_AC = 15
define PLAYER_DAMAGE = (1, 8, 2)
define ENEMIES = {
    # 外厅：第一场冲突, 基础怪
    "tainted_bones": {
        "name": "邪息残骨",
        "hp": 13,
        "ac": 8,
        "attack": 2,
        "damage": (1, 6, 2),
        "stages": [
            (10, "完好"),
            (5, "拆臂"),
            (1, "骨架松动"),
            (0, "散架"),
        ],
        "intents": {
        "strike": {
            "text": "它高举手臂，下颌咔哒作响。",
            "attack_text": "注意了！骨手朝你砸了过来！",
            "hit_text": "骨手重重砸在你身上。",
            "miss_text": "骨手擦着你的肩膀挥了过去。",
            "extra_damage": 0,
            },
        "charge": {
            "text": "它骨节一节一节绷紧，身形下移，双手后垂。",
            "attack_text": "它朝着你猛冲而来！",
            "hit_text": "它的整副骨架撞在你身上。",
            "miss_text": "它擦着你冲了过去，骨节在地上拖拽出声。好险！",
            "extra_damage": 6,
            },
        },
        "talk_label": "bones_talk",
    },
}

init python:
    def roll_damage(damage, crit=False):
        count, sides, bonus = damage
        total = bonus
        if crit:
            count*=2
        i = 0
        while i < count:
            total+= renpy.random.randint(1, sides)
            i+=1
        return total

    def enemy_stage():
        stages = ENEMIES[enemy_id]["stages"]
        for floor, name in stages:
            if enemy_hp >= floor:
                return name

# 用法：call battle("tainted_bones")
# 参数：eid 敌人 id；enemy_first 敌人先手（你这回合来不及应对）；
#       free_round 你先完整动一回合，它这回合不行动；start_hp 起始生命，不填就是表里的值
# 返回：_return = "win" / "lose" / "pacified"。所有结局都经过 battle_end（收回激励之语给的临时灵感）。
# 登场的文字写在场景里, 这里不写（每个敌人、每种开局都不一样）。
label battle(eid, enemy_first=False, free_round=False, start_hp=None):
    $ enemy_id = eid
    $ enemy_hp = ENEMIES[eid]["hp"] if start_hp is None else start_hp
    $ ap_carry = 0
    $ enemy_disadv = False
    $ enemy_block_down = 0
    $ enemy_stunned = False
    $ enemy_hesitant = False
    $ enemy_skip = free_round
    $ enemy_mocked = False
    $ battle_temp_insp = 0
    $ talk_used = set()
    if enemy_first:
        # 敌人先动：没有行动点, 所以这一下来不及应对
        $ ap = 0
        $ enemy_intent = renpy.random.choice(list(ENEMIES[enemy_id]["intents"].keys()))
        $ intent_text = ENEMIES[enemy_id]["intents"][enemy_intent]["text"]
        "[intent_text]"
        jump battle_enemy_phase

label battle_round:
    nvl clear

    $ ap = min(2 + ap_carry, 3)
    $ ap_carry = 0
    if enemy_block_down > 0:
        $ enemy_block_down -= 1

    "本回合你所拥有的行动点：[ap]"
    $ enemy_intent = renpy.random.choice(list(ENEMIES[enemy_id]["intents"].keys()))
    $ intent_text = ENEMIES[enemy_id]["intents"][enemy_intent]["text"]
    if enemy_stunned:
        $ intent_text = "它还没从刚才那一撞里稳住身形。"
    "[intent_text]"
    $ tag_attack = check_tag("athletics", ENEMIES[enemy_id]["ac"], sight=True)

label battle_menu:
    menu (keep_page=True):
        "攻击 [tag_attack]" if ap >= 1:
            $ ap -= 1
            call battle_attack

        "强力攻击 [tag_attack]" if ap >= 2:
            $ ap -= 2
            call battle_attack(strong=True)

        "防御" if ap >= 1:
            $ ap -= 1
                
            $ enemy_disadv = True
            "你压低重心，举盾盯住它的动作。"

        "等待":
            # 这回合没用上应对, 下回合多 1 点；battle_react 用掉应对时会清零
            $ ap_carry = 1
            "你站定身体，等待时机。"

        "说话" if ap >= 1:
            call battle_talk
            # 话题可以直接结束冲突, 比如念出祷文
            if _return == "pacified":
                $ battle_result = "pacified"
                jump battle_end
            # 恶言相向可能直接把它打倒, 交给敌人回合开头判定胜利
            if enemy_hp <= 0:
                jump battle_enemy_phase
            if ap >= 1:
                jump battle_menu

        "查看敌人":
            nvl clear
            $ enemy_name = ENEMIES[enemy_id]["name"]
            "[enemy_name]"
            if enemy_block_down == 0:
                "它的手臂抬在身前，普通攻击很可能被挡开。"
            else:
                "它的手臂还垂着，防备露出了空隙。"
            "[intent_text]"
            jump battle_menu

        "逃跑！":
            "该使用必胜法了，伊斯平！"
            $ battle_result = "flee"
            jump battle_end



# 敌人回合：先手时从这里开始
label battle_enemy_phase:
    if enemy_hp <= 0:
        "它被击倒了，邪恶的气息逐渐消散。"
        $ battle_result = "win"
        jump battle_end
    if enemy_stunned:
        $ enemy_stunned = False
        "它撞空后还没稳住身形，这回合没有动作。"
        jump battle_round
    if enemy_skip:
        $ enemy_skip = False
        "它还没站稳，这回合还不能行动。"
        "抓住机会，伊斯平。"
        jump battle_round
    if enemy_hesitant:
        $ enemy_hesitant = False
        "它迟疑着，这回合并没有出手。"
        jump battle_round

    # 敌人回合：目前只会打击。敌人掷骰不走 do_check, 那是玩家的检定流程
    $ enemy_roll = renpy.random.randint(1, 20)
    # 劣势：掷两次取小, 只影响这一次攻击
    if enemy_disadv:
        $ enemy_roll = min(enemy_roll, renpy.random.randint(1, 20))
        $ enemy_disadv = False
    # 恶言相向：下一次攻击 -1d4
    if enemy_mocked:
        $ enemy_roll -= renpy.random.randint(1, 4)
        $ enemy_mocked = False
    $ enemy_roll += ENEMIES[enemy_id]["attack"]

    $ intent = ENEMIES[enemy_id]["intents"][enemy_intent]
    $ attack_text = intent["attack_text"]
    $ hit_text = intent["hit_text"]
    $ miss_text = intent["miss_text"]

    if enemy_roll >= PLAYER_AC:
        "[attack_text]"
        $ enemy_damage = roll_damage(ENEMIES[enemy_id]["damage"])
        $ extra_damage = ENEMIES[enemy_id]["intents"][enemy_intent]["extra_damage"]
        if extra_damage > 0:
            $ enemy_damage += renpy.random.randint(1, extra_damage)
        if ap >= 1:
            call battle_react(enemy_damage)
            $ enemy_damage = _return

        if enemy_damage > 0:
            $ hp -= enemy_damage
            "[hit_text]"
            "你受伤了。"
            "当心，伊斯平！"
            if hp <= 0:
                "你眼前一黑，倒了下去。"
                $ battle_result = "lose"
                jump battle_end
    else:
        "[miss_text]"

    jump battle_round

# 战斗结束：激励之语给的灵感只在这场战斗里有效, 没用掉的收回
label battle_end:
    if battle_temp_insp > 0:
        $ inspiration = max(inspiration - battle_temp_insp, 0)
        $ battle_temp_insp = 0
    return battle_result

label battle_attack(strong = False):
    call do_check("athletics", ENEMIES[enemy_id]["ac"], partial=False, sight=True)
    $ check = _return
    if check["result"] == "success":
        $ damage = roll_damage(PLAYER_DAMAGE, crit=check["natural"] == 20)
        if not strong and enemy_block_down == 0:
            $ damage //= 2
            $ enemy_block_down = 2
            "它抬起手臂，挡下了大半力道。"
        $ old_stage = enemy_stage()
        $ enemy_hp -= damage
        $ new_stage = enemy_stage()
        if new_stage != old_stage and enemy_hp > 0:
            "它现在看起来：[new_stage]"
    return

label battle_react(damage):
    $ react_dc = 10 + ENEMIES[enemy_id]["attack"]

    menu (keep_page=True):
        "伊斯平，你将如何应对？"

        "格挡":
            $ ap-=1
            $ ap_carry = 0
            call do_check("athletics", react_dc, can_reroll=False, partial=False, sight=True)
            $ check = _return
            if check["result"] == "success":
                $ damage //= 2
                "你举起盾牌挡住了部分冲击力。你受到的伤害减半了！"

        "闪避":
            $ ap-=1
            $ ap_carry = 0
            call do_check("acrobatics", react_dc, can_reroll=False, partial=False, sight=True)
            $ check = _return
            if check["result"] == "success":
                $ damage = 0
                if enemy_intent == "charge":
                    $ enemy_stunned = True
                "好闪！"   
                "你闪过了攻击，没有受到任何伤害！"     

        "不应对":
            pass

    return damage

# 说话：花 1 点行动点, 不结束回合。可以交谈（敌人的话题）或者唱歌语；“算了”退回行动点
label battle_talk:
    $ ap -= 1
    menu (keep_page=True):
        "说点什么，还是来一段？"

        "交谈":
            call expression ENEMIES[enemy_id]["talk_label"]
            # 不写 _return 的话, 这里的 return 会把话题的结果清成 None
            return _return

        "歌语":
            call battle_song
            return _return

        "算了":
            $ ap += 1
            return None

# 歌语。
# 恶言相向：敌人做一次 d20 豁免, 难度 12（具体用哪项属性以后再定）；没过就受 1d4 伤害, 下一次攻击 -1d4。
# 激励之语：灵感 +1, 只在这场战斗里有效, 战斗结束时没用掉的收回（battle_end）。
label battle_song:
    menu (keep_page=True):
        "来一段？"

        "恶言相向":
            "你扯着嗓子唱了一段难听得要死的小调。"
            "人神共愤！"
            $ enemy_save = renpy.random.randint(1, 20)
            if enemy_save >= 12:
                "它对你的歌声毫无反应。"
            else:
                $ old_stage = enemy_stage()
                $ enemy_hp -= renpy.random.randint(1, 4)
                $ enemy_mocked = True
                "它的骨架一阵发颤，动作也乱了几分。"
                $ new_stage = enemy_stage()
                if new_stage != old_stage and enemy_hp > 0:
                    "它现在看起来：[new_stage]"

        "激励之语":
            $ inspiration += 1
            $ battle_temp_insp += 1
            "你给自己哼了两句打气的调子，脑子一下清醒了不少。"

        # 不唱了：退回“说话”花掉的行动点
        "算了":
            $ ap += 1

    return None

label bones_talk:
    menu (keep_page=True):
        "注意你的言辞，伊斯平。"

        "闲聊":
            "喂喂喂，听得见吗？"
            "你tm是某个法师的奇怪造物？"
            "它空洞的眼眶没有任何反应。"

        "尝试从笔记中找找有什么好说的":
            "你灵光一现，感觉笔记本中或许有点有用的。"
            call screen belongings(pick=True, tab="notes")
            $ picked = _return

            # 合上笔记什么也没说, 退回行动点
            if picked is None:
                "其实根本没有灵光罢，伊斯平。"
                $ ap += 1
            elif picked == "prayer_first" or picked == "prayer_lightbearer":

                nvl clear
                "你翻到抄下的那段文字，一字一句地念了出来。"
                "[PRAYER_1]"
                "你用极快的语速说完了这一切，真恨自己没有第二张嘴！"
                # 规格：知道祷文和这里的来历, 才能让它跪回原地
                if has_clue("pilgrim_shrine"):

                    "它停住了，全身骨架微微颤抖。它慢慢跪回原处，黑色的雾气从骨缝里散去。"
                    "呼，好险好险。"
                    return "pacified"

                "它的骨手微微颤抖，又重新抬了起来。"
            elif picked == "pilgrim_shrine":
                "这里过去有很多人来过，对罢。"
                "他们应该做了很多事情，石头都磨平了！"
                # 每场只生效一次, 不然每回合花 1 点就能让它一直不出手
                if "shrine" in talk_used:
                    "它这次没有对你的话语作出任何反应。"
                else:
                    $ talk_used.add("shrine")
                    $ enemy_hesitant = True
                    "它的动作慢了下来。"
            else:

                "你随意念叨了几句笔记上的内容。它没有任何反应。"
                "伊斯平，你真的以为随便乱选就有用？"

        # 不说了：退回“说话”花掉的行动点
        "算了":
            $ ap += 1

    return