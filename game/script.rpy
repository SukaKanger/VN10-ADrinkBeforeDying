# GENERATED FROM engine_ui
# source: engine_ui/templates/script.rpy
# engine_rev: 61f0efffba  materialized: 2026-11-29T07:56:12Z
# 禁止在本工程本地编辑样式 / 点位；改动请回引擎单一真源。

# ============================================================
#  FluffVN 引擎 · 极简演示入口（非剧情正文）
#  ------------------------------------------------------------
#  · 仅用于引擎 / 皮肤自检：一段对白 + 一处选项；
#  · 剧情正文由各作品工程在接入期替换本文件；
# ============================================================

init python:
    import os
    config.keymap["self_voicing"] = []
    # b_gallery 修复：去掉全量预填；旧演示版白名单按版本号清一次，之后只随正文 fv_cg_mark_seen 累积。
    if getattr(persistent, "fv_cg_bag_v1", None) is None:
        persistent.vn10_cg = set()
        persistent.fv_cg_bag_v1 = True



default persistent.vn10_window_migrated_v4 = False


label before_main_menu:
    # b_gallery 修复：鉴赏页不再预填解锁；解锁进度随正文 seen 记录累积。
    return


label splashscreen:

    $ preferences.self_voicing = False
    if not persistent.vn10_window_migrated_v4:
        $ preferences.fullscreen = False
        $ preferences.maximized = False
        $ persistent.vn10_window_migrated_v4 = True

    if not preferences.text_cps or preferences.text_cps > 80:
        $ preferences.text_cps = 28

    # S1 制作方白卡 → S2 引擎白卡 → S3 加载屏（时长沿用母版启动序列口径）
    show screen prod_card
    with None
    $ renpy.pause(0.5, hard=True)
    hide screen prod_card

    show screen fv_splash
    with Dissolve(0.6)
    $ renpy.pause(0.5, hard=True)
    hide screen fv_splash

    call fv_preload_run


    return




# ---------- Alpha 自检入口：一段对白 + 一处选项 + 分支收束（非正文） ----------

label start:

    # P0 三门槛：免责同意 → 取名 → 开局设置（共享组件 ui_p0_opening.rpy）。
    call fv_p0_opening

    $ vn3_stage_reset()
    $ vn3_unlock_chapter("ch01")

    # 正文入口：进入第一章。原 Alpha 自检二选一探针完整保留于 vn10_legacy_start（未删除，备查）。
    jump vn10_ch01


label vn10_legacy_start:

    # P0 三门槛：免责同意 → 取名 → 开局设置（共享组件 ui_p0_opening.rpy）。
    call fv_p0_opening

    $ vn3_bgm("tension")
    scene bg vn10_001 with Dissolve(0.4)

    show huojun neutral
    show qiantong confident
    $ vn3_focus("huojun")

    huojun "（Alpha 自检）炉温正旺，坛里的酒还温着。"
    qiantong "霍老板，门外那位，看着不像单纯来喝酒的。"

    $ vn3_focus("qiantong")
    qiantong "你打算先请他坐下喝一盏，还是先按住刀听他开口？"

    menu:
        qiantong "先请他坐下喝一盏，还是先按住刀听他开口？"
        "先请他坐下喝一盏。":
            jump route_a
        "先按住刀，听他把话说完。":
            jump route_b


label route_a:
    huojun "也罢，先斟酒。刀上的账，酒过三巡再算。"
    return


label route_b:
    huojun "刀挂在墙上，话摆到桌上。先把来意说清楚。"
    return

