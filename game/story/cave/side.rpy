# 隐藏侧道：洞穴通道左边石壁后的窄道, 通往侧殿。设计见 Claude Docs 的“坍塌通道与隐藏侧道草稿”。
# 地图节点：cave_side，入口 label：side_enter。在通道推开石板后才出现在地图上（path.rpy）。
# 通向：洞穴通道；以后通往侧殿（还没做, 现在显示“未完待续”后回到通道）。

label side_enter:
    # 待设计：侧殿
    "（未完待续：侧殿。）"
    $ enter_location("cave_path")
    jump path_enter
