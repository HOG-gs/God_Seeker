# 游戏入口：只负责跳到第一个场景, 剧情都写在 story/ 下。

define narrator = nvl_narrator
# 菜单照常用 NVL 显示, 外面包了一层：菜单出现时地图才能点（见 screens/map.rpy）
define menu = map_menu

label start:
    # 顶部状态栏一直挂着；左栏地图等开场独白读完再淡入（见 mouth_intro）
    show screen status_bar
    with dissolve
    jump mouth_intro
