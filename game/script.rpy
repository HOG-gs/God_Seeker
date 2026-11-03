# 游戏入口：只负责跳到第一个场景, 剧情都写在 story/ 下。

define narrator = nvl_narrator
define menu = nvl_menu

label start:
    # 顶部状态栏一直挂着；左栏地图等开场独白读完再淡入（见 cave_intro）
    show screen status_bar
    with dissolve
    jump cave_intro
