init python:
    def enter_location(nid):
        # 记下是从哪里来的, 有的地方初见描写要分方向（比如墓室、侧殿）
        store.last_node = store.current_node
        store.current_node = nid
        store.current_place = MAP_NODES[nid]["name"]
        revealed.add(nid)
        # 第一次走进：地图上这一块墨迹晕开（screens/map.rpy 的 ink_in）；走过的地方不再播
        store.map_fresh = nid if nid not in nodes_entered else None
        # 真正走进来过的地点（地图上画成“去过”的圆点）
        nodes_entered.add(nid)
        # 热点：走进来了就不闪了
        village_hot.discard(nid)
        village_new.discard(nid)
        # 渔村里走了几步：哈根回家的进度看它（story/village/afternoon.rpy）
        # 2026-12-02：路过的街道先不算步数（作者：之后再定）
        # [改稿前] if nid.startswith("village_"):
        if nid.startswith("village_") and nid not in VILLAGE_STREETS:
            store.village_moves += 1
            # 托了取锣以后, 哈根走到家那一刻, 他家亮起来（只一次）
            if (has_clue("hagen_gong") and "hagen.done" not in visited and "hagen.hot" not in visited
                    and nid != "village_hagen" and hagen_home()):
                visited.add("hagen.hot")
                village_hot.add("village_hagen")
        # 走进一个地点：左栏还是整张地图（作者要的）, 玩家点右上角“场景”才放大成这个地点的场景
        store.map_view = "map"
        # 渔村：走到哪儿, 和它相连的地点就画上地图（节点地图, 作者 2026-12-02）
        # 只在下午（天黑以后地图锁着, 由剧情带着走, 不再画新地方）
        if nid.startswith("village_") and "day.dusk" not in visited:
            reveal_neighbors(nid)
        # 洞穴 / 神殿的 BGM（systems/audio.rpy）。同一首在放就不重来
        area_music(nid)

    # 热点：谁提到了哪儿, 就把哪儿点亮（可以一次给几个）。例：$ hot("village_dock")
    def hot(*nids):
        for n in nids:
            village_hot.add(n)

# 大类选项的两种说法：第一次显示前一句, 进去看过之后换成后一句（学 Roadwarden）。
# 键是“地点.对象”, 看过的标记是“地点.对象.visited”, 在各大类的入口 label 里写。
define HUB_TEXT = {
    # 荆棘堡（渔村探索样板, 2026-12-02）。【待润色】
    "keep.lintel": ("看看门楣上的印子", "再看看门楣"),
    "keep.yard": ("拨开荆棘，侧身挤进去", "挤进院子里"),
    "keep.platform": ("走到那块塌了一半的石台前", "再看看石台"),
    "keep.wall": ("沿着墙根看看", "再看看墙根"),
    "keep.prints": ("蹲下看看那几个泥脚印", "再看看脚印"),
    "keep.beam": ("看看墙根那根旧梁", "再看看那根旧梁"),
    "keep.cellar": ("看看角落那块塌下去的石板", "下到石板底下的地窖去"),
    "keep.blanket": ("看看垛口边的风灯和毯子", "再看看风灯和毯子"),
    "keep.mark": ("看看木梁上那圈磨亮的印子", "再看看那圈印子"),
    "mouth.stele": ("走到那块半人高的石碑前", "再去看看那块石碑"),
    "mouth.wall": ("凑近布满刻痕的石壁", "回到那面石壁前"),
    "mouth.camp": ("去看看那堆熄灭的篝火", "回到篝火旁"),
    "mouth.staff": ("看看插在土里的手杖", "再看看那根手杖"),
    "hall.bones": ("朝那一小堆骨头看看", "再去骨堆那边看看"),
    "hall.body": ("去看看趴在窄口前的那个人", "回到那个人身边"),
    "hall.around": ("在外厅里四处看看", "再四处看看"),
    "hall.wall": ("去看看这一面石壁", "回到那面刻满划痕的石壁前"),
    "hall.forward": ("沿着前方漆黑的通路往前走", "再往通路深处走"),
    "sidehall.desk": ("去书桌那边看看", "再看看那张书桌"),
    "sidehall.bier": ("走到殿中央的石台前", "再看看那方石台"),
    "sidehall.altar": ("走到最里面的祭坛前", "回到祭坛前"),
    "sidehall.door": ("推推右手边的那扇石门", "穿过石门去墓室"),
    "hall.gap": ("侧身挤进那道碎石窄口", "尝试再挤进窄口里去"),
    "collapse.crates": ("翻翻那几只木箱", "再看看木箱"),
    "collapse.bags": ("取下墙上的布袋", "再看看布袋"),
    "collapse.wall": ("去看看塌下来的那面墙", "再看看那面断壁"),
    "tomb.coffin": ("走到那口石棺前", "再看看石棺"),
    "tomb.epitaph": ("看看棺身上刻的字", "再读读棺身上的字"),
    "tomb.wall": ("看看棺头那面墙", "再看看那排铁钩"),
    "tomb.niche": ("看看棺脚的供龛", "再看看供龛"),
    "tomb.scrape": ("低头看看地上", "再看看地上的划痕"),
    "tomb.backwall": ("顺着划痕去看后墙", "回到后墙的人像前"),
    "top.niche": ("看看石壁上的壁龛", "再看看那个壁龛"),
    "top.branches": ("翻翻角落里的枯枝", "再翻翻那堆枯枝"),
}

init python:
    # 用法：菜单前先 $ hub_stele = hub_text("mouth.stele")，选项写 "[hub_stele]"
    def hub_text(key):
        first, again = HUB_TEXT[key]
        seen_flag = key + ".visited"
        return again if seen_flag in visited else first

