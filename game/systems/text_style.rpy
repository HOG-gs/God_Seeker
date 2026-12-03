# 文字样式的小标签。
#
# {think}……{/think}：伊斯平的心声（作者 2026-11-29：心声换个样式, 一眼分得出哪句是心里的话）。
# 用法：台词里把心声那一段包起来, 一句里只有后半是心声也行：
#     "鱼尾巴烤糊了一截。{think}小时候也是这样……{/think}"
# 只换颜色（像素字体没有斜体）。颜色作者 2026-11-29 定了；改 THINK_COLOR 一处, 全部心声跟着变。
define THINK_COLOR = "#a9c1c9"

init python:
    def think_tag(tag, argument, contents):
        return [(renpy.TEXT_TAG, "color=" + THINK_COLOR)] + contents + [(renpy.TEXT_TAG, "/color")]

    config.custom_text_tags["think"] = think_tag
