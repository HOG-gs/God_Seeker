default visited = set()      # 调查过的点
default clues = []           # 拿到的线索
default inventory = {}       # 背包里的道具：{道具 id: 数量}
default torch_lit = False     # 火把亮着为 True；熄了就是黑暗。开场还没点, 到“火把照亮”那句才亮（systems/light.rpy）
default light_shown = False   # 开场点亮火把后为 True, 状态栏才出现光亮图标
default bag_unlocked = False # 拿到过第一件道具后为 True, 状态栏才出现“背包”
default hp = HP_MAX          # 当前生命, 玩家看不到数字, 只看到伤势档位
default inspiration = 3      # 3 灵感点数
default exhaustion = 0       # 力竭等级, 0 到 3
default map_open = False         # 右栏有菜单在等选择时为 True, 由 map_menu 自动开关
default current_node = None      # 当前所在的地图节点 id；开场还在洞外时为 None
default current_place = "洞前"   # 当前地点, 状态栏显示
default revealed = {"cave_mouth"} #地图上的第二个节点
default enemy_id = None # 对应敌方单位
default enemy_hp = 0 # 对应敌方生命值
default path_sing_count = 0 # 洞穴通道唱成功了几次
default bones_state = "dormant" # 外厅残骨："dormant" 是骨堆, "awake" 醒了, "pacified" 被祷文劝回去, "destroyed" 被打碎
default bones_first = False # 残骨醒着时, 进外厅是不是它先手
default ap = 0
default ap_carry = 0
default enemy_disadv = False
default enemy_block_down = 0
default enemy_intent = None
default enemy_stunned = False
default enemy_hesitant = False
default enemy_skip = False # 你先动一回合时, 敌人这回合不行动
default enemy_mocked = False # 被恶言相向打中, 下一次攻击 -1d4
default battle_temp_insp = 0 # 激励之语给的、这场战斗里还没用掉的灵感
default battle_result = None # 这场战斗的结果, battle_end 返回它
default talk_used = set() # 这场冲突里用过的一次性话题
default seal_runes = 0 # 封印门上亮了几枚符文（按顺序念祷文）
default hall_answers = {} # 外厅推理问卷的答案：{题目 id: 答案 id}，每次进问卷都清空



