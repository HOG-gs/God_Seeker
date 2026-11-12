# 短休（比喻, 不是 D&D 规则）：只做恢复。代价和文字由场景自己写。
# 用法：call short_rest(fed=True)
# 效果：灵感回满, 火把重新点燃。
#       fed=True（吃了干粮）才有：伤势恢复一级, 力竭去掉一级, 环位恢复一个（学会过神术才有）。
#       干粮由场景自己扣（lose_item）, 这里只管恢复。
# 读写：hp、inspiration、torch_lit、exhaustion、spell_slots
# 用休息推进故事是长期规划, 现在不做。

init python:
    # 恢复一级：回到上一档的上限。例如重伤回到受伤的上限。以后的绷带也可以用它
    def recover_injury():
        level = injury_level(hp, HP_MAX)
        if level <= 1:
            store.hp = HP_MAX
        elif level == 2:
            store.hp = HP_MAX * 2 // 3
        else:
            store.hp = HP_MAX // 3

label short_rest(fed=False):
    $ play_sfx("rest_fire.mp3")
    $ inspiration = INSPIRATION_MAX
    $ torch_lit = True
    if fed:
        $ recover_injury()
        $ exhaustion = max(exhaustion - 1, 0)
        if known_spells:
            $ spell_slots = min(spell_slots + 1, SPELL_SLOTS_MAX)
    return
