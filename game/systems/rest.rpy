# 短休（比喻, 不是 D&D 规则）：只做恢复。代价和文字由场景自己写。
# 用法：call short_rest
# 效果：伤势恢复一级, 灵感回满, 火把重新点燃, 力竭去掉一级
# 读写：hp、inspiration、torch_lit、exhaustion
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

label short_rest:
    $ recover_injury()
    $ exhaustion = max(exhaustion - 1, 0)
    $ inspiration = INSPIRATION_MAX
    $ torch_lit = True
    return
