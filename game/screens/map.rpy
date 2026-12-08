# 此处画地区地图

# 地图节点表：id -> 名字、在左栏里的坐标、点击后跳到的 label、相邻的节点。坐标见规格“山洞神殿的空间布局”。
# 节点出不出现由 revealed 集合控制（state.rpy）；只能前往和当前节点相邻的节点（有的连线要满足条件, 见 MAP_LINK_FLAGS）。
# links 两边都要写：A 连 B, B 也要连 A。
# label 是走进来时的入口；hub 是人已经在这里、只想回到菜单时跳的地方（比如点完火把）。
# 山洞的坐标对着美术的斜俯视草图摆（images/maps/cave_sketch.png, 2026-11-19）, 是占位, 哪个房间是哪个地点还要作者确认。
# 换算：草图 808×512 缩放到 960 宽（×1.188）, 放在左栏 y=220 往下；左栏坐标 = (草图 x × 1.188, 220 + 草图 y × 1.188)
# area：这个地点在草图上占的一块（左上 x、y, 宽, 高）, 用“设计坐标”写：按原始草图 808 宽量的（MAP_DESIGN_W）。
#   换成更大、更清楚的图也不用改这些数字, 程序按图的实际宽度换算。走进过的地点才把这一块露出来, 进来以后也把这一块放大成“场景”
define MAP_NODES = {
    "cave_mouth": {"name": "洞穴口",   "pos": (261, 719), "label": "mouth_menu", "hub": "mouth_menu", "area": (96, 364, 210, 142), "links": ["cave_path", "cave_top"]},
    "cave_top":   {"name": "洞顶",     "pos": (262, 600), "label": "top_enter", "hub": "top_menu", "area": (160, 300, 108, 66), "links": ["cave_mouth"]},
    "cave_path":  {"name": "洞穴通道", "pos": (475, 719), "label": "path_enter", "hub": "path_enter", "area": (306, 364, 275, 91), "links": ["cave_mouth", "cave_hall", "cave_side"]},
    "cave_hall":  {"name": "外厅",     "pos": (737, 666), "label": "hall_enter", "hub": "hall_menu", "area": (555, 296, 147, 134), "links": ["cave_path", "cave_seal", "cave_collapse"]},
    "cave_seal":  {"name": "封印门",   "pos": (665, 440), "label": "seal_enter", "hub": "seal_menu", "area": (546, 156, 218, 214), "links": ["cave_hall", "cave_tomb"]},
    "cave_collapse": {"name": "坍塌通道", "pos": (849, 761), "label": "collapse_enter", "hub": "collapse_menu", "area": (626, 428, 152, 64), "links": ["cave_hall"]},
    "cave_side":  {"name": "隐藏侧道", "pos": (499, 612), "label": "side_enter", "hub": "side_enter", "area": (350, 272, 154, 148), "links": ["cave_path", "cave_sidehall"]},
    "cave_sidehall": {"name": "侧殿", "pos": (541, 541), "label": "sidehall_enter", "hub": "sidehall_menu", "area": (408, 230, 98, 74), "links": ["cave_side", "cave_tomb"]},
    "cave_tomb":  {"name": "墓室",     "pos": (523, 446), "label": "tomb_enter", "hub": "tomb_menu", "area": (345, 106, 201, 124), "links": ["cave_sidehall", "cave_seal", "cave_inner"]},
    "cave_inner": {"name": "内厅",     "pos": (202, 351), "label": "inner_enter", "hub": "inner_enter", "area": (4, 14, 341, 212), "links": ["cave_tomb"]},
    # 第一章渔村（story/village/）。坐标是占位；喝酒的地方要等贝克林拉你去才出现
    # 下午的地点（afternoon.rpy）。2026-12-02 起不再两两相连, 照示意图只连相邻的（原来：下午能去的地方两两相连）
    # [改稿前] "village_home":  {"name": "伊斯平的家", "pos": (240, 700), "label": "home_enter", "hub": "home_menu", "links": ["village_fire", "village_gate"]},
    "village_home":  {"name": "伊斯平的家", "pos": (782, 798), "label": "home_enter", "hub": "home_menu", "links": ["village_lane", "village_gate"]},
    # [改稿前] "village_fire":  {"name": "广场",       "pos": (480, 520), "label": "fire_enter", "hub": "fire_menu", "links": ["village_home"]},
    "village_fire":  {"name": "广场",       "pos": (410, 600), "label": "fire_enter", "hub": "fire_menu", "links": ["village_lane", "village_dock", "village_slope", "village_hagen", "village_tree", "village_militia"]},
    # 码头尽头的旧船（原来的夜聊地点）2026-11-24 去掉：夜聊挪到荆棘堡塔顶（作者）
    # "village_drink": {"name": "码头尽头的旧船", "pos": (740, 900), "label": "drink_enter", "hub": "drink_enter", "links": ["village_fire"]},
    # [改稿前] "village_militia": {"name": "民兵空地", "pos": (420, 340), "label": "militia_enter", "hub": "militia_menu", "links": []},
    "village_militia": {"name": "民兵空地", "pos": (455, 795), "label": "militia_enter", "hub": "militia_menu", "links": ["village_fire", "village_lane"]},
    # [改稿前] "village_hagen":   {"name": "哈根的屋子", "pos": (720, 380), "label": "hagen_enter", "hub": "hagen_enter", "links": []},
    "village_hagen":   {"name": "哈根的屋子", "pos": (282, 697), "label": "hagen_enter", "hub": "hagen_enter", "links": ["village_fire", "village_tree"]},
    # [改稿前] "village_tree":    {"name": "大树下",   "pos": (180, 330), "label": "tree_enter", "hub": "tree_menu", "links": []},
    "village_tree":    {"name": "大树下",   "pos": (110, 720), "label": "tree_enter", "hub": "tree_menu", "links": ["village_fire", "village_hagen", "village_gate"]},
    # [改稿前] "village_netyard": {"name": "晒网场",   "pos": (520, 720), "label": "netyard_enter", "hub": "netyard_menu", "links": []},
    "village_netyard": {"name": "晒网场",   "pos": (342, 375), "label": "netyard_enter", "hub": "netyard_menu", "links": ["village_dock", "village_cliff"]},
    # [改稿前] "village_dock":    {"name": "码头",     "pos": (760, 760), "label": "dock_enter", "hub": "dock_menu", "links": []},
    "village_dock":    {"name": "码头",     "pos": (537, 462), "label": "dock_enter", "hub": "dock_menu", "links": ["village_shore", "village_fishing", "village_netyard", "village_fire"]},
    # 码头和钓鱼处分开（作者 2026-11-23）：码头是船、水手、孩子们；钓鱼处是钓鱼大赛、渔夫们, 再往外是礁石
    # 地点名写在圆点右边 22 像素起, 一个字 24 像素宽：x + 22 + 字数×24 不能超过左栏 960, 不然被右栏盖住
    # 钓鱼处一开始不画, 到过码头才画出来（afternoon.rpy 的 dock_enter）
    # [改稿前] "village_fishing": {"name": "码头钓鱼处", "pos": (800, 630), "label": "fishing_enter", "hub": "fishing_menu", "links": []},
    "village_fishing": {"name": "码头钓鱼处", "pos": (620, 412), "label": "fishing_enter", "hub": "fishing_menu", "links": ["village_dock"]},
    # 荆棘堡：村外海崖上的旧堡（作者 2026-11-24：下午就开, 伊斯平和贝克林小时候常来；晚上和贝克林的夜聊也在这里, 爬上塔顶看着星星聊, 2026-11-24 作者定）。
    # 晚上是 festival.rpy 用 move_to 走过来、接 night.rpy 的 drink_enter, 不经过 keep_enter。坐标占位
    # [改稿前] "village_keep":    {"name": "荆棘堡",   "pos": (620, 220), "label": "keep_enter", "hub": "keep_menu", "links": []},
    "village_keep":    {"name": "荆棘堡",   "pos": (102, 213), "label": "keep_enter", "hub": "keep_menu", "links": ["village_cliff"]},
    # 婆婆的草药小屋：林子边上（作者 2026-11-25；story/village/herb.rpy）。坐标占位
    # [改稿前] "village_herb":    {"name": "草药小屋", "pos": (200, 520), "label": "herb_enter", "hub": "herb_hub", "links": []},
    "village_herb":    {"name": "草药小屋", "pos": (88, 405), "label": "herb_enter", "hub": "herb_hub", "links": ["village_slope"]},
    # 第二天早上出发时才出现, 通往⑤丛林
    # 第一章⑤丛林：一条路走下去（作者已定顺序）。pos 是占位, 等丛林地图；label 都由 move_to 走到, 自己点不进来（map_locked）
    "jungle_edge":   {"name": "林子口",       "pos": (480, 960), "label": "jungle_edge",   "hub": "jungle_edge",   "links": ["jungle_stone"]},
    "jungle_stone":  {"name": "会唱歌的石头", "pos": (300, 780), "label": "jungle_stone",  "hub": "jungle_stone",  "links": ["jungle_stream"]},
    "jungle_stream": {"name": "溪边",         "pos": (620, 620), "label": "jungle_stream", "hub": "jungle_stream", "links": ["jungle_maze"]},
    "jungle_maze":   {"name": "林子深处",     "pos": (420, 460), "label": "jungle_maze",   "hub": "jungle_maze",   "links": ["jungle_cliff"]},
    "jungle_cliff":  {"name": "山壁",         "pos": (480, 280), "label": "jungle_cliff",  "hub": "jungle_cliff",  "links": []},
    # 渔村改成节点地图（作者 2026-12-02）：海岸线从左上斜到右下, 右上是海；荆棘堡在左上海崖, 家在右下角。
    # 地点之间加四条街（街道只有路过的描写, 没有选项；story/village/streets.rpy）。坐标按示意图草案四换算, 占位
    # 小巷到民兵空地那条是小时候偷看训练走的小路（作者）
    "village_lane":  {"name": "家门前的小巷", "pos": (665, 735), "label": "street_lane", "hub": "street_lane", "links": ["village_home", "village_shore", "village_fire", "village_militia"]},
    "village_shore": {"name": "海边石板路", "pos": (620, 615), "label": "street_shore", "hub": "street_shore", "links": ["village_lane", "village_dock"]},
    "village_slope": {"name": "上坡土路",   "pos": (245, 480), "label": "street_slope", "hub": "street_slope", "links": ["village_fire", "village_herb", "village_cliff"]},
    "village_cliff": {"name": "崖边小路",   "pos": (215, 330), "label": "street_cliff", "hub": "street_cliff", "links": ["village_slope", "village_netyard", "village_keep"]},
    # [改稿前] "village_gate":  {"name": "村口",       "pos": (480, 900), "label": "gate_enter", "hub": "gate_enter", "links": ["village_home"]},
    "village_gate":  {"name": "村口",       "pos": (110, 850), "label": "gate_enter", "hub": "gate_enter", "links": ["village_home", "village_tree"]},
}

# 第一章下午能去的地点。2026-12-02 改成节点地图：不再两两相连, 只走 links；去过的可以直接点, 顺着路自动走过去（can_travel）
# [改稿前] # 第一章下午能去的地点：两两相连（村子小, 哪儿都能直接走过去）。原来写在 links 里的（家—村口）照留
# [改稿前] define VILLAGE_DAY = ["village_home", "village_fire", "village_militia", "village_hagen", "village_tree", "village_netyard", "village_dock", "village_fishing", "village_keep", "village_herb"]
# [改稿前] init 1 python:
# [改稿前]     for _a in VILLAGE_DAY:
# [改稿前]         for _b in VILLAGE_DAY:
# [改稿前]             if _a != _b and _b not in MAP_NODES[_a]["links"]:
# [改稿前]                 MAP_NODES[_a]["links"].append(_b)
define VILLAGE_STREETS = ["village_lane", "village_shore", "village_slope", "village_cliff"]
define VILLAGE_DAY = ["village_home", "village_fire", "village_militia", "village_hagen", "village_tree", "village_netyard", "village_dock", "village_fishing", "village_keep", "village_herb"] + VILLAGE_STREETS

# 要满足条件才走得通的连线：两个节点（顺序不限） -> visited 里的标记。没列出的连线一直通。
# 封印门没开时, 墓室和封印门在地图上都出现了也不能直接穿过去。
# 走到旁边也不画出来的地点：要先走进过另一个地方（reveal_neighbors 用）
# 哈根家：没去过民兵空地、还没见过哈根, 路过广场、大树下也不画（作者 2026-12-06）。去过空地以后, 再路过相邻的地方才画
define NODE_REVEAL_NEEDS = {
    "village_hagen": "village_militia",
}

define MAP_LINK_FLAGS = {
    frozenset(["cave_seal", "cave_tomb"]): "seal.opened",
    frozenset(["cave_tomb", "cave_inner"]): "tomb.door.opened",
}

# 地图上底图的位置：缩放到左栏的宽度, 从 y=MAP_TOP 往下放
define MAP_TOP = 220
# 场景（放大的一块）在左栏里占的范围
define SCENE_BOX = (0, 90, 960, 900)

# 圆点图标：本地有借来的废都物语图标就用它（只在本地看效果, 不提交, 见 .gitignore）, 没有就用自己画的占位
init python:
    def map_icon(kind):
        if kind in ("visited", "new"):
            ruina = "images/_ruina_tmp/node_%s.png" % kind   # 从图标里只切出圆点, 背景透明
            if renpy.loadable(ruina):
                return ruina
        own = "gui/map/node_%s.png" % kind
        if renpy.loadable(own):
            return own
        # 圆点图片不进仓库：新拉下来的副本里没有, 就画一个小墨点代替, 不报错
        return Solid(PAPER_INK if kind in ("current", "hover") else PAPER_INK_DIM, xysize=(12, 12))

    # 设计坐标里的一块（area）→ 图片上的像素（给 crop 用）：按图的实际宽度换算
    def area_in_image(area, img, region):
        k = renpy.image_size(img)[0] / float(MAP_DESIGN_W[region])
        return tuple(int(v * k) for v in area)

    # 一个地点的那块图：从地图上裁下 area, 缩放到 w×h。有遮罩（MAP_MASKS 目录里同名 PNG）就按遮罩挖形状,
    # 没有就是整块矩形。遮罩和草图同比例（808×512, 白 = 这个房间, 透明 = 不是）, 可以直接在 Aseprite 里画
    def room_piece(nid, w, h, fresh=False):
        region = nid.split("_")[0]
        img = MAP_IMAGES[region]
        area = MAP_NODES[nid]["area"]
        piece = Transform(img, crop=area_in_image(area, img, region), xysize=(w, h))
        mask = MAP_MASKS + nid + ".png"
        if renpy.loadable(mask):
            piece = AlphaMask(piece, Transform(mask, crop=area_in_image(area, mask, region), xysize=(w, h)))
        # 第一次走进：墨迹晕开。要套在正片叠底里面, 模糊是先画到一张透明图上再糊, 叠底放外面才不会变黑
        if fresh:
            piece = At(piece, ink_in)
        # 正片叠底（multiply）：草图的白纸变成底下羊皮纸的颜色, 只留下铅笔线, 像直接画在羊皮纸上
        return Transform(piece, blend="multiply")

    # 设计坐标里的一块 → 左栏里的位置和大小（整张图缩放到 960 宽, 从 MAP_TOP 往下放）
    def area_to_panel(area, region):
        k = 960.0 / MAP_DESIGN_W[region]
        x, y, aw, ah = area
        return (int(x * k), int(MAP_TOP + y * k), int(aw * k), int(ah * k))

# 左栏显示什么："scene" 放大显示当前地点那一块；"map" 显示整张地图（带迷雾, 可以点地点走）
default map_view = "map"

# 各地区的底图（没有的地区显示文字占位）
define MAP_IMAGES = {
    "cave": "images/maps/cave_sketch.png",   # 原始草图放大三倍、锐化过（原图 cave_sketch_raw.png）
}
# 各地区的“设计坐标”宽度：area 和 pos 都是按这个宽度量的
define MAP_DESIGN_W = {
    "cave": 808,
}
# 房间遮罩放在这里, 文件名 = 地点 id（cave_mouth.png）。占位是 docs/tools/make_masks.py 照草图描的,
# area 就是遮罩的外接矩形（脚本会打印）。每块只含自己的房间, 没进过的房间整片黑, 看不出形状
define MAP_MASKS = "images/maps/masks/"
# 没有地图图片的地区用的底色（作者已定：程序生成。丛林深绿；渔村用羊皮纸, Claude 选的, 待作者看）
# 生成脚本：docs/tools/make_region_bg.py（丛林）、docs/tools/make_parchment.py（羊皮纸）
define MAP_REGION_BG = {
    "village": "gui/map/parchment.png",
    "jungle": "gui/map/bg_jungle.png",
}
# 地点名的颜色：羊皮纸上深墨色, 深绿底上浅色
define MAP_NAME_COLOR = {
    "village": "#3e2c1c",
    "jungle": "#d8cfc0",
}

# 热点开关（作者 2026-12-01：先关掉, 想要的是自己找的感觉）。关着时 hot() 照样记, 只是不闪；改成 True 就恢复
define HOTSPOTS_ON = False

# 要点的地点一闪一闪；平时不动
transform map_blink:
    alpha 1.0
    linear 0.6 alpha 0.35
    linear 0.6 alpha 1.0
    repeat

transform map_still:
    alpha 1.0

# 地图和场景的底：空白羊皮纸（docs/tools/make_parchment.py 生成）。没去过的地方就是纸上还没画
define MAP_PAPER = "gui/map/parchment.png"
# 羊皮纸上的文字颜色（左栏的“光亮”“场景 / 地图”）：深棕墨色, 鼠标移上去变朱红, 不能点时淡墨
define PAPER_INK = "#3e2c1c"
define PAPER_INK_HOVER = "#9a3a1a"
define PAPER_INK_DIM = "#8f8068"

# 第一次走进的房间：墨迹晕开（从模糊、透明慢慢变清楚）
transform ink_in:
    alpha 0.0 blur 14
    easein 0.9 alpha 1.0 blur 0

# 刚第一次走进的地点（enter_location 记下）, 地图上它那一块播一次 ink_in
default map_fresh = None

init python:
    # 现在在哪个地区：看当前节点的前缀（cave_ / village_）；还没进任何节点时看已经出现的节点
    def map_area():
        node = current_node or next(iter(revealed), "")
        return node.split("_")[0] if node else None

    # 这个节点现在能不能点：等玩家选地点时（choosing）看 target；平时要有菜单在等、地图没锁、和当前地点相邻
    # 2026-12-02 渔村改成节点地图：选地方（choosing）时也要走得到（can_travel）, 原来是“出现了就能点”
    def node_clickable(nid, choosing=False, target=None):
        if choosing:
            if target is not None:
                return nid == target
            # [改稿前] return target is None or nid == target
            if nid.startswith("village_") and current_node and current_node.startswith("village_"):
                return nid == current_node or can_travel(current_node, nid)
            return True
        # [改稿前] return map_open and not map_locked and renpy.call_stack_depth() == 0 and link_open(current_node, nid)
        # 渔村（作者 2026-12-02, 学废都物语）：只有站在地点的主菜单时才能点地图走；进了对话或事件, 要用选项退出来
        if current_node and current_node.startswith("village_") and map_here not in VILLAGE_HUB_MENUS:
            return False
        return map_open and not map_locked and renpy.call_stack_depth() == 0 and can_travel(current_node, nid)

    # 能不能从 a 走到 b（作者 2026-12-02）：相邻的直接走；渔村里去过的地方可以直接点, 顺着地图上已经出现的路自动走过去
    # （没去过的只能走到相邻的）。路过的街道不算步数（village_moves 先不数, 之后再定）
    def can_travel(a, b):
        if link_open(a, b):
            return True
        if a is None or a == b or b not in nodes_entered or not (a.startswith("village_") and b.startswith("village_")):
            return False
        # 广度优先找一条路：中间经过的点都要已经出现在地图上
        seen = {a}
        todo = [a]
        while todo:
            n = todo.pop(0)
            for m in MAP_NODES[n]["links"]:
                if m in seen or not link_open(n, m) or m not in revealed:
                    continue
                if m == b:
                    return True
                seen.add(m)
                todo.append(m)
        return False

    # 走到一个渔村的地方, 把和它相连、还没出现的地点画上地图, 并且一闪一闪（village_new）, 走进去才不闪（作者 2026-12-02）
    # 村口（第二天早上才用）不在这里画
    def reveal_neighbors(nid):
        for m in MAP_NODES[nid]["links"]:
            if m not in revealed and m != "village_gate":
                # 有前提的地点：前提的地方没走进去过, 先不画（2026-12-06 作者：哈根家要先去过民兵空地）
                need = NODE_REVEAL_NEEDS.get(m)
                if need and need not in nodes_entered:
                    continue
                revealed.add(m)
                village_new.add(m)

    def link_open(a, b):
        if a is None or b not in MAP_NODES[a]["links"]:
            return False
        flag = MAP_LINK_FLAGS.get(frozenset([a, b]))
        return flag is None or flag in visited

# 渔村各地点的主菜单（作者 2026-12-02）：菜单写在这些 label 里时, 才能点地图走。
# 对话、事件里的菜单都不在这里, 地图暂时点不了, 要用选项退出来。山洞、丛林照旧（只看有没有菜单在等）
# 新写一个渔村地点时, 把它的主菜单 label 加进来
define VILLAGE_HUB_MENUS = {
    "home_menu", "fire_menu", "square_day_menu", "militia_menu", "hagen_menu", "tree_menu",
    "netyard_menu", "dock_menu", "fishing_menu", "keep_menu", "keep_yard_menu", "herb_menu",
    # 2026-12-06：哈根家门口（锁着门、取完锣以后）和草药小屋做完以后, 这两个菜单没有“离开”, 漏加就点不了地图
    "hagen_idle", "herb_after_menu",
}

# 当前菜单写在哪个 label 里（map_menu 记下）
default map_here = None

# 每个文件里 label 所在的行：用来查“当前这句写在哪个 label 底下”。第一次用时才建（启动时脚本还没全登记好）, 只是缓存, 不进存档
init python:
    import bisect
    LABEL_INDEX = {}

init -1 python:
    def enclosing_label():
        if not LABEL_INDEX:
            for name in renpy.get_all_labels():
                if name.startswith("_"):
                    continue
                node = renpy.game.script.lookup(name)
                LABEL_INDEX.setdefault(node.filename, []).append((node.linenumber, name))
            for rows in LABEL_INDEX.values():
                rows.sort()
        fn, ln = renpy.get_filename_line()
        rows = LABEL_INDEX.get(fn)
        if not rows:
            return None
        i = bisect.bisect_right(rows, (ln, "\uffff")) - 1
        return rows[i][1] if i >= 0 else None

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
        # 这个菜单写在哪个 label 里：渔村只在地点的主菜单（VILLAGE_HUB_MENUS）时地图能点
        store.map_here = enclosing_label()
        keep_page = kwargs.pop("keep_page", False)
        store.map_open = True
        try:
            if store.in_battle:
                # 战斗中：右栏被战斗画面盖住了, 菜单改用左下角的战斗选项窗（screens/battle.rpy 的 battle_choice）。
                # 重掷、说话的话题、施法、歌语……战斗里所有的 menu 都走这里, 不用一个个改
                rv = renpy.display_menu(items, screen="battle_choice")
            else:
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
        $ area_img = MAP_IMAGES.get(map_area())
        # 草图不进仓库：新拉下来的副本里没有这张图, 就当这个地区还没有底图（显示文字占位）
        if area_img and not renpy.loadable(area_img):
            $ area_img = None
        # 有底图的地区, 整个左栏铺羊皮纸
        if area_img:
            add MAP_PAPER
        $ here = MAP_NODES.get(current_node, {})
        # 场景还是地图：有底图、当前地点划了区域、而且不是在等玩家选地点（选地点必须看整张图）时, 才能显示场景
        $ show_scene = area_img and "area" in here and map_view == "scene" and not choosing

        if show_scene:
            # ---------- 场景：把当前地点那一块从草图上裁下来（crop）, 放大塞满左栏 ----------
            $ ax, ay, aw, ah = here["area"]
            $ k = min(float(SCENE_BOX[2]) / aw, float(SCENE_BOX[3]) / ah)
            add room_piece(current_node, int(aw * k), int(ah * k)):
                xalign 0.5
                ypos SCENE_BOX[1]

        elif area_img:
            # ---------- 地图：一开始是空白羊皮纸, 只有走进过的地点, 把它那一块画上去 ----------
            # 没进过洞穴通道, 就不可能知道后面是什么（作者要的）。还没走进、但已经知道的地点只有一个圆点
            for nid, node in MAP_NODES.items():
                if "area" in node and nid in nodes_entered and nid.startswith(map_area() + "_"):
                    $ fx, fy, fw, fh = area_to_panel(node["area"], map_area())
                    add room_piece(nid, fw, fh, fresh=(nid == map_fresh)) pos (fx, fy)
            # 晕开播完就清掉, 免得之后每点一句话, 屏幕重画时又从头晕开一遍
            if map_fresh:
                timer 1.2 action SetVariable("map_fresh", None)

        else:
            # 还没有地图图片的地区（渔村、丛林）：程序生成的底色 + 圆点 + 地点名（作者已定, 2026-11-20）
            $ region_bg = MAP_REGION_BG.get(map_area())
            if region_bg:
                add region_bg

        # 圆点只在地图上画（场景里不画, 想走就点右上角的“地图”）。学 Ruina：地点只是一个小圆点, 不挡住地图；
        # 只有一个圆点, 不写名字（作者要的）。“去过 / 没去过”两种圆点本地借用废都物语的图标（map_icon）
        if not show_scene:
            # 选地方时有热点能点：只让热点闪（不然全都在闪, 等于没有热点）
            # [改稿前] $ hot_any = HOTSPOTS_ON and any(n in revealed and node_clickable(n, choosing, target) for n in village_hot)
            # 2026-12-02：新出现的地点（village_new）不管热点开不开都闪
            $ hot_any = any(n in revealed and node_clickable(n, choosing, target) for n in (village_new | (village_hot if HOTSPOTS_ON else set())))
            for nid, node in MAP_NODES.items():
                if nid in revealed:
                    $ can_go = node_clickable(nid, choosing, target)
                    imagebutton:
                        pos node["pos"]
                        anchor (0.5, 0.5)
                        idle map_icon("visited" if nid in nodes_entered else "new")
                        hover map_icon("hover")
                        # 现在去不了的：小灰点
                        insensitive map_icon("far")
                        # 当前所在的地点：金圈, 不管能不能点
                        # 2026-12-02 作者：渔村不标“现在在哪”（金圈去掉）, 当前地点画成去过的圆点；山洞照旧
                        selected_idle map_icon("visited" if map_area() == "village" else "current")
                        selected_hover map_icon("hover" if map_area() == "village" else "current")
                        selected_insensitive map_icon("visited" if map_area() == "village" else "current")
                        selected current_node == nid
                        sensitive can_go
                        # 等玩家点地点时（move_to、开场）, 能点的那个点一闪一闪（作者要的“闪亮的点”）
                        # 2026-12-01：热点（village_hot）平时也闪, 只在被带着走（move_to 指定了 target）时不闪；
                        # 选地方时没有热点, 照旧全部闪
                        # [改稿前] at (map_blink if (choosing and can_go) else map_still)
                        # [改稿前] at (map_blink if ((HOTSPOTS_ON and nid in village_hot and not (choosing and target is not None)) or (choosing and can_go and not hot_any)) else map_still)
                        at (map_blink if ((((HOTSPOTS_ON and nid in village_hot) or nid in village_new) and not (choosing and target is not None)) or (choosing and can_go and not hot_any)) else map_still)
                        action If(choosing, Return(nid), [Function(nvl_clear), Function(enter_location, nid), Jump(node["label"])])
                    # 没有地图图片的地区：圆点旁边写地点名（有图的山洞不写, 作者已定）
                    if not area_img:
                        text node["name"]:
                            pos (node["pos"][0] + 22, node["pos"][1])
                            yanchor 0.5
                            size 24
                            color MAP_NAME_COLOR.get(map_area(), PAPER_INK)

        # 黑暗时整张地图压暗。Solid 不接收点击, 节点照样能点。放在最后才能盖住节点
        if not torch_lit:
            add Solid("#00000090")

        # 右上角：在场景和地图之间切换（只有有底图、当前地点划了区域时才有）
        if area_img and "area" in here and not choosing:
            textbutton ("地图" if map_view == "scene" else "场景"):
                xpos 940
                ypos 24
                xanchor 1.0
                # 羊皮纸上用深墨色；黑暗时纸被压暗, 换回浅色
                text_color (PAPER_INK if torch_lit else "#d8cfc0")
                text_hover_color (PAPER_INK_HOVER if torch_lit else "#ffd76a")
                # 切换时清掉 map_fresh, 免得切回地图又晕开一遍
                action [SetVariable("map_fresh", None), SetVariable("map_view", "map" if map_view == "scene" else "scene")]

        # 光亮按钮：开场火把亮起时才出现（mouth_intro）。放在压暗层后面, 黑暗时才看得清。图标是占位
        # 亮着点一下灭火把；黑着点一下花 1 份木材点火把。和地图节点一样, 只在菜单等选择时能点
        if light_shown:
            if torch_lit:
                textbutton "{image=gui/icons/torch_lit.png}光亮":
                    xpos 40
                    ypos 24
                    # 羊皮纸上用深墨色（看得清）, 不能点时是淡墨
                    text_color PAPER_INK
                    text_hover_color PAPER_INK_HOVER
                    text_insensitive_color PAPER_INK_DIM
                    action Jump("put_out_torch")
                    # torch_anywhere：地图锁着也能点火把（荆棘堡地窖, 2026-12-06）
                    sensitive map_open and (torch_anywhere or not map_locked) and renpy.call_stack_depth() == 0
            else:
                textbutton "{image=gui/icons/torch_out.png}黑暗":
                    xpos 40
                    ypos 24
                    # 黑暗时纸被压暗, 用浅色
                    text_color "#d8cfc0"
                    text_hover_color "#ffd76a"
                    text_insensitive_color "#8a7a7a"
                    # 没有木材时用陈年灯油（荆棘堡地窖, 2026-11-24）
                    action If(has_item("wood") or has_item("lamp_oil"), Jump("light_torch"), Notify("没有木材了"))
                    sensitive map_open and (torch_anywhere or not map_locked) and renpy.call_stack_depth() == 0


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
# 不给“点击哪里”的提示（作者已定：只有开场第一次点伊斯平的家时说一次, 见 village_intro；山洞 Demo 直接开局时 mouth_intro 说一次）
# hint=True：例外地提示一行, 点名要去的地方（钓鱼到天黑, 作者觉得回家不明显, 2026-12-06）
label move_to(nid, hint=False):
    $ revealed.add(nid)
    if hint:
        $ move_hint_name = MAP_NODES[nid]["name"]
        "{size=-6}{color=#9a8f7e}（点击左侧地图上闪烁的「[move_hint_name]」）{/color}{/size}{nw}"
    call screen left_panel(choosing=True, target=nid)
    show screen left_panel
    $ enter_location(nid)
    nvl clear
    return
