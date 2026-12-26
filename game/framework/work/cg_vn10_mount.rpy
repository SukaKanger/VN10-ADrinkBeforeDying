# ============================================================================
#  VN10《刀与酒》CG 模板层（2026-12-04 叙事闸门复制 VN4/VN5/VN8/VN9 同构落地）
#  - 通用 runner fv_vn10_cg_mount(cid, stay)：进入 -> 三段文字逐段停留
#    max(1.5s, 字数/5.0) -> 动态叠挂 -> 退场；段内一律 say(None)，
#    不显示立绘 / 名牌。
#  - 28 张三段文本登记在 CG_VN10_TEXT；正文 call 点位置不动，未重生成图 / 视频。
#  - 文本来源：A 锚点原文（取自旧挂载句 / 正文）｜B 本章既有动作 / 环境细节承接
#    ｜C 据本章已有环境 / 道具口径新拟，未新增情节、未推进事件顺序。
#  - 已定文本（收尾句、四条残征补句）不在本层改写。
# ============================================================================

init offset = 4

init python:

    CG_VN10_TEXT = {
        "cg01": [
            "壶把转向自己，壶嘴对着门，碗在老位子上扣着。",
            "碗底压着一片钱，钱边磨出旧毛，壶沿凝着一点酒气。",
            "西角那张桌空着人，碗扣着，留给没来的那位。",
        ],
        "cg02": [
            "地窖架下半壶酒原样抱回，塞子没动，酒气还封在坛口。",
            "坛身沾着窖里的潮气，塞子绳结打回原样，没开过。",
            "半壶搁在灶边凳上，酒气顺着坛口往外漫了一线。",
        ],
        "cg03": [
            "黑斗篷跨进门来，虎肩填满门框，没缺的耳朵扫过西角。",
            "斗篷下摆扫过门槛，金眼在满堂酒客里转过一圈，落在西角老位子。",
            "那人不点酒，沿墙找了个位子坐下，帽檐压住眉眼。",
        ],
        "cg04": [
            "霍山的没缺耳朵朝门那边扫过一遍，收回来，落在沈锋脸上。",
            "两只酒碗隔空对齐，碗沿同一道高低，两人眉骨旧疤在同一位置。",
            "耳朵收回来，两人都没先开口，碗沿磕在桌沿上。",
        ],
        "cg05": [
            "沈锋坐在门这边，霍山坐在门那边，中间隔一只空坛。",
            "台上折扇与扣碗话本摊着，台下两桌一满一浅，坐得错落。",
            "空坛立在两人中间，坛口凝着一线未散的酒气。",
        ],
        "cg06": [
            "打手进场先扫了一圈门闩的位置，棍梢在地板上点了两下。",
            "柜台账本压在围裙口袋边，棍梢落地，尾梢压出一道浅印。",
            "打手站定在柜台外，满堂说话声压下去半截。",
        ],
        "cg07": [
            "赵钧挑了正中那张桌坐下，膝盖响了一声，凳腿在地上蹭了半寸。",
            "油布包搁在桌角，腰牌从襟下露出半面，对面椅子空着等人落座。",
            "捕头坐稳，手掌按在桌沿，目光从油布包抬到对面。",
        ],
        "cg08": [
            "后门一长一短两记敲门，湿布包从门缝里递了进来。",
            "门板只开一道缝，湿布包角带着潮气，在门槛上顿了一下。",
            "包收进灶边，后门重新掩上，门闩落回原位。",
        ],
        "cg09": [
            "两人在院子里对望，中间隔着半口井。",
            "井沿搭着旧布巾，干冷夜风贴地刮过，地面干结无残冻。",
            "井栏旧石磨出白边，两人隔井站着，谁也没先绕过去。",
        ],
        "cg10": [
            "半只碗在他爪里碎开，酒水顺着指缝滴在桌面上。",
            "碗片崩到桌沿，酒水珠连成一线，滴进桌缝里。",
            "碎碗片收拢在爪心，桌面酒痕被袖子抹开一道。",
        ],
        "cg11": [
            "霍山抬起手，拇指碰了碰自己右眉骨同形的疤，指腹压了一下才放下。",
            "半块队记木牌搁在两桌之间，右眉旧疤与木牌刻痕同一走势。",
            "手放下，木牌仍横在桌上，一人拦在两桌之间。",
        ],
        "cg12": [
            "封泥完整，泥面上压着一个指印，压得很深。",
            "砖洞干土挂在卷边，旧案卷从窖里取出，纸色发暗。",
            "案卷摊在酒角桌上，封泥指印在灯下看得清深浅。",
        ],
        "cg13": [
            "霍山把纸包拆开，两根指头捏起那半片旗角，凑到新灯下。",
            "霜夜渡口旧旗角与浮标并排，湿冷反光压在纸面上，地面干结。",
            "旗角放回纸包，灯影里渡口水色暗着，看不出深浅。",
        ],
        "cg14": [
            "他把油布包搁在柜台，解开三道勒绳，一层层折页翻开。",
            "名册摊在灯下，三人影子叠在窖墙上，勒绳绕回包侧。",
            "折页翻到缺页处，灯芯缩了半寸，纸面留一道空行。",
        ],
        "cg15": [
            "苏三把话本合上，压回桌角灯影最边上，当票的泉字戳朝上，压在话本折角上。",
            "当票泉字戳压在话本折角，账房孤灯，票纸折成四折。",
            "票与话本摞在灯影边上，朱砂戳在暗处留着一点红。",
        ],
        "cg16": [
            "他退半步，把那只扣着的碎坛用脚尖转了半圈，坛底朝外。",
            "账房摊牌，名录对到同一段空白，坛底只滴出一点。",
            "碎坛停在脚边，坛底残酒洇开一小片干土。",
        ],
        "cg17": [
            "封条浆糊还湿，条下压着一坛没起的酒，泥封完好。",
            "窖口封窖取证，封条横贴，浆糊沿纸边压出湿痕。",
            "封条垂在窖口，那坛没起的酒仍压在条下。",
        ],
        "cg18": [
            "宋青把刀按回鞘里，人没退，半侧着身子站定。",
            "成年弟子横身挡在门口，短刀回鞘，门板被身子掩住半边。",
            "门被挡死，外头人进不来，弟子肩背抵住门框。",
        ],
        "cg19": [
            "重刀解下横放桌面，刀尖对着自己胸口，旧伤从肩到肋。",
            "他按住旧伤，疤从肩到肋一道，不按仇，只按活人的案。",
            "手掌松开，旧伤压在衣料下，重刀仍横在桌面。",
        ],
        "cg20": [
            "灯下并坐对听闻，队记木牌与铜扣摆在并行的两条线索上。",
            "灯芯烧得稳，两人并坐对坐，木牌与铜扣分置两侧。",
            "灯影把两样物证圈在光里，谁也没伸手去碰。",
        ],
        "cg21": [
            "赵钧把口供纸对齐卷子末页，拆开旧订线，两页并作一处重新订紧。",
            "两卷并到同一页，气氛压到明面，沈锋、霍山、赵钧各站一侧。",
            "订线绕回卷边，口供纸压平，街口风声压过话音。",
        ],
        "cg22": [
            "沈锋的刀出了半鞘，刀背磕开当先一棍，铁棍弹上房梁，灰落了一层。",
            "两人并肩，刃口对刃口，背靠背，棍身弹起又落回。",
            "刀收回半鞘，肩背相抵，灰落在两人脚边。",
        ],
        "cg23": [
            "经手的是一壶春外柜的一个伙计，没露脸，是柜上的旧人。",
            "卷宗口供合上，递信人落回柜上旧人，赵钧、苏三对在案前。",
            "卷宗压回桌角，旧人来历在口供末页留一笔。",
        ],
        "cg24": [
            "一只碗不知谁碰翻，酒漫过桌缝，两人都坐着没动，坐了一夜。",
            "灯灭半间对坐，酒碗翻倒，桌缝酒痕漫到两人肘边。",
            "天光转淡，两人仍坐着，翻倒的碗没被扶起。",
        ],
        "cg25": [
            "十年前的账，今夜一并清。",
            "馆产交割与酒账算清，此坛留给旧友，沈锋、铁掌柜对在账前。",
            "最后一坛搁回案上，坛口泥封完整，账页合拢。",
        ],
        "cg26": [
            "雪巷尽头是城门砖壁，两人一前一后走出闸口，脚印一路留在雪上，到岔路才各分一道。",
            "雪道纵深，砖壁压在巷尾，脚印沿雪面拖到岔口。",
            "两人在岔路分开，脚印一左一右，雪面未被回踩。",
        ],
        "cg27": [
            "大堂里灯芯烧短了一截，火盆里最后一点纸灰塌下去。",
            "灯亮，门没关，沈锋、霍山在门边回望，灯影铺到门槛。",
            "灯苗稳住，门口那条缝仍留着，风没灌进来。",
        ],
        "cg28": [
            "重刀挂上锁环，霍山自己伸手扣锁，扣了一声，又试了一下锁舌。",
            "一年后同日，刀挂墙，酒温炉，壶嘴转向桌内，沈锋、霍山对坐。",
            "锁舌扣实，炉火温着酒，墙刀与桌炉各安其位。",
        ],
    }

    def fv_vn10_cg_mount(cid, stay=False):
        fv_cg_enter(cid)
        rows = CG_VN10_TEXT.get(cid, [])
        for txt in rows:
            renpy.show_screen("say", None, txt)
            renpy.pause(max(1.5, len(txt) / 5.0), hard=False)
        renpy.hide_screen("say")
        motion = cid + "_motion"
        try:
            renpy.show(motion, layer="master", zorder=101, at_list=[
                Transform(xysize=(store.FV_VIEW_W, store.FV_VIEW_H), fit="cover",
                          xalign=0.5, yalign=0.5)])
            renpy.pause(0.8, hard=False)
            renpy.hide(motion, layer="master")
        except Exception:
            pass
        if not stay:
            fv_cg_hide(cid)

# ---- 28 张挂载标签（命名保持不变，wire call 点不动） ----

label vn10_cg_mount_ch01:
    $ fv_vn10_cg_mount("cg01")
    return

label vn10_cg_mount_cg02:
    $ fv_vn10_cg_mount("cg02")
    return

label vn10_cg_mount_cg03:
    $ fv_vn10_cg_mount("cg03")
    return

label vn10_cg_mount_cg04:
    $ fv_vn10_cg_mount("cg04")
    return

label vn10_cg_mount_cg05:
    $ fv_vn10_cg_mount("cg05")
    return

label vn10_cg_mount_cg06:
    $ fv_vn10_cg_mount("cg06")
    return

label vn10_cg_mount_cg07:
    $ fv_vn10_cg_mount("cg07")
    return

label vn10_cg_mount_cg08:
    $ fv_vn10_cg_mount("cg08")
    return

label vn10_cg_mount_cg09:
    $ fv_vn10_cg_mount("cg09")
    return

label vn10_cg_mount_cg10:
    $ fv_vn10_cg_mount("cg10")
    return

label vn10_cg_mount_cg11:
    $ fv_vn10_cg_mount("cg11")
    return

label vn10_cg_mount_cg12:
    $ fv_vn10_cg_mount("cg12")
    return

label vn10_cg_mount_cg13:
    $ fv_vn10_cg_mount("cg13")
    return

label vn10_cg_mount_cg14:
    $ fv_vn10_cg_mount("cg14")
    return

label vn10_cg_mount_cg15:
    $ fv_vn10_cg_mount("cg15")
    return

label vn10_cg_mount_cg16:
    $ fv_vn10_cg_mount("cg16")
    return

label vn10_cg_mount_cg17:
    $ fv_vn10_cg_mount("cg17")
    return

label vn10_cg_mount_cg18:
    $ fv_vn10_cg_mount("cg18")
    return

label vn10_cg_mount_cg19:
    $ fv_vn10_cg_mount("cg19")
    return

label vn10_cg_mount_cg20:
    $ fv_vn10_cg_mount("cg20")
    return

label vn10_cg_mount_cg21:
    $ fv_vn10_cg_mount("cg21")
    return

label vn10_cg_mount_cg22:
    $ fv_vn10_cg_mount("cg22")
    return

label vn10_cg_mount_cg23:
    $ fv_vn10_cg_mount("cg23")
    return

label vn10_cg_mount_cg24:
    $ fv_vn10_cg_mount("cg24")
    return

label vn10_cg_mount_cg25:
    $ fv_vn10_cg_mount("cg25")
    return

label vn10_cg_mount_cg26:
    $ fv_vn10_cg_mount("cg26")
    return

label vn10_cg_mount_cg27:
    $ fv_vn10_cg_mount("cg27")
    return

label vn10_cg_mount_cg28:
    $ fv_vn10_cg_mount("cg28")
    return

# 取证专用入口：单次启动直挂 CG01，不跑整章正文。
label vn10_cg01_qa:
    $ vn3_stage_reset()
    $ renpy.config.skipping = None
    $ preferences.skip_unseen = False
    call vn10_cg_mount_ch01

# 取证专用入口：单次启动直抽 cg05 / cg17 / cg24，不跑整章正文。
label vn10_cg_mount_qa:
    $ vn3_stage_reset()
    $ renpy.config.skipping = None
    $ preferences.skip_unseen = False
    call vn10_cg_mount_cg05
    call vn10_cg_mount_cg17
    call vn10_cg_mount_cg24
    $ renpy.quit()
