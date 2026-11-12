# 隐藏侧道：洞穴通道左边石壁后的窄道, 通往侧殿。设计见 Claude Docs 的“坍塌通道与隐藏侧道草稿”。
# 地图节点：cave_side，入口 label：side_enter。在通道推开石板后才出现在地图上（path.rpy）。
# 通向：洞穴通道、侧殿（sidehall.rpy）。
# 从通道推开石板或者“走进左边的侧道”时直接走到侧殿（side_up）；只有点地图停在这里时才看到下面的菜单。

label side_enter:
    menu:
        "窄道里只容得下一个人。"

        "往上走，去侧殿":
            jump side_up

        "往下走，回到洞穴通道":
            $ enter_location("cave_path")
            jump path_enter

label side_up:
    if "sidehall.seen" not in visited:
        "窄道绕了几个弯，你感觉脚下渐渐有了台阶。而台阶的尽头是一扇半掩的木门。"
    $ enter_location("cave_sidehall")
    jump sidehall_enter
