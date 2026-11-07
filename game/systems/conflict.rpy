# 冲突框架：规则见 docs/team/冲突框架 M2 草稿.md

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

label battle(eid):
    $ enemy_id = eid
    $ enemy_hp = ENEMIES[eid]["hp"]
    $ ap_carry = 0
    $ enemy_disadv = False
    $ enemy_block_down = 0
    "黑色的诡谲雾气包裹了枯骨，它站起。。"

label battle_round:
    nvl clear

    $ ap = min(2 + ap_carry, 3)
    $ ap_carry = 0
    if enemy_block_down > 0:
        $ enemy_block_down -= 1

    $ stage_name = enemy_stage()
    "残骨现在：[stage_name]"
    "行动点：[ap]"
    $ tag_attack = check_tag("athletics", ENEMIES[enemy_id]["ac"])

    menu:
        "攻击 [tag_attack]":
            $ ap -= 1
            call battle_attack

        "强力攻击 [tag_attack]":
            $ ap -= 2
            call battle_attack(strong=True)

        "防御":
            $ ap -= 1
            # 待润色：防御的两种描写, 占位草案
            menu:
                "稳住架势":
                    $ enemy_disadv = True
                    "你压低重心, 举盾盯住它的动作。"

                "保留体力":
                    # 剩下的 1 点带到下回合, 这回合就不能再用了
                    $ ap -= 1
                    $ ap_carry = 1
                    "你退开半步, 调整呼吸, 把力气留给下一回合。"

        "等待":
            # 待润色：等待的描写, 占位草案
            "你握紧盾牌, 等它先动。"

    if enemy_hp <= 0:
        "它被击倒了，邪恶的气息逐渐消散"
        return "win"

    # 敌人回合：目前只会打击。敌人掷骰不走 do_check, 那是玩家的检定流程
    $ enemy_roll = renpy.random.randint(1, 20)
    # 劣势：掷两次取小, 只影响这一次攻击
    if enemy_disadv:
        $ enemy_roll = min(enemy_roll, renpy.random.randint(1, 20))
        $ enemy_disadv = False
    $ enemy_roll += ENEMIES[enemy_id]["attack"]
    if enemy_roll >= PLAYER_AC:
        $ hp -= roll_damage(ENEMIES[enemy_id]["damage"])
        "骨手重重砸在你身上。"  
        if hp <= 0:
            "你眼前一黑，倒了下去。"  
            return "lose"
    else:
        "骨手擦着你的肩膀挥了过去。"  

    jump battle_round

label battle_attack(strong = False):
    call do_check("athletics", ENEMIES[enemy_id]["ac"], partial=False)
    $ check = _return
    if check["result"] == "success":
        $ damage = roll_damage(PLAYER_DAMAGE, crit=check["natural"] == 20)
        if not strong and enemy_block_down == 0:
            $ damage //= 2
            $ enemy_block_down = 2
            "它抬起手臂，挡下了大半力道。"
        $ enemy_hp -= damage
    return

