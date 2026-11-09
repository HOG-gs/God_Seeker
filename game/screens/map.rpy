# 此处画地区地图

# 地图节点表：id -> 名字、在左栏里的坐标、点击后跳到的 label、相邻的节点。坐标见规格“山洞神殿的空间布局”。
# 节点出不出现由 revealed 集合控制（state.rpy）；只能前往和当前节点相邻的节点。
# links 两边都要写：A 连 B, B 也要连 A。
define MAP_NODES = {
    "cave_mouth": {"name": "洞穴口",   "pos": (480, 900), "label": "mouth_menu", "links": ["cave_path", "cave_top"]},
    "cave_top":   {"name": "洞顶",     "pos": (220, 820), "label": "top_enter", "links": ["cave_mouth"]},
    "cave_path":  {"name": "洞穴通道", "pos": (480, 720), "label": "path_enter", "links": ["cave_mouth"]},
}

# 菜单包装：右栏有菜单在等玩家选的时候, map_open 为 True, 地图节点才能点。
# 所有 menu: 语句最后都会调到这里（script.rpy 里 define menu = map_menu）, 所以不用在每个菜单前手动开关。
# 读旁白、看检定结果时没有菜单, 地图自然锁着。
init -1 python:
    def map_menu(items):
        args, kwargs = renpy.get_menu_args()
        keep_page = kwargs.pop("keep_page", False)
        store.map_open = True
        try:
            rv = nvl_menu(items)
        finally:
            # 玩家选了选项, 或者点了地图节点跳走, 都会走到这里把开关关掉
            store.map_open = False

        # 走到这里说明玩家正常选了选项（点地图节点会直接跳走, 到不了这里）
        # 把选中的选项写进历史。说明文字那一项的 action 是 None, 要跳过
        for label, action in items:
            if action is not None and action.value == rv:
                # 历史界面不替换 [变量], 所以写入前先换好
                narrator.add_history("nvl", None, "◆ " + renpy.substitute(label))
                break

        if keep_page != True:
            nvl_clear()

        return rv

# 左栏：现在是占位, 以后在这里画地区地图
screen left_panel(choosing=False):
    frame:
        padding (0,0)
        xpos 0
        xsize 960
        yfill True
        background Solid("#121216")
        text "（地图占位）" size 24:
            xalign 0.5 
            ypos 36
        
        # 遍历节点表, 只画已经出现的节点
        for nid, node in MAP_NODES.items():
            if nid in revealed:
                textbutton node["name"]:
                    pos node["pos"]
                    anchor (0.5, 0.5)
                    action If(choosing, Return(nid), [Function(nvl_clear), Function(enter_location, nid), Jump(node["label"])])
                    sensitive choosing or (map_open and renpy.call_stack_depth() == 0 and nid in MAP_NODES[current_node]["links"])
                    # 当前所在的地点一直高亮
                    selected current_node == nid
                    text_style "map_node_text"


# 地图节点的文字颜色：
#   当前所在的地点（selected）一直是淡金, 不管能不能点；
#   能去的地点是米白, 鼠标移上去变亮金；不能点又不是当前地点的压暗。
style map_node_text is button_text:
    idle_color "#d8cfc0"
    hover_color "#ffd76a"
    insensitive_color "#4a4a52"
    selected_idle_color "#e8c170"
    selected_hover_color "#ffd76a"
    selected_insensitive_color "#e8c170"
