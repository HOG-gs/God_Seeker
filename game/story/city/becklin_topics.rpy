# 贝克林的话题回应：从笔记里挑一件讲给她听时跳到这里（talk_notes 查话题表 TOPICS 后 call 过来）。
# 每个回应的第一句是伊斯平开口；几条线索可能共用一个回应, 台词要对得上每一条。讲完 return, 回到 talk_notes。
# 台词以 Claude Docs「第二章：酒馆重逢」E 段为准。标了“待润色”的是 Claude 补的, 文档里没有。

# 先行者 / 那个人的死
label becklin_on_forerunner:
    # 待润色：按挑的是哪一条换开场白
    if topic_picked == "hall_deduction":
        "“那个外乡人死了，”你说，“就死在山洞的外厅里。”"
    else:
        "“外厅里躺着一个人，”你说，“就是那个外乡人。”"
    "她安静了一会儿。“他问路的时候，我还给他指了方向。他当时非常开心来着”"
    "过了一会儿，她又说：“他当时感谢我的时候，管我叫‘同路人’。但我过去也没见过他，又哪来什么同路？”"
    $ add_note("forerunner", "becklin")
    return

# 祷文：任一段
label becklin_on_prayer:
    # 待润色：按挑的是哪一段换开场白
    if topic_picked == "prayer_second":
        "“外厅的石壁上也刻着字，”你说，“念出来……跟我那首歌对得上。”"
    elif topic_picked == "prayer_third":
        "“封印门顶上刻着一行字，”你说，“念出来……跟我那首歌对得上。”"
    else:
        "“洞口的石壁上刻着字，”你说，“念出来……跟我那首歌对得上。”"
    "“你小时候老唱的那首？我听了几百遍。”她跟着哼了两句，又停住，“……真的一样？”"
    return

# 王冠骑士史东
label becklin_on_stone:
    "“我在最里面见到了一个骑士。”"
    "她眼睛一下亮了：“真的骑士？什么样的？”"
    # 安息结局和击倒结局讲法不同（inner.rpy 记的 inner.end.rest / inner.end.down）。待润色：
    if "inner.end.rest" in visited:
        "你讲了他怎么放下剑，对着你胸口的光跪下来，又怎么把剑交到你手里，自己走回石棺躺下。"
        "她听完好一会儿没出声，眼睛瞟向你背后那个长长的布包。“……就是这个？”"
    elif "inner.end.down" in visited:
        "你讲了那一场打斗，讲他怎么单膝跪地，盔甲一件件散落，里面是空的。"
        "“你打赢了一个骑士？”她上下打量你，“……空的那种也算。”"
    return

# 王冠纹章 / 王冠金戒指
label becklin_on_crest:
    # 待润色：
    if topic_picked == "crown_ring":
        "你把那枚刻着王冠的金戒指放在桌上：“墓里拿出来的，跟那里刻的纹章一样。”"
    else:
        "“墓里到处刻着同一个纹章，”你说，“一顶王冠。”"
    "她想了想：“我在街上见过几个骑士，盾上画的都不是王冠。不过我也就见过那几个而已。”"
    $ add_note("crown_order", "becklin")
    return

# 墓志铭
label becklin_on_oath:
    "“墓上刻着一句话：荣耀即是吾命。”"
    # 待润色（她不懂骑士的格言, 只是在竞技场门口的旗子上见过）：
    "她愣了一下：“这句我见过。竞技场门口挂的旗子上就写着，一个字都不差。”"
    $ add_note("knight_oath", "becklin")
    return

# 空着的铁钩：她不懂骑士下葬的规矩, 只当是被偷了；没有新信息, 不追加笔记
label becklin_on_hooks:
    "“墓里挂兵器的铁钩，全是空的。”"
    # 待润色：
    "“空的？让人偷了吧。”她皱起眉，“连死人的东西都偷，畜生啊。”"
    return

# 祭司的册子
label becklin_on_priest:
    "“外厅有个祭司，死了都还守着那里。”"
    "她不说话了，过了一会儿：“守到死啊……”然后摇摇头笑了，“你这一趟遇到的怎么都是怪人。”"
    return

# 骷髅
label becklin_on_skeleton:
    "“我一个人打倒了一堆会动的骨头。”"
    "“你？一个人？”她上下打量你，“骨头是不是本来就快散了？”"
    return

# 兜底：挑到表里没有的东西。可以反复说
label becklin_on_other:
    # 挑的是道具：拿出来给她看；挑的是线索：讲了一通她没听懂。待润色：
    if topic_picked in ITEMS:
        "她瞥了一眼：“你拿这个给我看干嘛？”"
    else:
        "你讲了一通。她听得似懂非懂：“……所以呢？”"
    return
