init python:
    def enter_location(nid):
        store.current_node = nid
        store.current_place = MAP_NODES[nid]["name"]
        revealed.add(nid)

# 大类选项的两种说法：第一次显示前一句, 进去看过之后换成后一句（学 Roadwarden）。
# 键是“地点.对象”, 看过的标记是“地点.对象.visited”, 在各大类的入口 label 里写。
define HUB_TEXT = {
    "mouth.stele": ("走到那块半人高的石碑前", "再去看看那块石碑"),
    "mouth.wall": ("凑近布满刻痕的石壁", "回到那面石壁前"),
    "mouth.camp": ("去看看那堆熄灭的篝火", "回到篝火旁"),
    "mouth.staff": ("看看插在土里的手杖", "再看看那根手杖"),
    "hall.bones": ("朝那一小堆骨头看看", "再去骨堆那边看看"),
    "hall.body": ("去看看趴在窄口前的那个人", "回到那个人身边"),
    "hall.around": ("在外厅里四处看看", "再四处看看"),
    "hall.wall": ("去看看这一面石壁", "回到那面刻满划痕的石壁前"),
    "hall.forward": ("沿着前方漆黑的通路往前走", "再往通路深处走"),
    "hall.gap": ("侧身挤进那道碎石窄口", "尝试再挤进窄口里去"),
    "collapse.crates": ("翻翻那几只木箱", "再看看木箱"),
    "collapse.bags": ("取下墙上的布袋", "再看看布袋"),
    "collapse.wall": ("去看看塌下来的那面墙", "再看看那面断壁"),
    "top.niche": ("看看石壁上的壁龛", "再看看那个壁龛"),
    "top.branches": ("翻翻角落里的枯枝", "再翻翻那堆枯枝"),
}

init python:
    # 用法：菜单前先 $ hub_stele = hub_text("mouth.stele")，选项写 "[hub_stele]"
    def hub_text(key):
        first, again = HUB_TEXT[key]
        seen_flag = key + ".visited"
        return again if seen_flag in visited else first

