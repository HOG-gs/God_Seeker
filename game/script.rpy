# 游戏入口：只负责跳到第一个场景, 剧情都写在 story/ 下。

# 自动翻页：一页快写满时, 新的一句换到新的一页（右栏放不下会被挤到滚动条里, 读起来很累）。
# 估算方法：右栏一行大约 24 个字, 每条文字之间还有间距；整页大约放得下 NVL_PAGE_LINES 行, 留了给选项的位置。
init -1 python:
    import math
    NVL_PAGE_LINES = 13

    def nvl_entry_lines(text):
        plain = renpy.filter_text_tags(text, allow=[])
        return math.ceil(max(len(plain), 1) / 24.0) + 0.35

    # 旁白的回调：每句话显示之前（"begin"）调用。这时新的一句已经加进 nvl_list 了,
    # 所以前面那些加上它放不下, 就清掉前面的, 只留这一句
    def nvl_auto_page(event, interact=True, **kwargs):
        if event != "begin" or len(store.nvl_list) < 2:
            return
        used = sum(nvl_entry_lines(entry[1]) for entry in store.nvl_list)
        if used > NVL_PAGE_LINES:
            last = store.nvl_list[-1]
            nvl_clear()
            store.nvl_list.append(last)

define narrator = Character(kind=nvl_narrator, callback=nvl_auto_page)
# 菜单照常用 NVL 显示, 外面包了一层：菜单出现时地图才能点（见 screens/map.rpy）
define menu = map_menu

# 从哪里开始。第一章渔村从头玩是 "village_intro"；要玩回山洞 Demo, 改成 "mouth_intro"
# 现在是调试入口：直接从下午的某个地点开始（test_start.rpy, 2026-11-26 一个一个地点调试）
define START_LABEL = "test_start"

label start:
    # 顶部状态栏、左栏地图什么时候淡入, 由各自的开场决定（village_intro / mouth_intro）
    jump expression START_LABEL
