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

# 第一次身处黑暗时的说明, 只弹一次（作者 2026-11-24：放在荆棘堡地窖；没去地窖的, 山洞里火把第一次灭掉时弹）。【待润色】
label hint_dark:
    if "hint.dark" not in visited:
        $ visited.add("hint.dark")
        # [改稿前] "{size=-6}{color=#9a8f7e}（黑暗里看不清东西：要用眼睛的检定会更难。有些东西可以伸手摸一摸。有光就好了。）{/color}{/size}"
        # 2026-12-06：左上角有了火把按钮, 说一声怎么点。【待润色】
        "{size=-6}{color=#9a8f7e}（黑暗里看不清东西：要用眼睛的检定会更难。有些东西可以伸手摸一摸。有光就好了：点左上角的「黑暗」，用一份木柴点起火把。）{/color}{/size}"
    return

# 用 1 份木材（没有就用 1 份陈年灯油）重新点燃火把, 然后回到当前地点。开场第一次是自动点的, 不花木材（mouth_intro）。
# 用法：点左栏的“黑暗”按钮（left_panel）, 用 Jump 进来, 和地图节点一样只在菜单等选择时能点。
# 回到地点才能重新算选项上的预感, 所以不留在子菜单里。
# 读写：torch_lit、inventory
label light_torch:
    nvl clear
    $ torch_lit = True
    # 先用木材；没有木材才用陈年灯油（能用几次, 作者 2026-11-24）。灯油那句【待润色】
    if has_item("wood"):
        $ lose_item("wood")
        "你把木柴削了削，重新缠好，火苗慢慢爬了起来。"
    else:
        $ lose_item("lamp_oil")
        "你往火把头上淋了点灯油。火石一擦，呼地就着了，熏得你直咳嗽。"
    # 那个声音还没出现过（渔村, 2026-12-06）：不说“驾驭光明罢”。【待润色】
    if current_node and current_node.startswith("village_"):
        "火光照亮了四周。"
    else:
        "驾驭光明罢，伊斯平。"
        "你拉开了与黑暗的距离。"
    # torch_return：不在地点主菜单里点的（荆棘堡地窖）, 回到那里
    jump expression (torch_return or MAP_NODES[current_node]["hub"])

# 自己灭火把, 然后回到当前地点。再点要花 1 份木材。
# 用法：点左栏的“光亮”按钮（left_panel）。
# 读写：torch_lit
label put_out_torch:
    nvl clear
    $ torch_lit = False
    "你把火把往石头上一摁，四周一下子黑了。"
    if not (current_node and current_node.startswith("village_")):
        "伊斯平，你最好有什么好理由。"
    jump expression (torch_return or MAP_NODES[current_node]["hub"])