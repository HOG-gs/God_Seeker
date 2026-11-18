# 此处画地区地图

# 地图节点表：id -> 名字、在左栏里的坐标、点击后跳到的 label、相邻的节点。坐标见规格“山洞神殿的空间布局”。
# 节点出不出现由 revealed 集合控制（state.rpy）；只能前往和当前节点相邻的节点（有的连线要满足条件, 见 MAP_LINK_FLAGS）。
# links 两边都要写：A 连 B, B 也要连 A。
# label 是走进来时的入口；hub 是人已经在这里、只想回到菜单时跳的地方（比如点完火把）。
define MAP_NODES = {
    "cave_mouth": {"name": "洞穴口",   "pos": (480, 900), "label": "mouth_menu", "hub": "mouth_menu", "links": ["cave_path", "cave_top"]},
    "cave_top":   {"name": "洞顶",     "pos": (220, 820), "label": "top_enter", "hub": "top_menu", "links": ["cave_mouth"]},
    "cave_path":  {"name": "洞穴通道", "pos": (480, 720), "label": "path_enter", "hub": "path_enter", "links": ["cave_mouth", "cave_hall", "cave_side"]},
    "cave_hall":  {"name": "外厅",     "pos": (480, 540), "label": "hall_enter", "hub": "hall_menu", "links": ["cave_path", "cave_seal", "cave_collapse"]},
    "cave_seal":  {"name": "封印门",   "pos": (480, 380), "label": "seal_enter", "hub": "seal_menu", "links": ["cave_hall", "cave_tomb"]},
    "cave_collapse": {"name": "坍塌通道", "pos": (740, 540), "label": "collapse_enter", "hub": "collapse_menu", "links": ["cave_hall"]},
    "cave_side":  {"name": "隐藏侧道", "pos": (220, 540), "label": "side_enter", "hub": "side_enter", "links": ["cave_path", "cave_sidehall"]},
    "cave_sidehall": {"name": "侧殿", "pos": (260, 240), "label": "sidehall_enter", "hub": "sidehall_menu", "links": ["cave_side", "cave_tomb"]},
    "cave_tomb":  {"name": "墓室",     "pos": (480, 240), "label": "tomb_enter", "hub": "tomb_menu", "links": ["cave_sidehall", "cave_seal", "cave_inner"]},
    "cave_inner": {"name": "内厅",     "pos": (480, 110), "label": "inner_enter", "hub": "inner_enter", "links": ["cave_tomb"]},
    # 第一章渔村（story/village/）。坐标是占位；喝酒的地方要等贝克林拉你去才出现
    "village_home":  {"name": "伊斯平的家", "pos": (240, 700), "label": "home_enter", "hub": "home_menu", "links": ["village_fire"]},
    "village_fire":  {"name": "篝火",       "pos": (480, 480), "label": "fire_enter", "hub": "fire_menu", "links": ["village_home", "village_drink"]},
    "village_drink": {"name": "码头尽头的旧船", "pos": (760, 820), "label": "drink_enter", "hub": "drink_enter", "links": ["village_fire"]},
}

# 要满足条件才走得通的连线：两个节点（顺序不限） -> visited 里的标记。没列出的连线一直通。
# 封印门没开时, 墓室和封印门在地图上都出现了也不能直接穿过去。
define MAP_LINK_FLAGS = {
    frozenset(["cave_seal", "cave_tomb"]): "seal.opened",
    frozenset(["cave_tomb", "cave_inner"]): "tomb.door.opened",
}

init python:
    def link_open(a, b):
        if a is None or b not in MAP_NODES[a]["links"]:
            return False
        flag = MAP_LINK_FLAGS.get(frozenset([a, b]))
        return flag is None or flag in visited

# 菜单包装：右栏有菜单在等玩家选的时候, map_open 为 True, 地图节点才能点。
# 所有 menu: 语句最后都会调到这里（script.rpy 里 define menu = map_menu）, 所以不用在每个菜单前手动开关。
# 读旁白、看检定结果时没有菜单, 地图自然锁着。
init -1 python:
    # 当前这个 menu 有没有写说明文字（菜单里第一行那种不带冒号的字）
    def menu_has_caption():
        node = renpy.game.script.lookup(renpy.game.context().current)
        if not isinstance(node, renpy.ast.Menu):
            return False
        for label, condition, block in node.items:
            if block is None and label:
                return True
        return False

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
        elif menu_has_caption() and store.nvl_list:
            # 不翻页的菜单（战斗里那种）：说明文字在 Ren'Py 里是菜单前的一句旁白,
            # 选完会一直留在这一页上, 一层层子菜单叠下去会把选项挤到底下。
            # 所以选完把它从这一页撤掉；历史里还在。
            store.nvl_list.pop()

        return rv

# 左栏：现在是占位, 以后在这里画地区地图
# choosing=True：等玩家点一个节点, 点了就返回节点 id（call screen left_panel(choosing=True)）。
# target：只让这一个节点能点（剧情里“该去哪了”的时候, 见 move_to）。以后有了正式地图, 这个节点要闪亮、动起来
screen left_panel(choosing=False, target=None):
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
                    sensitive (choosing and (target is None or nid == target)) or (map_open and not map_locked and renpy.call_stack_depth() == 0 and link_open(current_node, nid))
                    # 当前所在的地点一直高亮
                    selected current_node == nid
                    text_style "map_node_text"

        # 黑暗时整张地图压暗。Solid 不接收点击, 节点照样能点。放在最后才能盖住节点
        if not torch_lit:
            add Solid("#00000090")

        # 光亮按钮：开场火把亮起时才出现（mouth_intro）。放在压暗层后面, 黑暗时才看得清。图标是占位
        # 亮着点一下灭火把；黑着点一下花 1 份木材点火把。和地图节点一样, 只在菜单等选择时能点
        if light_shown:
            if torch_lit:
                textbutton "{image=gui/icons/torch_lit.png}光亮":
                    xpos 40
                    ypos 24
                    text_color "#e8c170"
                    text_hover_color "#ffd76a"
                    action Jump("put_out_torch")
                    sensitive map_open and not map_locked and renpy.call_stack_depth() == 0
            else:
                textbutton "{image=gui/icons/torch_out.png}黑暗":
                    xpos 40
                    ypos 24
                    text_color "#8a7a7a"
                    text_hover_color "#ffd76a"
                    action If(has_item("wood"), Jump("light_torch"), Notify("没有木材了"))
                    sensitive map_open and not map_locked and renpy.call_stack_depth() == 0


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

# 剧情里要玩家自己点地图走过去：先让目标节点出现, 提示一行, 等玩家点它（只有它能点）, 再进那个地点。
# 用法：call move_to("village_fire")。走过去以后回到调用的地方, 接着往下演（不跳到节点的 label）。
# 地图锁着（map_locked）也能用：choosing 时不看锁
label move_to(nid):
    $ revealed.add(nid)
    $ move_name = MAP_NODES[nid]["name"]
    "{size=-6}{color=#9a8f7e}（点击左侧地图上的「[move_name]」）{/color}{/size}{nw}"
    call screen left_panel(choosing=True, target=nid)
    show screen left_panel
    $ enter_location(nid)
    nvl clear
    return
