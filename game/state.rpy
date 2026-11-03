default visited = set()      # 调查过的点
default clues = []           # 拿到的线索
default injury = 0           # 0 完好 1 受伤 2 重伤 3 倒下
default inspiration = 3      # 3 灵感点数
default map_open = False         # 右栏有菜单在等选择时为 True, 由 map_menu 自动开关
default current_node = None      # 当前所在的地图节点 id；开场还在洞外时为 None
default current_place = "洞前"   # 当前地点, 状态栏显示
default revealed = {"cave_mouth"} #地图上的第二个节点


