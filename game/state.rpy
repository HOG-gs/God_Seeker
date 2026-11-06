default visited = set()      # 调查过的点
default clues = []           # 拿到的线索
default hp = HP_MAX          # 当前生命, 玩家看不到数字, 只看到伤势档位
default inspiration = 3      # 3 灵感点数
default map_open = False         # 右栏有菜单在等选择时为 True, 由 map_menu 自动开关
default current_node = None      # 当前所在的地图节点 id；开场还在洞外时为 None
default current_place = "洞前"   # 当前地点, 状态栏显示
default revealed = {"cave_mouth"} #地图上的第二个节点


