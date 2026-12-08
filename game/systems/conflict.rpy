# 冲突框架：规则见 docs/spec/02-systems.md 第 6 节

# 敌人表：id -> 名字、生命、AC、攻击加值、伤害、阶段表。预兆、话题、败北 label 等用到时再加。
# damage 是 (骰子个数, 骰子面数, 固定加值), (1, 6, 2) 就是 1d6+2。
# stages 从高往低排：(这一档的生命下限, 阶段名字)。

# 伊斯平的 AC 和伤害骰改成从装备算：player_ac()、player_damage()（systems/equipment.rpy）
define ENEMIES = {
    # 外厅：第一场冲突, 基础怪
    "tainted_bones": {
        "name": "邪息残骨",
        # 亡灵：初光必中, 还有额外伤害
        "undead": True,
        "hp": 13,
        "ac": 8,
        # 先攻（作者已定 2026-11-21）：敏捷 12（+1）, 先攻 = 敏捷调整值 +0 = +1
        "dex": 12,
        "init": 1,
        "attack": 2,
        "damage": (1, 6, 2),
        "stages": [
            (10, "完好"),
            (5, "拆臂"),
            (1, "骨架松动"),
            (0, "散架"),
        ],
        "intents": {
            "strike": {
                "text": [
                    "它高举手臂，下颌咔哒作响。",
                    "它的骨手攥紧了，虽然也不是完全紧，慢慢举过头顶。",
                    "它歪着头看你，一只手臂向后拉开，看上去随时会散架！",
                ],
                "attack_text": [
                    "注意了！骨手朝你砸了过来！",
                    "骨手呼的一声朝你的脑袋落下！",
                    "它一爪子朝你挥了过来！",
                ],
                "hit_text": [
                    "骨手重重砸在你身上。",
                    "骨节砸在你的肩膀上，疼得你龇牙咧嘴。",
                    "它的指骨划过你的胳膊，留下几道血痕。",
                ],
                "miss_text": [
                    "骨手擦着你的肩膀挥了过去。",
                    "你一偏头，骨手砸在了空处。",
                    "它的手挥得太猛，自己踉跄了一下，不过还是能动！",
                ],
                "hit_sfx": "bone_punch.mp3",
            },
            "charge": {
                "text": [
                    "它骨节一节一节绷紧，身形下移，双手后垂。",
                    "它弓起背，整副骨架都压低了。",
                    "它的脚骨在地上刨了两下，眼中幽暗的火焰好像要从眼眶里喷出来。",
                ],
                "attack_text": [
                    "它朝着你猛冲而来！",
                    "它整个扑了过来！",
                    "骨架咔啦咔啦地朝你撞了过来！",
                ],
                "hit_text": [
                    "它的整副骨架撞在你身上。",
                    "你被撞得倒退好几步，险些被撞倒在地。",
                    "它的肋骨像笼子一样撞上了你的盾，又撞上了你。",
                ],
                "miss_text": [
                    "它擦着你冲了过去，骨节在地上拖拽出声。好险！",
                    "你侧身一让，它一头撞进了墙根。",
                    "它冲过了头，在地上滑出老远。",
                ],
                "extra_damage": 6,
                "hit_sfx": "bash.mp3",
            },
        },
        # 你攻击它时的描写（battle_attack）：出手、打中、落空；强力攻击单独一套
        "player_texts": {
            "attack": [
                "你踏前一步，挥剑朝它砍去。",
                "你看准骨架的空当，一剑刺了过去。什么叫刺骨架？",
                "你举盾护住身前，剑从盾侧斜劈出去。",
            ],
            "hit": [
                "剑刃砍进了骨缝，几块碎骨飞了出去。",
                "这一剑结结实实地落在它的肋骨上，咔嚓一声。",
                "你的剑扫过它的锁骨，紫黑色的烟雾从裂口里漏了出来。",
            ],
            "miss": [
                "它晃了一下，你的剑只劈开了一团烟雾。",
                "剑锋擦着它的颅骨过去，什么也没碰到。",
                "你砍偏了，剑尖在石板上擦出一串火星。",
            ],
            "strong": [
                "你迅速双手握剑，把全身的力气压了上去。",
                "你用盾撞开它的手臂，紧跟着一剑劈下。",
                "你大喝一声，抡圆了剑砸了过去。",
            ],
            "strong_hit": [
                "这一剑劈得它整副骨架都歪了，碎骨四散。",
                "你连盾带剑撞了上去，它被砸得倒退好几步，骨头哗啦作响。",
                "剑刃从它的肩胛一路劈到胸口，烟雾猛地喷了出来。",
            ],
            "strong_miss": [
                "你用力过猛，它一缩身，你差点扑到地上。",
                "虽然难以置信，但它的骨手把你的剑拨开了，力气全落了空。",
                "剑重重砸在它身旁的土地上，震得你手发麻。",
            ],
            # 抬臂挡下你的普通攻击
            "block": [
                "它抬起手臂，挡下了大半力道。",
                "它的骨臂横在身前，你的剑被卡住了一半。",
                "咔的一声，它用前臂架住了这一剑，只有部分力道传了上去。",
            ],
        },
        # 抬臂挡：普通攻击打中时伤害减半, 之后手臂垂下两回合（battle_attack）
        "arm_block": True,
        "talk_label": "bones_talk",
    },

    # 第一章⑤丛林：拦路的母野猪, 第一次战斗（story/jungle/jungle.rpy）。
    # 数值和台词作者看过（2026-11-20：没问题）。打得疼但不致命；打赢了它会逃走（不杀死）；打输了不会游戏结束（场景里处理）
    "wild_sow": {
        "name": "母野猪",
        "hp": 11,
        "ac": 10,
        # 先攻（作者已定 2026-11-21）：敏捷 10, 先攻 = d20 + 敏捷调整值 +0。dex 也用来比平手
        "dex": 10,
        "init": 0,
        "attack": 3,
        "damage": (1, 6, 0),
        "stages": [
            (8, "怒气冲冲"),
            (4, "喘着粗气"),
            (1, "踉踉跄跄"),
            (0, "掉头逃走"),
        ],
        # 打赢时的那一句（battle_enemy_phase）：它不死, 逃走
        "defeat_text": "它哀叫一声，掉头钻进灌木丛，猪崽们跌跌撞撞地跟了上去。",
        "intents": {
            "gore": {
                "text": ["它低着头，鼻子里喷着粗气。"],
                "attack_text": ["它一甩头，獠牙朝你挑了过来！"],
                "hit_text": ["獠牙划过你的腿，火辣辣地疼。"],
                "miss_text": ["獠牙擦着你的盾挑了过去。"],
            },
            "charge": {
                "text": ["它压低了头，前蹄在地上一下一下地刨。"],
                "attack_text": ["它低着头冲了过来！"],
                "hit_text": ["它一头撞在你身上，你被撞得倒退好几步。"],
                "miss_text": ["它擦着你冲了过去，一头扎进灌木丛，又转了回来。"],
                "extra_damage": 2,
            },
        },
        "talk_label": "sow_talk",
    },

    # 第一章下午：和贝克林在民兵空地切磋（story/village/afternoon.rpy）。第一场战斗（作者已定，2026-11-22）
    # spar：切磋。输了不算倒下（player_down 里用 down_text, 不放倒下的音乐）, 打完生命恢复原样
    # 数值是占位：她是民兵, 旧皮甲 AC 13（08-world 贝克林的属性候选）；短棍伤害压低, 反正打完不算伤
    # 描写全是 Claude 写的, 待润色
    # 第一章下午的切磋：哈根让你教那个胆小的新兵（作者已定，2026-11-23, 替代原来和贝克林切磋）。
    # 数值是候选（作者已认可先这样）：比贝克林弱一截。名字就叫“新兵”（作者已定）
    # 招式里的 unless：这个 store 变量为 True 时不出这一招（他不再闭眼乱抡：打过气、或者你提醒过他注意呼吸）
    # attack_bonus（招式里可选）：这一招额外的命中加值
    "recruit_spar": {
        "name": "新兵",
        "pronoun": "他",
        "spar": True,
        "hp": 8,
        "ac": 11,
        "dex": 10,
        "init": 0,
        "attack": 2,
        "damage": (1, 4, 0),
        "stages": [
            (6, "手抖个不停"),
            (3, "喘着粗气"),
            (1, "脚下乱了"),
            (0, "扔了棍子认输"),
        ],
        "defeat_text": "他手一松，棍子掉在了地上：“我、我输了……”",
        "down_text": "你一屁股坐在了地上。新兵愣住了，民兵们炸了锅：“新兵把伊斯平打趴下了！”",
        "intents": {
            "flail": {
                "weight": 2,
                "unless": "recruit_steady",
                "text": ["他闭上眼睛，大叫了一声。"],
                "attack_text": ["棍子胡乱抡了过来！"],
                "hit_text": ["棍子歪歪扭扭砸在你胳膊上，倒是不怎么疼。"],
                "miss_text": ["你往旁边一让，他自己差点摔出去。"],
            },
            "thrust": {
                "text": ["他咬着牙，棍头对准你的肚子，手还在抖。"],
                "attack_text": ["他往前一戳！"],
                "hit_text": ["一棍子戳在你肚子上，你“哎哟”一声。他比你还慌：“对、对不起！”"],
                "miss_text": ["你把棍子拨开，他踉跄了半步。"],
            },
        },
        "talk_label": "spar_talk",
    },

    # 内厅：王冠骑士史东。设计见 Claude Docs「内厅与史东草稿」
    # 和残骨不同, 他的招式按战意分组, 放在 stance_intents 里（不用 intents）：
    #   "oath" 守誓（手甲, 多半只赶你走）/ "corrupt" 侵蚀（巨剑）/ "waver" 动摇（不出手, 等你回答自问）
    # 招式里新加的字段（没写就是默认值）：
    #   weight  抽到的权重, 默认 1。守誓时驱赶最常见
    #   attack  False 表示这一招不攻击（驱赶、恐惧之容、动摇时）, 默认 True
    #   damage  这一招自己的伤害骰, 不写就用敌人的 damage
    #   hits    一回合打几下, 默认 1（横扫）
    #   again_text  第二下之前的过渡句（横扫）
    #   effect  打中以后的附加效果：
    #           "shove" 不造成伤害, 你下回合没有行动点；"lethal" 没挡住就一击倒下；
    #           "fear" 不攻击, 你过洞悉检定, 没过下回合检定劣势、不能逃跑
    #   hit_sfx  打中你时的音效；miss_sfx 落空（没打中、被你闪开）时的音效。都是 game/audio/sfx 里的文件名, 不写就不放
    # reactions 也按战意分组：玩家做了某件事（事件名）, 他插一段动作。
    #   "player_miss" 你的近战落空（还击）；"dawn_hit" 你的初光打中他（反扑：force_intent 指定他下一招）
    #   反应里也可以写 sfx：这段动作的音效（还击的拳头）
    # 所有描写都可以写成列表, 每次随机抽一句（pick）
    "stone": {
        "name": "史东·布莱克伍德",
        "undead": True,
        "hp": 50,
        "ac": 21,
        # 先攻（作者已定 2026-11-21）：敏捷 13（+1）, 先攻再加熟练加值 +2 = +3。
        # 熟练 +2 是从攻击 +6 = 力量 +4（伤害 1d6+4）+ 熟练 +2 推出来的
        "dex": 13,
        "init": 3,
        "attack": 6,
        "damage": (1, 6, 4),
        "stages": [
            (30, "他眼中的火焰熊熊燃烧"),
            (15, "他眼中的火焰暗淡了"),
            (0, "倒下"),
        ],
        # 生命掉到这个数以下, 咏唱过的初光才能把他打入动摇；在这之前打中只会激怒他（反扑）
        "waver_below": 30,
        # 你的近战落空时, 那个声音提醒一句（battle_attack）。按顺序, 每句这场战斗里只说一次, 说完就不再提醒
        "miss_hints": [
            "伊斯平，你这剑法，给他挠痒都不够。",
            "砍不进去的，伊斯平。那身板甲可不是摆设。",
            "别光顾着挥剑了，伊斯平。想想你还带着什么。",
        ],
        # Boss 战不说“它现在看起来：……”（他的状态靠描写和战意变化来表现）。不写就是 True, 杂兵照常说
        "show_stages": False,
        # BGM（battle_music 按顺序挑）：这个战意有专门的曲子就放它（动摇）；
        # 不然进了光芒状态放 light_music（吊坠复活后的逆转曲）；都不是就放 music（开打时那首）
        "music": MUSIC_STONE_FIGHT,
        "light_music": MUSIC_STONE_LIGHT,
        "stance_music": {
            "waver": MUSIC_WAVER,
        },
        "stance_intents": {
            "oath": {
                "drive": {
                    "text": [
                        "他站着没动。“离开吧，凡人。此处已经没有汝要找的东西。”",
                        "“走吧。汝应该已经得到汝想要的了。”他的声音低沉。",
                        "他看着你，一步也没有挪。“离开，趁吾还愿意放汝走。”",
                        "“此殿不需要访客。”",
                    ],
                    "weight": 3,
                    "attack": False,
                },
                "shove": {
                    "text": [
                        "他将一只手伸向你的胸口。",
                        "他的手甲张开，朝你按了过来。",
                        "他上前半步，肩膀微微下沉。",
                    ],
                    "attack_text": [
                        "他一掌推在你的胸口上！",
                        "手甲按在你的胸口，一股巨力推了过来！",
                        "他用肩膀把你轻松撞开！",
                    ],
                    "hit_text": [
                        "你踉跄着退了好几步，喘不上气。“快走。”",
                        "你被推得撞上了石柱，眼前一阵发黑。“离开吧。”",
                        "你倒退几步才站稳，胸口闷得发疼。“还不走吗。”",
                    ],
                    "miss_text": [
                        "你侧身让开了那只手。",
                        "你矮身一钻，他的手甲擦着你的头发过去。",
                        "你往后一跳，他推了个空。",
                    ],
                    "weight": 2,
                    "effect": "shove",
                    "hit_sfx": "bash.mp3",
                },
                "punch": {
                    "text": [
                        "他不耐烦地握紧了手甲。",
                        "他的拳头攥紧了，甲片咯吱作响。",
                        "他的手甲抬到了胸前，摆好了架势。",
                    ],
                    "attack_text": [
                        "铁拳朝你砸了过来！",
                        "他一拳挥了过来！",
                        "手甲带着风声迅速袭来！",
                    ],
                    "hit_text": [
                        "手甲重重砸在你身上。",
                        "这一拳砸在你的肋下，你疼得弯下了腰。",
                        "铁拳擦过你的脸颊，嘴里一股铁锈味。",
                    ],
                    "miss_text": [
                        "拳头擦着你的脸过去了。",
                        "你举盾一挡，拳头砸在盾沿上滑开了。",
                        "你往旁边一闪，他的拳头砸在了空处。",
                    ],
                    "weight": 2,
                    "hit_sfx": "gauntlet_punch.mp3",
                },
            },
            "corrupt": {
                "dark_slash": {
                    "text": [
                        "黑暗顺着巨剑的剑身爬了上去，越聚越浓。",
                        "他双手举起巨剑，黑暗在剑刃上翻滚，像一团烧不尽的火。",
                        "巨剑上的黑暗凝成了一道漆黑的刃。",
                    ],
                    "attack_text": [
                        "巨剑裹着黑暗劈了下来！",
                        "那道漆黑的剑刃朝你斩落！",
                        "他一剑劈下，黑暗像潮水一样涌来！",
                    ],
                    "hit_text": [
                        "黑暗吞没了你。",
                        "剑刃落下的那一刻，你什么也看不见了。",
                        "冰冷的黑暗从伤口灌进了你的全身。",
                    ],
                    "miss_text": [
                        "你扑到一边，黑暗在你身后狂涌。",
                        "你就地一滚，巨剑在石板上劈出一道深沟。",
                        "你堪堪闪开，黑暗擦着你的脚跟散去。",
                    ],
                    # 撞上光芒之盾
                    "shield_text": [
                        "黑暗的斩击撞在光芒之盾上，碎成了一片黑雾。",
                        "巨剑劈在光芒之盾上，黑暗像水一样四散溅开。",
                    ],
                    "weight": 1,
                    "damage": (2, 6, 4),
                    "effect": "lethal",
                    "miss_sfx": "greatsword_swing.mp3",
                    "hit_sfx": "greatsword_slash.mp3",
                },
                "sweep": {
                    "text": [
                        "他压低身子，巨剑拖在身后。",
                        "他把巨剑横在腰间，脚下慢慢挪动。",
                        "巨剑在他身后划出一道弧，剑尖擦着地面。",
                    ],
                    "attack_text": [
                        "巨剑横扫过来！",
                        "剑刃贴着地面扫向你的躯干！",
                        "巨剑带着呼啸声横扫而来！",
                    ],
                    "hit_text": [
                        "剑刃划过了你的身体。",
                        "剑身拍在你身上，把你扫得原地转了半圈。",
                        "你的盾被扫开，剑刃在你身上留下一道口子。",
                    ],
                    "miss_text": [
                        "你及时伏低了身子。",
                        "你跳了起来，剑刃从你脚下扫过。",
                        "你举盾一架，剑刃在盾面上擦出一串火星。",
                    ],
                    "again_text": [
                        "他又一剑砍了过来！",
                        "他手腕一翻，巨剑又扫了回来！",
                        "还没完！巨剑又折了回来！",
                    ],
                    "weight": 2,
                    "damage": (1, 8, 4),
                    "hits": 2,
                    "miss_sfx": "greatsword_swing.mp3",
                    "hit_sfx": "greatsword_slash.mp3",
                },
                "dread": {
                    "text": [
                        "他的头盔转向你，盔缝里只有黑暗。你感到他眼中的邪恶，你需要做点什么来摆脱。",
                        "他停了下来。盔缝里的紫火盯着你，你的手开始发抖，你必须得做点什么。",
                        "黑暗从他身上漫开，神殿里的光一下子暗了几分。",
                    ],
                    "weight": 1,
                    "attack": False,
                    "effect": "fear",
                },
            },
            "waver": {
                "pause": {
                    "text": "他的剑尖在发抖。",
                    "attack": False,
                },
            },
        },
        "reactions": {
            "oath": {
                "player_miss": {
                    "text": [
                        "他顺势还了你一拳。“不要贸然出手。”",
                        "他抓住你的空当，手甲砸在你的背上。“莽撞。”",
                        "你的剑落一半，他的拳头已经到了。“汝是赢不了的。”",
                    ],
                    "damage": (1, 4, 0),
                    "sfx": "gauntlet_punch.mp3",
                },
            },
            "corrupt": {
                "dawn_hit": {
                    "text": [
                        "“这光……不配在汝手中！”",
                        "“住手！那是主的光！”",
                        "“汝竟敢……用主的光对着吾！”",
                    ],
                    "force_intent": "dark_slash",
                },
            },
        },
        # 你攻击他时的描写（battle_attack）。他穿着全身板甲, 大多数时候砍不进去
        "player_texts": {
            "attack": [
                "你挥剑朝他砍去。",
                "你找准他甲片的接缝，一剑刺了过去。",
                "你压低身子，剑锋扫向他的膝甲。",
            ],
            "hit": [
                "剑刃卡进了甲片的缝隙，一股黑雾从里面漏了出来。",
                "这一剑砍在他的肩甲上，凹下去一块。",
                "你的剑从他的护颈下刺了进去，好像是刺入了黑暗。",
            ],
            "miss": [
                "剑砍在他的胸甲上，滑开了。",
                "当的一声，你的剑被板甲弹了回来，震得你虎口发麻。",
                "他只是侧了侧身，你的剑就砍空了。",
            ],
            "strong": [
                "你双手握剑，把全身的力气压了上去。",
                "你用盾冲锋向前，紧跟着一剑劈下。",
                "你大喝一声，抡圆了剑朝他的头盔砸去。",
            ],
            "strong_hit": [
                "这一剑劈得他退了半步，但也仅此而已了。",
                "你的剑砸在他的头盔上，他的脑袋被砸得偏了一偏。",
                "盾和剑一前一后撞上去，他的胸甲凹了一点。",
            ],
            "strong_miss": [
                "他抬起手甲，硬生生接住了你的剑。",
                "你用尽全力的一剑砸在他的臂甲上，只留下一道白痕。",
                "他向后让了一步，你差点被自己的力气带倒。",
            ],
        },
        # 侵蚀时, 没咏唱过的初光被黑暗吞掉, 不造成伤害（cast_dawn）
        "dawn_absorb_stances": ["corrupt"],
        "dawn_absorb_text": [
            "你的光芒被他身上的黑暗包裹、吞噬，消失不见了。这样的光好像不足以造成威胁。",
        ],
        # 动摇时每回合他问自己的那一句, 按答到第几题取（enemy_waver_step）
        "waver_lines": [
            "“吾究竟是谁来着？”",
            "“吾究竟在做什么？”",
            "“主为何不回答吾？”",
        ],
        # 答到第几题时, 回合开头那个声音先说一句
        "waver_voice": {2: "送他安息罢，伊斯平。"},
        "talk_label": "stone_talk",
    },
}

# 通用的战斗描写（不分敌人）：你的应对、你挨打以后那个声音的一句。每次随机抽一句
define BATTLE_TEXTS = {
    "block_ok": [
        "你举起盾牌挡住了部分冲击力。你受到的伤害减半了！",
        "你把盾牌迎了上去，手臂震得发麻，但扛住了大半。",
        "盾牌接住了这一下，你咬牙稳住了脚步。",
    ],
    "block_fail": [
        "你的盾举慢了半拍。",
        "盾牌被砸偏了，你没能挡住。",
        "你没站稳，盾牌被撞开了。",
    ],
    "dodge_ok": [
        "好闪！你闪过了攻击，没有受到任何伤害！",
        "你一侧身，攻击贴着你过去了。",
        "你向后一跳，躲得干干净净。",
    ],
    "dodge_fail": [
        "你想躲，却慢了一步。",
        "你脚下一滑，没能躲开。",
        "可惜，你并不够快。",
    ],
    "hurt_voice": [
        "当心，伊斯平！",
        "伊斯平，别光顾着挨打！",
        "疼吧？下次躲快点，伊斯平。",
        "稳住，伊斯平。",
    ],
}

init python:
    def roll_damage(damage, crit=False):
        count, sides, bonus = damage
        total = bonus
        if crit:
            count*=2
        i = 0
        while i < count:
            total+= renpy.random.randint(1, sides)
            i+=1
        return total

    def current_intents():
        enemey = ENEMIES[enemy_id]
        if "stance_intents" in enemey:
            return enemey["stance_intents"][enemy_stance]
        else:
            return enemey["intents"]

    # 按权重抽这回合的招式：招式里的 weight 越大越常见, 没写就是 1
    def choose_intent():
        intents = current_intents()
        # 写了 unless 的招式：那个 store 变量为 True 时不出（新兵不再闭眼乱抡）
        names = [n for n in intents if not getattr(store, intents[n].get("unless", "_no_such_flag"), False)]
        weights = [intents[n].get("weight", 1) for n in names]
        return renpy.random.choices(names, weights=weights)[0]

    # 这回合的招式：被反应指定过下一招（反扑）就用它, 用完清空；否则按权重抽。
    # 指定的招式不在当前战意的招式表里（战意已经变了）, 就当没指定
    def next_intent():
        forced = store.enemy_forced_intent
        store.enemy_forced_intent = None
        if forced is not None and forced in current_intents():
            return forced
        return choose_intent()

    # 描写可以写成一句, 也可以写成几句的列表：列表就随机抽一句, 免得一场长战里反复看到同一句
    def pick(text):
        if isinstance(text, (list, tuple)):
            return renpy.random.choice(text)
        return text

    # 敌人 player_texts 里的一套描写（你攻击它时）；这个敌人没写就返回 None
    def player_text(kind):
        texts = ENEMIES[enemy_id].get("player_texts", {}).get(kind)
        return pick(texts) if texts else None

    # 回合开头说的那句：平时是招式的预兆；动摇时换成他问自己的那一句（敌人表里的 waver_lines）
    def intent_display():
        lines = ENEMIES[enemy_id].get("waver_lines")
        if enemy_stance == "waver" and lines:
            return lines[min(enemy_waver_step, len(lines) - 1)]
        return pick(current_intents()[enemy_intent]["text"])

    # 现在该放哪首战斗曲（敌人表里的 stance_music / light_music / music）。没写就是 None, 不换曲子
    def battle_music():
        e = ENEMIES[enemy_id]
        track = e.get("stance_music", {}).get(enemy_stance)
        if track:
            return track
        if light_state and e.get("light_music"):
            return e["light_music"]
        return e.get("music")

    # 落空提醒：敌人表 miss_hints 里还没说过的下一句；都说过了（或者没写）返回 None。记在 talk_used, 每场战斗重来
    def next_miss_hint():
        for i, hint in enumerate(ENEMIES[enemy_id].get("miss_hints", [])):
            key = "miss_hint_%d" % i
            if key not in talk_used:
                talk_used.add(key)
                return hint
        return None

    def enemy_stage():
        stages = ENEMIES[enemy_id]["stages"]
        for floor, name in stages:
            if enemy_hp >= floor:
                return name
            
    def roll_initiative():
        # 伊斯平：d20 + 敏捷调整值
        ispin_dex = ABILITIES["Dex"]
        ispin_total = renpy.random.randint(1, 20) + ability_mod("Dex")

        # 敌人：d20 + 先攻加值；敏捷用来比平手。表里还没写的先当 0 和 10（数值待定）
        e = ENEMIES[enemy_id]
        enemy_dex = e.get("dex", 10)
        enemy_total = renpy.random.randint(1, 20) + e.get("init", 0)

        # 排序键：(先攻, 敏捷, 是不是友方)
        keys = {
            "ispin": (ispin_total, ispin_dex, True),
            "enemy": (enemy_total, enemy_dex, False),
        }
        return sorted(keys, key=keys.get, reverse=True)

# 用法：call battle("tainted_bones")
# 参数：eid 敌人 id；enemy_first 敌人先手（你这回合来不及应对）；
#       free_round 你先完整动一回合，它这回合不行动；start_hp 起始生命，不填就是表里的值；
#       stance 开局的战意（只有招式按战意分组的敌人用, 比如史东 "oath" / "corrupt"）
# 返回：_return = "win" / "lose" / "pacified"。所有结局都经过 battle_end（收回激励语调给的临时灵感）。
# 登场的文字写在场景里, 这里不写（每个敌人、每种开局都不一样）。
# mocked：开打前就被打击了士气（切磋前的垃圾话威吓成功）, 它的第一次攻击 -1d4, 和恶毒语调一样
label battle(eid, enemy_first=False, free_round=False, start_hp=None, stance=None, revive=False, mocked=False):
    $ enemy_id = eid
    show screen battle_scene
    $ narrator = battle_narrator
    $ enemy_stance = stance
    $ enemy_forced_intent = None
    $ enemy_dazed = False
    $ enemy_daze_cooldown = 0
    $ enemy_prev_stance = None
    $ light_state = False
    $ shield_up = False
    $ guard_up = False
    $ player_feared = False
    $ enemy_waver_step = 0
    $ enemy_hp = ENEMIES[eid]["hp"] if start_hp is None else start_hp
    $ ap_carry = 0
    $ enemy_disadv = False
    $ enemy_block_down = 0
    $ enemy_stunned = False
    $ enemy_hesitant = False
    $ enemy_skip = free_round
    $ enemy_mocked = mocked
    $ battle_temp_insp = 0
    $ talk_used = set()
    $ dawn_pending = False
    $ dawn_pending_chanted = False
    $ dawn_chanted = False
    $ battle_revive = revive
    $ revive_used = False
    $ in_battle = True
    # 开局就是侵蚀（史东：拿了陪葬品）：亵渎已经发生过了, 之后从动摇被砍回侵蚀时不再演亵渎（也没有吊坠复活, 所以不会有光芒状态）
    if stance == "corrupt":
        $ talk_used.add("desecrated")

    # 先攻（第 5 步）：每轮开头重掷。开局的两种特例只管第一轮的顺序（作者已定, 规格 02-systems 第 17 节）：
    #   enemy_first 敌人先手：第一轮它先动；你的行动点还没刷新（0 点）, 所以这一下来不及应对
    #   free_round 你先完整动一回合：第一轮你先动, 它这回合不行动（enemy_skip）
    $ ap = 0
    $ turn_order = []
    $ turn_index = 0
    if enemy_first:
        $ first_order = ["enemy", "ispin"]
    elif free_round:
        $ first_order = ["ispin", "enemy"]
    else:
        $ first_order = None

# ---------- 每一轮的开头：掷先攻、抽敌人这一轮的招式 ----------
label battle_round:
    nvl clear
    # 这回合还没抽招式。回合开头的初光要是让他换了战意, stance_change 看到它是 None 就不用重抽
    $ enemy_intent = None
    if enemy_daze_cooldown > 0:
        $ enemy_daze_cooldown -= 1
    # 光芒状态：神殿每回合都把环位补满
    if light_state:
        $ spell_slots = SPELL_SLOTS_MAX
    if enemy_block_down > 0:
        $ enemy_block_down -= 1

    # 这一轮的顺序：第一轮可能有固定顺序, 之后每轮重掷（平手比敏捷, 再平手友方先）
    if first_order:
        $ turn_order = first_order
        $ first_order = None
    else:
        $ turn_order = roll_initiative()
    $ turn_index = 0

    # 敌人这一轮要做什么, 在轮开头就抽好、说出来：你先动时能看着它的预兆选指令
    $ enemy_intent = next_intent()
    # 动摇时那个声音在最后一题前提醒一句（敌人表里的 waver_voice）
    if enemy_stance == "waver" and enemy_waver_step in ENEMIES[enemy_id].get("waver_voice", {}) and "waver_voice_%d" % enemy_waver_step not in talk_used:
        $ talk_used.add("waver_voice_%d" % enemy_waver_step)
        $ waver_voice = ENEMIES[enemy_id]["waver_voice"][enemy_waver_step]
        "[waver_voice]"
    $ intent_text = intent_display()
    if enemy_stunned:
        $ intent_text = "它还没从刚才那一撞里稳住身形。"
    "[intent_text]"

# ---------- 轮到谁：按 turn_order 一个个来, 这一轮都动完就进下一轮 ----------
label battle_next_turn:
    if turn_index >= len(turn_order):
        jump battle_round
    if turn_order[turn_index] == "enemy":
        jump battle_enemy_phase

# ---------- 你的回合：行动点在轮到你的这一刻刷新（作者已定） ----------
label battle_player_turn:
    # 上回合放的普通初光, 到这回合开头才生效；咏唱只管当回合, 新回合清掉
    $ dawn_chanted = False
    if dawn_pending:
        $ dawn_pending = False
        "剑尖上的光蓄满了。"
        call cast_dawn(dawn_pending_chanted)
        $ dawn_pending_chanted = False
        if enemy_hp <= 0:
            jump battle_after_player

    $ ap = min(2 + ap_carry, 3)
    $ ap_carry = 0
    # 光芒之盾和防御只管到你下一次行动前
    $ shield_up = False
    $ guard_up = False
    # 原来的“本回合你所拥有的行动点：[ap]”去掉了：卡片上一直显示着行动点
    # 第一次战斗的提示（只出现一次；第一章是下午和贝克林切磋, 山洞 Demo 是外厅残骨）。文字作者已定（2026-11-21）
    if "hint.battle.turn" not in visited:
        $ visited.add("hint.battle.turn")
        "{size=-6}{color=#9a8f7e}（在左下角选择你的行动。把鼠标停在按钮上，可以看到说明。每一轮都会重新决定先后，没用完的行动点可以留着，用来进行应对。）{/color}{/size}"
    # 攻击检定：力量 + 熟练（熟练手上的武器才加）, 见 skill_mod 的 "attack"
    $ tag_attack = check_tag("attack", ENEMIES[enemy_id]["ac"], sight=True)

label battle_menu:
    call screen battle_commands
    $ cmd = _return

    # 指令窗（screens/battle.rpy 的 battle_commands）返回玩家点了什么, 这里按返回值分发。
    # 能不能点（行动点够不够等）已经写在按钮的 sensitive 里, 这里不用再判断。
    # 执行完不跳转的, 往下走进敌人回合（一回合只做一件事, 剩下的行动点留给应对）
    if cmd == "attack":
        $ ap -= 1
        call battle_attack

    # 以下照“攻击”的写法补齐（Claude）, 每段照搬原来 menu 选项下面的代码
    elif cmd == "strong":
        $ ap -= 2
        call battle_attack(strong=True)

    # 防御：这回合 AC 再加武器的 guard（长剑配盾 +2, 巨剑 +3）；盾牌本身的 +1 已经算在 player_ac() 里
    # 熟练手上的武器才能防御（作者已定）
    elif cmd == "guard":
        $ ap -= 1
        $ guard_up = True
        $ enemy_pronoun = ENEMIES[enemy_id].get("pronoun", "它")
        if equipped.get("offhand"):
            "你压低重心，举盾盯住[enemy_pronoun]的动作。"
        else:
            "你压低重心，横起武器盯住[enemy_pronoun]的动作。"

    # 光芒状态下, 防御变成光芒之盾：这回合 AC +5, 回复 2d4 生命, 黑暗斩打不穿
    elif cmd == "shield":
        $ ap -= 1
        $ shield_up = True
        $ hp = min(hp + roll_damage((2, 4, 0)), HP_MAX)
        $ play_sfx("heal.mp3")
        "你抬起手，吊坠的光在你身前展开，包裹了你的周身。暖意顺着光芒流遍全身。"

    elif cmd == "wait":
        # 这回合没用上应对, 下回合多 1 点；battle_react 用掉应对时会清零
        $ ap_carry = 1
        "你站定身体，等待时机。"

    # 施法大类：咏唱不结束回合, 回到指令窗；初光、瞬发初光放了就结束这回合
    elif cmd == "chant":
        call battle_chant
        jump battle_menu
    elif cmd == "dawn":
        call battle_dawn
    elif cmd == "dawn_quick":
        call battle_dawn_quick

    elif cmd == "talk":
        call battle_talk
        # 话题可以直接结束冲突, 比如念出祷文
        if _return == "pacified":
            $ battle_result = "pacified"
            jump battle_end
        # 你可能在说话时挨打倒下（答错史东的自问）, 交给 battle_after_player 判定
        if enemy_hp <= 0 or hp <= 0:
            jump battle_after_player
        if ap >= 1:
            jump battle_menu

    # 唱歌：和交谈一样花 1 点、不结束回合；“算了”会退回那 1 点
    elif cmd == "sing":
        call battle_sing
        if enemy_hp <= 0 or hp <= 0:
            jump battle_after_player
        if ap >= 1:
            jump battle_menu

    elif cmd == "look":
        nvl clear
        $ enemy_name = ENEMIES[enemy_id]["name"]
        "[enemy_name]"
        if ENEMIES[enemy_id].get("arm_block"):
            if enemy_block_down == 0:
                "它的手臂抬在身前，普通攻击很可能被挡开。"
            else:
                "它的手臂还垂着，防备露出了空隙。"
        "[intent_text]"
        jump battle_menu

    # 被恐惧之容吓住时腿软, 逃不掉（按钮的 sensitive 是 not player_feared）
    elif cmd == "flee":
        "该使用必胜法了，伊斯平！"
        # 史东守誓时不追；侵蚀时追上来砍一剑, 被砍倒就算输
        if enemy_stance == "oath":
            "“去吧。”他没有追。"
        elif enemy_stance == "corrupt":
            $ play_sfx("greatsword_slash.mp3")
            "他追了上来，巨剑擦着你的后背划过。"
            $ hp -= roll_damage((1, 8, 4))
            if hp <= 0:
                jump player_down
            "你受伤了。"
        $ battle_result = "flee"
        jump battle_end

# ---------- 你的行动做完：先看分没分出胜负, 再轮到下一个 ----------
label battle_after_player:
    # 恐惧之容只管你接下来那一个回合, 你动完就过去了（原来放在敌人回合开头；先攻每轮重排以后要放在这里）
    $ player_feared = False
    if enemy_hp <= 0:
        # 敌人表里写了 defeat_text 就用它（母野猪是逃走, 不是被打散）
        $ defeat_text = ENEMIES[enemy_id].get("defeat_text", "它被击倒了，邪恶的气息逐渐消散。")
        "[defeat_text]"
        $ battle_result = "win"
        jump battle_end
    # 你在自己的回合里倒下了（比如被还击打到 0）
    if hp <= 0:
        jump player_down

# 这一个人的回合结束：轮到 turn_order 里的下一个
label battle_turn_done:
    $ turn_index += 1
    jump battle_next_turn

# ---------- 敌人的回合 ----------
label battle_enemy_phase:
    if enemy_hp <= 0:
        # 敌人表里写了 defeat_text 就用它（母野猪是逃走, 不是被打散）
        $ defeat_text = ENEMIES[enemy_id].get("defeat_text", "它被击倒了，邪恶的气息逐渐消散。")
        "[defeat_text]"
        $ battle_result = "win"
        jump battle_end
    # 你在自己的回合里倒下了（比如被还击打到 0）
    if hp <= 0:
        jump player_down
    if enemy_stunned:
        $ enemy_stunned = False
        "它撞空后还没稳住身形，这回合没有动作。"
        jump battle_turn_done
    if enemy_skip:
        $ enemy_skip = False
        # 敌人表里写了 pronoun 就用它（贝克林是“她”）, 没写是“它”
        $ enemy_pronoun = ENEMIES[enemy_id].get("pronoun", "它")
        "[enemy_pronoun]还没站稳，这回合还不能行动。"
        "抓住机会，伊斯平。"
        jump battle_turn_done
    if enemy_hesitant:
        $ enemy_hesitant = False
        $ enemy_pronoun = ENEMIES[enemy_id].get("pronoun", "它")
        "[enemy_pronoun]迟疑着，这回合并没有出手。"
        jump battle_turn_done
    if enemy_dazed:
        $ enemy_dazed = False
        "圣言还在神殿里回响。他踉跄着退了一步，这回合没有出手。"
        jump battle_turn_done

    # 这一招不攻击（史东的驱赶、恐惧之容、动摇时）：预兆在回合开头已经说过了, 直接进下一回合
    $ intent = current_intents()[enemy_intent]
    if not intent.get("attack", True):
        # 恐惧之容：你过一次感知（洞悉）检定, 没过的话下回合检定劣势、不能逃跑
        # 举着光芒之盾时不受影响：光把寒意挡在了外面
        if intent.get("effect") == "fear" and shield_up:
            "那股寒意撞上光芒之盾，散开了。你的手没有再发抖。"
        elif intent.get("effect") == "fear":
            call do_check("insight", 12, can_reroll=False, partial=False)
            if _return["result"] == "success":
                "你咬紧牙关，把那股寒意压了下去。"
            else:
                $ player_feared = True
                "寒意攫住了你，你的腿在发软。"
        jump battle_turn_done

    # 这一招打几下（横扫两下）, 每一下都在 enemy_strike 里。打到你倒下就不再打
    $ hits_left = intent.get("hits", 1)
    while hits_left > 0 and hp > 0:
        call enemy_strike
        $ hits_left -= 1
    # 劣势（防御、咏唱）管的是这一整招, 几下都打完再清
    $ enemy_disadv = False
    if hp <= 0:
        jump player_down
    jump battle_turn_done

# 敌人的一下攻击：掷骰 → 命中就问你怎么应对 → 扣血；没中就说落空。
# 被 battle_enemy_phase 用 call 调用, 所以这里不能 jump 走（返回地址会悬空）, 一律 return；
# 你倒下了由外面判断。读：intent（这一招的数据）、hits_left（还剩几下）
label enemy_strike:
    # 不是第一下：过渡一句, 玩家才知道这是第二下
    if hits_left < intent.get("hits", 1):
        $ again_text = pick(intent.get("again_text", "又一下攻击来了！"))
        "[again_text]"

    # 敌人掷骰不走 do_check, 那是玩家的检定流程
    $ enemy_roll = renpy.random.randint(1, 20)
    # 劣势：掷两次取小（这一招的每一下都劣势, 打完整招才清, 见 battle_enemy_phase）
    if enemy_disadv:
        $ enemy_roll = min(enemy_roll, renpy.random.randint(1, 20))
    # 恶毒语调：下一次攻击 -1d4
    if enemy_mocked:
        $ enemy_roll -= renpy.random.randint(1, 4)
        $ enemy_mocked = False
    $ enemy_roll += ENEMIES[enemy_id]["attack"] + intent.get("attack_bonus", 0)

    $ attack_text = pick(intent["attack_text"])
    $ hit_text = pick(intent["hit_text"])
    $ miss_text = pick(intent["miss_text"])

    # 出手的那一句不管中没中都先说：不然落空时只有一句“你躲开了”, 读起来像是接着上一件事
    "[attack_text]"

    # 黑暗斩撞上光芒之盾：打不穿
    if intent.get("effect") == "lethal" and shield_up:
        $ shield_text = pick(intent.get("shield_text", "光芒之盾挡住了这一击。"))
        $ play_sfx("shield_block.mp3")
        "[shield_text]"
        "“……主的盾？”"
        return

    if enemy_roll >= player_ac() + (5 if shield_up else 0) + (guard_bonus() if guard_up else 0):
        # 这一招自己有伤害骰就用它, 没有就用敌人的
        $ enemy_damage = roll_damage(intent.get("damage", ENEMIES[enemy_id]["damage"]))
        # 额外伤害骰（残骨的冲撞）, 没写就是 0
        $ extra_damage = intent.get("extra_damage", 0)
        if extra_damage > 0:
            $ enemy_damage += renpy.random.randint(1, extra_damage)
        $ effect = intent.get("effect")
        # 推撞不造成伤害：先记成 1, 只用来看你有没有躲开（格挡减半也会变成 0）
        if effect == "shove":
            $ enemy_damage = 1
        if ap >= 1:
            call battle_react(enemy_damage)
            $ enemy_damage = _return

        # 推撞：没躲开就被推得踉跄, 下回合没有行动点（ap_carry -2 抵掉每回合的 2 点）
        if effect == "shove":
            if enemy_damage > 0:
                $ play_sfx(intent.get("hit_sfx"))
                "[hit_text]"
                $ ap_carry = -2
            else:
                $ play_sfx(intent.get("miss_sfx"))
                "[miss_text]"
            return

        # 黑暗斩：没躲开就一击倒下（光芒之盾在上面已经挡掉了）
        if effect == "lethal" and enemy_damage > 0:
            $ enemy_damage = hp

        if enemy_damage > 0:
            $ hp -= enemy_damage
            $ play_sfx(intent.get("hit_sfx"))
            "[hit_text]"
            "你受伤了。"
            $ hurt_voice = pick(BATTLE_TEXTS["hurt_voice"])
            "[hurt_voice]"
    else:
        $ play_sfx(intent.get("miss_sfx"))
        "[miss_text]"
    return

# 游戏结束：在关键战斗里倒下。没有败北分支, 玩家从主菜单读档（战斗前都自动存过档）
label game_over:
    # BGM 在倒下时已经暂停了（player_down）, 这里彻底停掉, 回主菜单时不会带着暂停状态
    $ renpy.music.stop(channel="music")
    $ renpy.music.set_pause(False, channel="music")
    nvl clear
    "你倒在了冰冷的石板上。"
    "（你的使命提前结束了。可以从主菜单读取存档，“自动”页里有战斗前的存档。）"
    $ renpy.full_restart()

# 战斗结束：激励语调给的灵感只在这场战斗里有效, 没用掉的收回
label battle_end:
    # 战斗结束：翻页, 后面的剧情（比如战后的吐槽）从新的一页开始
    nvl clear
    hide screen battle_scene
    $ narrator = field_narrator
    $ in_battle = False
    $ turn_order = []
    $ dawn_pending = False
    $ dawn_pending_chanted = False
    $ dawn_chanted = False
    if battle_temp_insp > 0:
        $ inspiration = max(inspiration - battle_temp_insp, 0)
        $ battle_temp_insp = 0
    return battle_result

label battle_attack(strong = False):
    # 上去砍动摇中的史东：他脱离动摇, 回到之前的战意
    if enemy_stance == "waver":
        "你的剑落下的那一刻，他眼里的迟疑消失了。黑暗再度席卷。"
        call stance_change(enemy_prev_stance)
    # 出手、打中、落空的描写都从敌人的 player_texts 里抽（强力攻击用 strong 那一套）；没写就不说
    $ swing_text = player_text("strong" if strong else "attack")
    if swing_text:
        "[swing_text]"
    call do_check("attack", ENEMIES[enemy_id]["ac"], partial=False, sight=True)
    $ check = _return
    if check["result"] == "success":
        $ damage = roll_damage(player_damage(), crit=check["natural"] == 20)
        # 残骨抬臂挡下普通攻击：说挡下的那句, 不说打中的那句
        if not strong and enemy_block_down == 0 and ENEMIES[enemy_id].get("arm_block"):
            $ damage //= 2
            $ enemy_block_down = 2
            $ result_text = player_text("block") or "它挡下了大半力道。"
        else:
            $ result_text = player_text("strong_hit" if strong else "hit")
        $ play_sfx("sword_slash.mp3")
        if result_text:
            "[result_text]"
        $ old_stage = enemy_stage()
        $ enemy_hp -= damage
        $ new_stage = enemy_stage()
        if new_stage != old_stage and enemy_hp > 0 and ENEMIES[enemy_id].get("show_stages", True):
            $ enemy_pronoun = ENEMIES[enemy_id].get("pronoun", "它")
            "[enemy_pronoun]现在看起来：[new_stage]"
    else:
        $ result_text = player_text("strong_miss" if strong else "miss")
        $ play_sfx("sword_swing.mp3")
        if result_text:
            "[result_text]"
        # 没打中：看敌人有没有反应（史东守誓时会还击）
        call enemy_react("player_miss")
        # 那个声音的提醒（敌人表的 miss_hints, 不分战意）
        $ miss_hint = next_miss_hint()
        if miss_hint:
            "[miss_hint]"
    return

# 施法小菜单。初光：普通 1 点, 下回合开头（敌人打完以后）才生效；瞬发 2 点, 当场生效。都花 1 个环位。
# 这回合咏唱过, 光已经缠在剑上了, 所以聚集的描述换一句。
# 返回 True：放了；False：“算了”, 没花行动点。
# ---------- 施法：指令窗的“施法”大类 → 咏唱 / 神术（初光、瞬发初光）（作者已定 2026-11-21：施法单独一个大类, 学会法术才出现）----------
# 能不能点写在按钮的 sensitive 里（screens/battle.rpy）。返回 True：这回合结束；False：回到指令窗接着选
# 咏唱（施法 → 咏唱）：念出初光的咒文, 这回合放的初光增强（伤害骰变大）, 敌人下一次攻击劣势。不结束回合, 接着可以放初光
# 从随身物品的法术书里选一段来念；合上就退回行动点。现在只有初光一段
label battle_chant:
    $ ap -= 1
    call screen belongings(pick=True, only="spells")
    $ picked = _return
    if not isinstance(picked, str):
        $ ap += 1
        return False
    $ chant_text = SPELLS[picked]["text"]
    "你低声念道："
    "[chant_text]"
    "吊坠在你胸口微微发烫。光从里面渗了出来，缠绕在了你的剑身之上。"
    # 第一次在守誓的史东面前引导光芒：亵渎, 切到侵蚀。刚被激怒的他不会被这一次咏唱震住
    $ chant_desecrated = enemy_stance == "oath"
    if chant_desecrated:
        call stance_change("corrupt")
    # 咏唱驱散恐惧之容
    if player_feared:
        $ player_feared = False
        "你心里的寒意随着咏唱散去了。"
    # 侵蚀的史东：圣言把黑暗逼退, 他这回合眩晕不出手。震住以后隔一回合才能再震
    if enemy_stance == "corrupt" and not chant_desecrated:
        if enemy_daze_cooldown == 0:
            $ enemy_dazed = True
            $ enemy_daze_cooldown = 2
            "圣言落下，他身上的黑暗退缩了一下。"
        else:
            "黑暗翻涌得更厉害了，圣言没能震住他。"
    $ dawn_chanted = True
    # 光晃了它的眼：它的下一次攻击劣势
    $ enemy_disadv = True
    return False

# 初光：光先聚在剑尖, 下回合开头才放出去（battle_player_turn 里的 dawn_pending）
label battle_dawn:
    $ ap -= 1
    $ spell_slots -= 1
    $ dawn_pending = True
    # 这回合咏唱过的话, 增强跟着这一发留到下回合
    $ dawn_pending_chanted = dawn_chanted
    if dawn_chanted:
        "缠在剑身上的光一点一点向前爬去，凝聚在了剑尖之上。"
    else:
        "光在你的吊坠中一点一点聚集了起来，顺着你持剑的手臂，凝聚在了剑尖之上。"
    # 第一次在守誓的史东面前引导光芒：亵渎, 切到侵蚀
    if enemy_stance == "oath":
        call stance_change("corrupt")
    return True

# 瞬发初光：多花 1 点, 当场放出去
label battle_dawn_quick:
    $ ap -= 2
    $ spell_slots -= 1
    if dawn_chanted:
        "剑身上的光芒骤然收拢。"
    else:
        "光芒极速聚集。"
    # 第一次在守誓的史东面前引导光芒：亵渎, 切到侵蚀（先切, 光再打中他时才会反扑）
    if enemy_stance == "oath":
        call stance_change("corrupt")
    call cast_dawn(dawn_chanted)
    $ dawn_chanted = False
    return True

# 初光结算。chanted：这一发有没有咏唱增强。
# 亡灵必中；其他敌人 d20 + 魅力调整值, 对比 AC（D&D 的法术攻击）, 天然 20 伤害骰翻倍。
label cast_dawn(chanted=False):
    $ spell = SPELLS["dawn"]
    # 动摇中的史东很脆弱：一发初光就能打倒他（击倒结局）
    $ dawn_was_waver = enemy_stance == "waver"
    $ undead = ENEMIES[enemy_id].get("undead", False)
    "如矢般射出！"
    $ crit = False
    if not undead:
        $ spell_natural = renpy.random.randint(1, 20)
        $ crit = spell_natural == 20
        if spell_natural + ability_mod("Cha") < ENEMIES[enemy_id]["ac"] and not crit:
            "你的光擦着它过去了。"
            "可惜！下次瞄准点，伊斯平。"
            return
    $ damage = roll_damage(spell["chant_damage"] if chanted else spell["damage"], crit=crit)
    if undead:
        $ damage += roll_damage(spell["chant_undead_damage"] if chanted else spell["undead_damage"], crit=crit)
    # 光芒状态：这里是主的殿堂, 初光额外 +1d6
    if light_state:
        $ damage += roll_damage((1, 6, 0))
    if dawn_was_waver:
        $ damage = enemy_hp
    # 侵蚀中的史东：没咏唱过的初光被他身上的黑暗吞掉, 不造成伤害（他还是会被激怒, 照样反扑）
    if not chanted and enemy_stance in ENEMIES[enemy_id].get("dawn_absorb_stances", []):
        $ absorb_text = pick(ENEMIES[enemy_id]["dawn_absorb_text"])
        "[absorb_text]"
        if enemy_hp > 0:
            call enemy_react("dawn_hit")
        return
    # 咏唱过的初光打有战意的敌人（史东）是用来把他打入动摇的, 不能直接打死他：至少留 1 点生命
    if chanted and enemy_stance in ("oath", "corrupt"):
        $ damage = min(damage, enemy_hp - 1)
    $ old_stage = enemy_stage()
    $ enemy_hp -= damage
    $ play_sfx("holy.mp3")
    "聚合的光芒落在它身上，炸出一片炽白的火焰。"
    # 打中了、还没倒下：
    #   咏唱过的那一发打中有战意的敌人（史东）, 把他打入动摇；
    #   否则看敌人有没有反应（史东侵蚀时反扑, 下回合必定黑暗斩）
    if enemy_hp > 0:
        # 咏唱过的初光：他已经被打到 waver_below 以下才会动摇；还没到, 就只是被灼伤、被激怒（反扑）
        if chanted and enemy_stance in ("oath", "corrupt") and enemy_hp < ENEMIES[enemy_id].get("waver_below", enemy_hp + 1):
            call stance_change("waver")
        else:
            call enemy_react("dawn_hit")
    $ new_stage = enemy_stage()
    if new_stage != old_stage and enemy_hp > 0 and ENEMIES[enemy_id].get("show_stages", True):
        $ enemy_pronoun = ENEMIES[enemy_id].get("pronoun", "它")
        "[enemy_pronoun]现在看起来：[new_stage]"
    return

label battle_react(damage):
    $ react_dc = 10 + ENEMIES[enemy_id]["attack"]

    # 第一次能应对时的提示（只出现一次）。文字作者已定（2026-11-21）
    if "hint.battle.react" not in visited:
        $ visited.add("hint.battle.react")
        "{size=-6}{color=#9a8f7e}（被打中时，可以花费行动点应对：格挡让伤害减半，闪避能使攻击无效。）{/color}{/size}"
    # 选应对的时候, 被打的人的卡片闪红（screens/battle.rpy 的 react_blink）；选完就停
    $ react_target = "ispin"
    # 选应对时浮窗留着敌人出手的那一句（enemy_strike 的 attack_text）：call screen 时说话框会收起来,
    # 不手动显示的话, 玩家看不到自己在应对什么（2026-11-21 试玩发现）
    # 先关掉“空白说话框”（_window）：节庆和洞口开过 window show, 不在说话时 Ren'Py 会自动摆一个空的 battle_say,
    # 把这里手动显示的那个顶掉, 浮窗就成了空框（试玩发现）。选完再恢复原样
    $ react_window = _window
    $ _window = False
    show screen battle_say(None, attack_text)
    call screen battle_commands(mode="react")
    $ cmd = _return
    hide screen battle_say
    $ _window = react_window
    $ react_target = None

    # 应对窗（battle_commands 的 react 模式）返回 block / dodge / none, 按返回值分发（Claude 照 battle_menu 的写法补）
    if cmd == "block":
        $ ap -= 1
        $ ap_carry = 0
        call do_check("athletics", react_dc, can_reroll=False, partial=False, sight=True)
        $ check = _return
        if check["result"] == "success":
            $ damage //= 2
            $ play_sfx("shield_block.mp3")
            $ react_text = pick(BATTLE_TEXTS["block_ok"])
        else:
            $ react_text = pick(BATTLE_TEXTS["block_fail"])
        "[react_text]"

    elif cmd == "dodge":
        $ ap -= 1
        $ ap_carry = 0
        call do_check("acrobatics", react_dc, can_reroll=False, partial=False, sight=True)
        $ check = _return
        if check["result"] == "success":
            $ damage = 0
            # 闪开了：放这一招落空的声音（巨剑挥空）。intent 是 enemy_strike 里正在打的那一招
            $ play_sfx(intent.get("miss_sfx"))
            if enemy_intent == "charge":
                $ enemy_stunned = True
            $ react_text = pick(BATTLE_TEXTS["dodge_ok"])
        else:
            $ react_text = pick(BATTLE_TEXTS["dodge_fail"])
        "[react_text]"

    # "none"：不应对, 什么都不做

    return damage

# 说话：花 1 点行动点, 不结束回合。可以交谈（敌人的话题）、唱歌语, 学会初光后还能咏唱；“算了”退回行动点
label battle_talk:
    # 交谈：花 1 点, 不结束回合。各敌人的话题在敌人表的 talk_label 里（残骨的【笔记】也在那里）；话题里“算了”会退回这 1 点
    # （第 6 步照规格拆开：原来这里还有一层菜单“交谈 / 歌语 / 咏唱”, 唱歌挪到指令窗的“唱歌”, 咏唱挪到施法）
    $ ap -= 1
    call expression ENEMIES[enemy_id]["talk_label"]
    # 不写 _return 的话, 这里的 return 会把话题的结果清成 None
    return _return

# 唱歌：花 1 点, 不结束回合；语调菜单（battle_song）里“算了”会退回这 1 点
label battle_sing:
    $ ap -= 1
    call battle_song
    return _return

# 歌语。都不是魔法, 只是普通人也做得到的本事（规格 02-systems 第 15 节）。
# 恶毒语调：打击士气, 不用豁免, 它的下一次攻击 -1d4；亡灵没有士气可打, 无效。
# 激励语调：只在灵感为 0 时能唱。灵感 +1, 只在这场战斗里有效, 战斗结束时没用掉的收回（battle_end）。
# 文字作者已润色 2026-11-21。
label battle_song:
    menu (keep_page=True):
        "来一段？"

        "恶毒语调":
            "你扯着嗓子唱了一段难听得要死的小调，句句都往它的痛处戳。"
            if ENEMIES[enemy_id].get("undead", False):
                "它空洞的眼窝对着你，一动不动。“伊斯平，你看他听得懂吗？”"
            else:
                $ enemy_mocked = True
                "它的气势明显弱了几分。"

        # 灵感进了山洞才有（2026-12-07）, 之前的切磋、野猪没有这一项
        "激励语调" if insp_shown and inspiration == 0:
            $ inspiration += 1
            $ battle_temp_insp += 1
            "你给自己哼了两句打气的调子，脑子一下清醒了不少。"

        # 不唱了：退回“说话”花掉的行动点
        "算了":
            $ ap += 1

    return None

# 母野猪：听不懂人话（作者看过）
label sow_talk:
    "你冲它喊了两句。它只是喷了喷鼻子。"
    return None

label bones_talk:
    menu (keep_page=True):
        "注意你的言辞，伊斯平。"

        "闲聊":
            "喂喂喂，听得见吗？"
            "你tm是某个法师的奇怪造物？"
            "它空洞的眼眶没有任何反应。"

        "{color=#e8c170}【笔记】{/color}从笔记里挑一件说":
            "你灵光一现，感觉笔记本中或许有点有用的。"
            call screen belongings(pick=True, tab="notes")
            $ picked = _return

            # 合上笔记什么也没说, 退回行动点
            if not isinstance(picked, str):
                "其实根本没有灵光罢，伊斯平。"
                $ ap += 1
            elif picked == "prayer_first" or picked == "prayer_lightbearer":

                nvl clear
                "你翻到抄下的那段文字，一字一句地念了出来。"
                "[PRAYER_1]"
                "你用极快的语速说完了这一切，真恨自己没有第二张嘴！"
                # 规格：知道祷文和这里的来历, 才能让它跪回原地
                if has_clue("pilgrim_shrine"):

                    "它停住了，全身骨架微微颤抖。它慢慢跪回原处，黑色的雾气从骨缝里散去。"
                    "呼，好险好险。"
                    return "pacified"

                "它的骨手微微颤抖，又重新抬了起来。"
            # 侧殿里祭司的遗言：念给它听, 它就跪回去
            elif picked == "priest_booklet":
                nvl clear
                "你翻开那本册子，把最后一页一字一句地念给它听。"
                "它停住了，全身骨架微微颤抖。它慢慢跪回原处，黑色的雾气从骨缝里散去。"
                "呼，好险好险。"
                return "pacified"
            elif picked == "pilgrim_shrine":
                "这里过去有很多人来过，对罢。"
                "他们应该做了很多事情，石头都磨平了！"
                # 每场只生效一次, 不然每回合花 1 点就能让它一直不出手
                if "shrine" in talk_used:
                    "它这次没有对你的话语作出任何反应。"
                else:
                    $ talk_used.add("shrine")
                    $ enemy_hesitant = True
                    "它的动作慢了下来。"
            else:

                "你随意念叨了几句笔记上的内容。它没有任何反应。"
                "伊斯平，你真的以为随便乱选就有用？"

        # 不说了：退回“说话”花掉的行动点
        "算了":
            $ ap += 1

    return

# 敌人的反应：玩家做了某件事（event）, 敌人插一段动作。像玩家的“应对”反过来。
# 数据在敌人表的 reactions 里, 按战意分组：reactions[战意][事件名]。没有这个反应就什么也不做。
# 用法：call enemy_react("player_miss")
# 现在会做：text 说一句话；damage 掷伤害扣你的生命；force_intent 指定他下一回合的招式（反扑）。
# 你被打到 0 不在这里处理：调用它的地方之后都会走到敌人回合, 那里开头会判定你倒下。
label enemy_react(event):
    # 一层层往下取, 每层都用 .get(键, 默认值)：缺了哪一层就得到默认值, 不会报错。
    #   残骨没有 reactions → {}；史东侵蚀时没有 "player_miss" → None
    $ reaction = ENEMIES[enemy_id].get("reactions", {}).get(enemy_stance, {}).get(event)
    if reaction is None:
        return

    $ play_sfx(reaction.get("sfx"))
    if "text" in reaction:
        $ reaction_text = pick(reaction["text"])
        "[reaction_text]"
    if "damage" in reaction:
        $ hp -= roll_damage(reaction["damage"])
        "你受伤了。"
    if "force_intent" in reaction:
        $ enemy_forced_intent = reaction["force_intent"]
    return

# 切换敌人的战意, 切的时候把变化演出来。现在只有史东用（守誓 → 侵蚀：亵渎）。
# 用法：call stance_change("corrupt")。已经是这个战意就什么都不做。
# 调用的地方：施法选了初光 / 瞬发初光、说话里选了咏唱（都只在守誓时才切）。以后吊坠复活也会调用。
label stance_change(new):
    if enemy_stance == new:
        return
    # 进入动摇时记下之前的战意, 被你砍了以后回到它
    if new == "waver":
        $ enemy_prev_stance = enemy_stance
    $ enemy_stance = new
    # 换 BGM：进出动摇时换（battle_music）。同一首在放就不动
    $ stance_track = battle_music()
    if stance_track:
        $ play_music(stance_track)

    # 第一次进入侵蚀才演亵渎；从动摇被砍回侵蚀, 只说一句
    if new == "corrupt" and "desecrated" in talk_used:
        "黑暗重新从他的甲缝里涌了上来。"
    elif new == "corrupt":
        $ talk_used.add("desecrated")
        # 被吊坠复活时才第一次亵渎：吊坠已经亮了, 开头换一句
        if revive_used:
            "你站了起来。胸口的吊坠亮得刺眼，整座神殿都被照得通明。"
        else:
            "你一引导光芒，胸口的吊坠就猛地亮了起来，整座神殿都被照得通明。"
        "他的动作停住了。“……主的光？”"
        "他缓缓转过身去，他的残破身躯开始颤抖，黑暗从他的甲缝中涌了出来。一只手握住了插入地下的巨剑。"
        "“吾祈求数十年，主未曾回应。汝却佩着主的光，大摇大摆走进主的殿堂。”"
        "“……亵渎！”"
        "紫黑色的黑暗将他包裹，整个身躯都若隐若现。他转过身来，你看到他眼中的火焰也变成了紫色，并熊熊燃烧了起来。那把巨剑被黑暗洗刷而过，锋利如新。"
        "他单持巨剑，缓步向你走来，锋利的剑刃在地面划出深深的剑痕。"
        "“你会死，而你的鲜血会装裱主的圣殿。”"
        # 亵渎时神殿还没有回应你（光芒状态要等到吊坠复活, player_down）
        if "dawn" in known_spells:
            "伊斯平，这里或许需要一发最强大的攻击。"
        else:
            "你现在没有手段可以对付他，快跑罢，伊斯平。"

    # 从动摇被砍回守誓
    if new == "oath":
        "他重新站直了身子，握紧了手甲。"

    if new == "waver":
        "他的剑尖垂了下来，在发抖。"
        "选择的时候到了，伊斯平。"

    # 进入动摇：“交谈”出现了, 左上角提示一下（这场里第二次出现时换个说法）
    if new == "waver":
        if "talk_shown" in talk_used:
            $ renpy.notify("“交谈”重新出现了")
        else:
            $ talk_used.add("talk_shown")
            $ renpy.notify("现在可以进行“交谈”了")

    # 这回合的招式是按旧战意抽的, 新战意的招式表里没有它, 不重抽到敌人回合会报错。
    # 重抽一招, 把新的预兆再说一遍, 玩家才知道他接下来要做什么
    # 回合开头还没抽过（enemy_intent 是 None）就不用重抽, 回合开头自己会抽
    if enemy_intent is not None:
        $ enemy_intent = next_intent()
        $ intent_text = intent_display()
        "[intent_text]"
    return

# 光芒状态：神殿回应了吊坠。只在吊坠复活时发生一次（player_down）。亵渎时不给：先被逼到绝境, 倒下, 再在光里站起来
label light_state_on:
    if light_state:
        return
    $ light_state = True
    $ spell_slots = SPELL_SLOTS_MAX
    $ play_sfx("holy.mp3")
    # 星空里的巨龙刚刚在回忆里看过, 这里不再“仿佛看到”一次
    "吊坠的光和祭坛上断了翅膀的神像连在了一起。神像亮了起来，光像水一样漫过整座神殿的地面，一直漫到你的脚下。"
    $ renpy.notify("“防御”变成了“光芒之盾”")
    return

# 你倒下了。三处倒下都跳到这里（逃跑被追砍、敌人回合开头发现你倒下、敌人回合里被打倒）。
# 这场允许复活（battle 的 revive 参数）、还没用过：吊坠把你救回来, 进光芒状态、他切到侵蚀。否则就输了。
label player_down:
    # 切磋：输了只是被撂倒, 不是倒下（不放倒下的音乐、不复活）。打完由切磋那段把生命恢复原样
    if ENEMIES[enemy_id].get("spar"):
        $ down_text = ENEMIES[enemy_id]["down_text"]
        "[down_text]"
        $ battle_result = "lose"
        jump battle_end
    # BGM 暂停（不是停止）, 复活后从停下的地方接着放；倒下的音乐放在 sound 声道上, 心跳一响就把它顶掉
    $ renpy.music.set_pause(True, channel="music")
    $ renpy.sound.play(MUSIC_GAME_OVER)
    "你眼前一黑，倒了下去。"
    if battle_revive and not revive_used:
        $ revive_used = True
        nvl clear
        # 心跳：一下、两下、三下。同一条 sound 声道, 新的一放旧的就停；<silence 秒数> 是两下之间的空隙
        $ renpy.sound.play(SFX_HEARTBEAT)
        "咚。"
        $ renpy.sound.play([SFX_HEARTBEAT, "<silence 0.6>", SFX_HEARTBEAT])
        "咚……咚。"
        $ renpy.sound.play([SFX_HEARTBEAT, "<silence 0.25>", SFX_HEARTBEAT, "<silence 0.25>", SFX_HEARTBEAT])
        "咚，咚，咚。"
        # 回忆里什么声音都没有
        $ renpy.sound.stop()
        "是你自己的心跳。"
        "很远的地方，有人在说话。是小时候，那个老头的声音。"
        # 诗人的回忆只给一句碎片（作者已定）；送吊坠那一幕留到第八章的梦（08-world「梦到诗人」）
        "“伊斯平，你喜欢今天的故事？”"
        "你的胸口有些发烫。一股暖流从胸口流向全身，疼痛一点一点退去了。"
        "黑暗里，你看见了遥远的星空。深邃的星海中，一颗星亮了起来。一颗，又一颗。星光挪移着，连成了一个星座。"
        "巨龙。有翼，展翅的巨龙。"
        "洞口石碑上的光芒，石壁上的有翼者，祭坛上断了翅膀的神像。但你已经无暇再继续想了。"
        # 睁开眼：换成逆转曲（敌人表的 light_music）；没有的话 BGM 从刚才停下的地方接着放
        $ revive_track = ENEMIES[enemy_id].get("light_music")
        if revive_track:
            $ play_music(revive_track, fade=1.0)
        else:
            $ renpy.music.set_pause(False, channel="music")
        "你睁开眼睛，握紧了胸口的吊坠。"
        $ hp = HP_MAX // 2
        call light_state_on
        # 已经亵渎过（在侵蚀或动摇时倒下）：他看着你在光里站起来, 无能狂怒。
        # 还在守誓时倒下的话, 下面 stance_change 里的亵渎会演他的反应, 这里不重复
        if "desecrated" in talk_used:
            "“是……是主的光？汝这亵渎之徒，竟敢窃用主的力量！”"
        call stance_change("corrupt")
        # 接着这一轮往下走（先攻每轮重排以后, 跳回轮开头会让这一轮还没动的人白白少一回合）
        jump battle_turn_done
    $ battle_result = "lose"
    jump battle_end
