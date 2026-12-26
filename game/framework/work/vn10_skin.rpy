# ============================================================================
#  VN10 主题皮肤绑定（作品级覆盖）
#  框架母版 image/style 名保持不变；本文件把这些母版绑定重定向到本部
#  images/ui/vn10/ 主题素材，并校正深底按钮文字色。
#  仅重定向素材与文字色；不改版式 / 点位 / 字号 / 动效。
# ============================================================================

init offset = 1

# ---- 面板 / 存档槽 ----
image vn3_panel = "images/ui/vn10/panel.png"
image vn3_panel_row = "images/ui/vn10/panel_row.png"
image vn3_save_slot = "images/ui/vn10/save_slot.png"
image vn3_save_slot_hover = "images/ui/vn10/save_slot_hover.png"

# ---- 主按钮 / 选项 ----
image vn3_btn_primary = "images/ui/vn10/button_primary.png"
image vn3_btn_primary_hover = "images/ui/vn10/button_primary_hover.png"
image vn3_btn_primary_pressed = "images/ui/vn10/button_primary_pressed.png"
image vn3_btn_primary_disabled = "images/ui/vn10/button_primary_disabled.png"

image vn3_choice_btn = "images/ui/vn10/choice.png"
image vn3_choice_btn_hover = "images/ui/vn10/choice_hover.png"
image vn3_choice_btn_selected = "images/ui/vn10/choice_selected.png"
image vn3_choice_btn_disabled = "images/ui/vn10/choice_disabled.png"

image vn3_btn_ghost_outline = "images/ui/vn10/button_ghost_outline_normal.png"
image vn3_btn_ghost_outline_hover = "images/ui/vn10/button_ghost_outline_hover.png"

# ---- 导航签 ----
image vn3_tab = "images/ui/vn10/tab_active.png"

# ---- 滑条 / 滚动条 ----
image vn3_slider_fill = "images/ui/vn10/ui_aux/bar_fill.png"
image vn3_slider_track = "images/ui/vn10/ui_aux/bar_track.png"
image vn3_slider_thumb = "images/ui/vn10/ui_aux/slider_thumb.png"
image vn3_scroll_thumb = "images/ui/vn10/ui_aux/scroll_thumb.png"

# ---- 文字色校正（深底素材上的可读墨色）----
style vn3_btn_text:
    color VN3_INK

style vn3_btn_text_hover:
    color VN3_GOLD_SOFT

style vn3_btn_text_disabled:
    color VN3_FAINT

style vn3_choice_btn_text:
    color VN3_INK

style vn3_choice_btn_text_hover:
    color VN3_GOLD_SOFT

style vn3_choice_btn_text_selected:
    color VN3_GOLD

style vn3_choice_btn_text_disabled:
    color VN3_FAINT

style vn3_btn_ghost_text:
    color VN3_INK

style vn3_btn_ghost_text_hover:
    color VN3_GOLD_SOFT

style vn3_tab_text:
    color VN3_INK

style vn3_tab_text_active:
    color VN3_GOLD
