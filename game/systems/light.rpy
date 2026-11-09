# 光亮系统：火把亮着是“光亮”, 熄了是“黑暗”。状态存在 torch_lit（state.rpy）。
# 黑暗时：需要用眼睛的检定全部劣势, 左栏地图变暗。左栏左上角的按钮显示光亮或黑暗（left_panel）。
# 规则见 docs/spec/02-systems.md 第 11 节。

# 默认算“用眼睛”的技能。其他技能某一次要看东西时, 给 do_check 和 check_tag 传 sight=True；
# 这几个技能某一次不用看时, 传 sight=False。
define SIGHT_SKILLS = {"perception", "investigation", "survival"}

init python:

    def dark_penalty(skill, sight=None):
        if torch_lit:
            return False
        if sight is None:
            return skill in SIGHT_SKILLS
        return sight

# 用 1 份木材重新点燃火把, 然后回到当前地点。开场第一次是自动点的, 不花木材（mouth_intro）。
# 用法：点左栏的“黑暗”按钮（left_panel）, 用 Jump 进来, 和地图节点一样只在菜单等选择时能点。
# 回到地点才能重新算选项上的预感, 所以不留在子菜单里。
# 读写：torch_lit、inventory
label light_torch:
    nvl clear
    $ lose_item("wood")
    $ torch_lit = True
    "你把木柴削了削，重新缠好，火苗慢慢爬了起来。"
    "驾驭光明罢，伊斯平。"
    "你拉开了与黑暗的距离。"
    jump expression MAP_NODES[current_node]["hub"]

# 自己灭火把, 然后回到当前地点。再点要花 1 份木材。待润色
# 用法：点左栏的“光亮”按钮（left_panel）。
# 读写：torch_lit
label put_out_torch:
    nvl clear
    $ torch_lit = False
    "你把火把往石头上一摁，四周一下子黑了。"
    "伊斯平，你最好有什么好理由。"
    jump expression MAP_NODES[current_node]["hub"]