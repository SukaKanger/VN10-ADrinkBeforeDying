# ============================================================
#  VN10《刀与酒》28 章接线 · 独立文件（2026-12-02）
#  ------------------------------------------------------------
#  · 本文件照 VN4 试点模板体例；不覆盖任何既有章节脚本。
#  · 命名：章节 label vn10_ch01 … vn10_ch28；收尾 label vn10_end。
#  · 章链：vn10_ch01 → … → vn10_ch28 → vn10_end（闭合，单链顺序推进）。
#  · 分支：源稿已有 menu 的章节落真 menu；选项落点写 flag_ 前缀变量。
#  · 禁止事项：不改 CG、不改角色登记表、不动 E 盘副本；既有脚本零改动。
#  · 取证：WIRE_QA=1 时逐屏截图到 CLONE_QA_DIR，跑到 Ch02 结束自动退出。
# ============================================================

# ---- 变量清单（统一 flag_ 前缀；计数器为整型，余为布尔） ----
#   flag_三证交卷 : bool
#   flag_伤线归刀 : bool
#   flag_各守一端 : bool
#   flag_后门钥匙 : bool
#   flag_喝止徒弟 : bool
#   flag_并肩守夜 : bool
#   flag_抱刀回腰 : bool

init offset = 10

init python:
    import os
    WIRE_QA = os.environ.get("WIRE_QA", "") == "1"
    WIRE_DIR = os.environ.get("CLONE_QA_DIR", "qa_wire")

    def _wire_shot(name):
        if not WIRE_QA:
            return
        try:
            os.makedirs(WIRE_DIR, exist_ok=True)
            renpy.screenshot(os.path.join(WIRE_DIR, name))
        except Exception:
            data = renpy.screenshot_to_bytes((FV_VIEW_W, FV_VIEW_H))
            if data:
                with open(os.path.join(WIRE_DIR, name), "wb") as f:
                    f.write(data)

default wire_auto = False
default flag_三证交卷 = False
default flag_伤线归刀 = False
default flag_各守一端 = False
default flag_后门钥匙 = False
default flag_喝止徒弟 = False
default flag_并肩守夜 = False
default flag_抱刀回腰 = False
default flag_添酒留客 = False
default flag_苏三压阵 = False
default flag_闲人先避 = False

# ---- 调试入口（warp 定位本标签；正式入口由工程层主菜单另接） ----
label vn10_wire_probe:
    $ vn3_stage_reset()
    $ renpy.config.skipping = None
    $ preferences.skip_unseen = False
    $ renpy.config.modal_blocks_pause = False
    $ wire_auto = True
    jump vn10_ch01

# ---------- Ch01 ----------
label vn10_ch01:
    $ vn3_bgm("night")
    scene bg vn10_da_tang_xi_jiao_san_zuo  # asset-inject:bg
    # CG: CG01《扣碗留位》：西角老位子扣碗留位，壶嘴冲门；变量：flag_留位
    # CG: CG02《地窖封坛》：地窖架下半壶酒原样抱回，塞子未动
    "黄昏从门缝斜进来，落在西角那张桌上。"
    call vn10_cg_mount_cg02  # CG 挂载: cg02
    "满堂酒客一个个起身，脚步声由密到疏。"
    "算钱的算钱，找帽子的找帽子，没人多看西角一眼。"
    "沈锋坐在老位子，背对着墙，面前半只空碗。"
    "酒葫芦扣在桌面上，底朝上，塞子磨亮，葫芦底留着一行旧刻字。"
    "刀口磨得发亮，字边起了毛。"
    "他抬爪，拿袖口一下一下擦葫芦底。"
    "袖口在葫芦底来回蹭，擦到一半停住，接着又擦。"
    "角落那张桌上，碟子里的咸豆还剩小半。"
    fv_spk_002 "人快走光了。"
    $ vn3_focus("shenfeng", "angry")  # asset-inject:focus
    shenfeng "嗯。"
    "老周捻起一粒豆，没吃，又放回碟里。"
    fv_spk_002 "每年这个日子，你都坐这儿。"
    $ vn3_focus("shenfeng", "sad")  # asset-inject:focus
    shenfeng "老位子。"
    "老周不再接第二句，低头把筷子头在袖口上抹了一下。"
    "门外有板车过去，车轮声拖得长。"
    "沈锋把斗笠往前推半寸，帽檐压住桌角。"
    "他提壶，往空碗里倒酒。"
    "酒线不粗，倒到七分，壶收回。"
    "壶把转向自己，壶嘴对着门。"
    call vn10_cg_mount_ch01
    "看门伙计在门框边站着，把门拉开半扇，又掩上。"
    fv_spk_001 "沈爷，散客都走了。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "门落了没有。"
    fv_spk_001 "落了。"
    "伙计退回门框边，耳朵贴后，不动了。"
    "老周端起碗，慢慢抿一口，放下。"
    fv_spk_002 "十年的酒，喝起来一个味。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "味没变。"
    "沈锋把袖口搭在桌沿，视线落在壶嘴对着的门上。"
    "碗里的酒面晃了一下，又平了。"
    "他从怀里摸出一小串钱，数了六枚，压在壶底下。"
    "老周瞧了一眼，没作声。"
    "堂里只剩灯芯偶尔爆一下的响。"
    "沈锋端起葫芦，倒一口进嘴，咽了两下。"
    "老周蘸了点酒，在桌面划了一道痕，看看门口，又用掌垫抹平。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "你那半页名录，还在。"
    fv_spk_002 "在。"
    "老周说完低头捻豆，不再接话。"
    "门外的天色暗下去，堂里的灯影盖过窗纸。"
    "沈锋把葫芦放平，推到桌心，手收回去搭在刀柄上。"
    "灯芯又爆了一下。"
    "他把空碗挪到壶旁，碗沿对着门。"
    fv_spk_001 "沈爷，后门闩过了油。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯。"
    "伙计的短尾在门框边摆了半下，停住。"
    "老周的碟子空了，他翻过来，碟底朝天。"
    "堂外传来最后一声犬吠，远，散了。"
    "沈锋的爪指在刀柄上敲了一下，很轻。"
    "灯影里，壶嘴还对着门。"
    "他等的东西，还没来。"
    "伙计转身去门边，把门拉开半扇，又掩上。"
    "门轴没响，油上得匀。"
    "他退回门框边站定，斗笠檐压着眉。"
    "角落的老周把筷子头在袖口上抹了抹，蘸了碟底最后一点盐水。"
    fv_spk_002 "老位子还空着。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯。"
    "老周在桌面蘸出一道痕，横的，画完没抹。"
    "沈锋提壶，给自己那只空碗倒了一线酒。"
    "壶把转向自己，壶嘴没动，还对着门。"
    fv_spk_002 "我坐这儿十年，就见过一回那张桌有人。"
    "沈锋没接话，拿袖口擦葫芦，一下，又一下。"
    "灯影把西角的空桌照出来，桌面干净，凳子摆得端正。"
    "那是老位子，十年没换过朝向。"
    "老周捻起一粒咸豆，放回碟里，没吃。"
    fv_spk_002 "霜降后三，年年这一日。"
    "沈锋把葫芦扣在桌上，挨着壶。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "坐几年，就等几年。"
    "老周低头，没接第二句。"
    "伙计把耳朵动了动，门外的脚步声过去，没停。"
    fv_spk_001 "没人来。"
    "沈锋的爪指从刀柄上收回来，搭在碗沿。"
    "他从怀里摸出一小串钱，数了数，压在壶底下。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "留位，记账。"
    "柜上没人应，账本摊着，今日那行字墨迹干了。"
    "霜降后三，熟客一，位留。"
    "老周把碟子转了半圈，碟底朝天那一面朝里。"
    fv_spk_002 "十年的酒钱，够砌半堵墙。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "墙塌了再砌。"
    "伙计的短尾贴着后腿，没摆。"
    "门外一盏灯笼的光从门缝里扫过，过去了。"
    "沈锋端起碗，把那一线酒喝了，碗底磕回桌面。"
    "西角的空桌在灯影里，凳面朝着堂口。"
    "老周伏低了些，换了个姿势，鼾声还没起。"
    "伙计侧过身，又把门拉开半扇。"
    "巷子里没脚步声，他掩上，退回门框边。"
    "沈锋把斗笠往前推了半寸，檐角压住桌角的光。"
    "壶里的酒晃了一下，他扶住壶身，没倒。"
    "碗空着，摆回壶旁，碗沿还是对着门。"
    "老周睁了半只眼，看着那道没抹的酒痕。"
    fv_spk_002 "横着的一道，我记性好。"
    "沈锋的耳尖动了动，算是听见了。"
    "灯芯又爆一下，火苗矮下去，又立起来。"
    "伙计往柜台那边看了一眼，账本还摊着。"
    fv_spk_001 "沈爷，门我守着。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "守着。"
    "葫芦的塞子按紧了，他拿指腹把塞面抹平。"
    "西角的凳子没人坐，桌面上只有灯影挪过去。"
    "老周的爪尖把那道酒痕刮浅了一点，没刮完。"
    "沈锋看着那只空碗，看了很久。"
    "门外最后一趟货车的轮声碾过长街，远了。"
    "伙计把耳朵贴向门板，听了一阵，收回来。"
    fv_spk_001 "街净了。"
    "沈锋提壶，往老周那边看了一眼，没挪步。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "豆碟底朝了天，添。"
    "伙计应声进了柜台后头，脚步没出声。"
    "老周的鼾声起了，调子很平。"
    "灯影里，壶嘴对着门，碗空着，钱压在壶底。"
    "楼梯口那盏小灯没点，沈锋摸着栏杆下去，台阶只响了三级。"
    "地窖里酒气沉，坛口的封泥一股一股排在架子上。"
    "最里一格的架子底下，有个比拳头大一点的半壶酒。"
    "他蹲下去，两只爪把它抱出来，抱得比拿刀稳。"
    "袖口在壶肚上擦了一遍，又擦一遍，从壶把擦到壶底。"
    "擦完他把壶举到眼前看了看，塞子没动。"
    "原样抱回去，放平，壶嘴还是朝着门的方向。"
    "他站起来，拍了拍膝盖上的灰。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "明年这个时候，再来。"
    "楼梯上有脚步下来，很轻，停在第三级。"
    fv_spk_001 "沈爷，老客醒了。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "记下了。"
    fv_spk_001 "他问灯怎么灭了一盏。"
    "沈锋往楼梯口走，走到一半停了停。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "跟他说是我灭的。"
    "伙计点头，先上去了。"
    "沈锋最后看了一眼架子底下那个壶，转身跟上。"
    "堂里的灯又亮起来，西角的碟子上添了新的咸豆。"
    "老周醒着，筷子头在袖口上抹了一下，抬头看沈锋。"
    fv_spk_002 "你下去了。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "下去转了一圈。"
    fv_spk_002 "地窖底下潮。"
    fv_spk_002 "我年轻时候在底下搬过坛，那时候没这么多架子。"
    "沈锋在他对面坐下，把桌上的碗摆正。"
    fv_spk_002 "架子是后来打的，一壶春盘下来那年打的。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "打架子那年，你在哪张桌。"
    fv_spk_002 "就这张。"
    "老周捻起一颗豆，放进嘴里，慢慢嚼。"
    fv_spk_002 "你没再问下去了。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "问了，你也不说全。"
    fv_spk_002 "说全了，你就得走了。"
    "沈锋提壶，给他倒了半碗，自己没倒。"
    "伙计在门框边站着，把门拉开半扇，看了一眼，又掩上。"
    fv_spk_001 "街上有灯过去，不是巡夜的。"
    "沈锋的手停在壶把上。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "往哪边去。"
    fv_spk_001 "往北，走得慢，两个人。"
    "老周把碗端起来，没喝，先看碗沿。"
    fv_spk_002 "慢的，多半不是卖夜宵的。"
    "沈锋把壶放回桌上，壶嘴转了个向，对着门。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "看着门。"
    fv_spk_001 "嗯。"
    "伙计从门边挪到窗边，眼睛对着窗纸的破洞。"
    "老周把那半碗酒喝了，碗放下，碟子往桌中间推了半寸。"
    fv_spk_002 "喝完这半碗，你先别急。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "不急。"
    fv_spk_002 "两个人走慢步，是踩点的，不是来办事的。"
    "沈锋没接话，把斗笠往前推了半寸，压住桌角。"
    "老周又捻起一颗豆，捻了很久，没放进嘴里。"
    "窗边传来伙计很短的一个音。"
    fv_spk_001 "灯回去了。"
    "沈锋的爪从腰刀上挪开，落回桌面。"
    fv_spk_002 "回去了就好。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "他们记了这个门。"
    fv_spk_002 "门有闩。"
    "伙计走过去，落了最后一道闩，退回门框边站着。"
    "老周把碟子拉回自己面前，又往门边那桌推了一颗豆。"
    fv_spk_002 "我那条桌腿有点晃，你垫一下。"
    "沈锋解了桌上缠着的麻绳一截，垫进桌腿底下。"
    "桌腿不晃了，老周拿筷子敲了敲桌面，很轻。"
    fv_spk_002 "稳了。"
    "西角的灯影落在碟子上，咸豆添满着，没再动。"
    "沈锋坐着没动，壶嘴冲着门那边，碗空着，钱压在壶底。"
    "地窖的方向没有声响，架子底下那个半壶酒放平了，塞子没动。"
    jump vn10_ch02

# ---------- Ch02 ----------
label vn10_ch02:
    $ vn3_bgm("suspense")
    scene bg vn10_da_tang_xi_jiao_san_zuo  # asset-inject:bg
    # CG: CG03《说书开场》：苏三台口醒木开场，满堂静半拍；斗篷客落座不点酒，金眼扫过西角
    "门被推开半扇，夜风先进来，灯往一边歪了歪。"
    call vn10_cg_mount_cg03  # CG 挂载: cg03
    "伙计的手按在门板上，没出声，侧身让开。"
    "黑斗篷跨进来，虎形的肩把门框填去一半，先站住不动。"
    if WIRE_QA:
        $ renpy.pause(1.0, hard=True)
        $ _wire_shot("ch02_head.png")
    "那只没缺的耳朵转了半圈，扫过西角，又扫过柜台。"
    "沈锋的手搭在腰刀鞘口上，没拔，也没放下。"
    "角落的老周捻着咸豆，没抬头。"
    "黑斗篷走到门边那张桌，把重刀从背上解下来。"
    "九斤的铁横着放上桌面，刀尖朝他自己胸口。"
    "桌腿压得响了一声，他伸手把那截麻绳又踩实了些。"
    $ vn3_focus("huojun", "angry")  # asset-inject:focus
    huojun "一碗酒。"
    "他把领口的铜扣按了一下，斗篷兜帽往后褪了半寸。"
    "灯照见眉骨那道疤，左耳缺的角对着灯。"
    $ vn3_focus("huojun", "sad")  # asset-inject:focus
    huojun "过所上写朔州关，入过册的刀。"
    "他从怀里摸出一卷过所，摊开压在刀柄旁边。"
    "纸角有戳记，鞘上缠着湿布条，水痕还没干透。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "西角那位，碗空了没。"
    "伙计往西角看了一眼，又退回门框边站着。"
    "沈锋没应，先把壶把转向自己，壶嘴对着门。"
    $ vn3_focus("shenfeng", "angry")  # asset-inject:focus
    shenfeng "坐。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "客官这个坐法，是让我看门，还是看你。"
    $ vn3_focus("shenfeng", "sad")  # asset-inject:focus
    shenfeng "看碗。"
    "霍山把过所卷起收回怀里，在沈锋对面拉开条凳坐下。"
    "条凳腿在青砖上蹭出一声，他没挪第二下。"
    "沈锋提起壶，给对面倒了半碗，自己那碗没动。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "这个规矩我认得。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "十年前在朔州关外，你也是这么倒的。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯。"
    "霍山伸手把碗端起，又放回原处，没喝。"
    "他的拇指按在领口那枚旧铜扣上，绳结磨得起毛。"
    "拇指压着那枚旧铜扣没松，扣面在灯底下泛出一点黄。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我姓霍，单名一个山字，朔州霍家行二。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "按老礼，该你报。"
    "沈锋袖口蹭过酒葫芦，擦了一下，又擦一下。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "沈。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "就一个字。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "老礼只说名，不说姓，你也只说了半个。"
    "霍山笑了一声，笑到一半咳住，抬爪背抵了下吻部。"
    "咳完他把掌摊开看了看，再收拢。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "行，扯平。"
    "伙计端来一只粗碗，先给霍山，再给沈锋续上。"
    "霍山那只碗沿有道裂，他自己翻出来看了一眼，照旧放正。"
    "他把九斤重刀横过来搁在桌上，刀尖对着自己胸口。"
    "过所压在刀柄旁，纸角那枚戳记冲着灯。"
    "沈锋的腰刀搁在桌里侧，刀尖朝内。"
    "角落那张桌，老客面前一碟咸豆，筷子头在袖口上抹了一下。"
    "他蘸了点酒，在桌面上划了半道，又抹掉。"
    "靠门的两桌散客停了筷子，有人回头看了一眼横在桌上的刀。"
    thug "低点声。"
    "说话声一层一层低下去，只剩碗沿磕桌的响。"
    "霍山指头扣着碗墩，敲到半路收住，没再接着敲。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "刀摆这儿，话摆刀边，你挑一样先接。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "碗空了再说。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我碗没空。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "那就先喝。"
    "霍山端起那只裂碗，仰头饮尽，碗底朝天放回。"
    "沈锋这才提壶，把空碗续满，壶嘴仍旧对着门。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "十年没见，你这里倒酒的次序一点没改。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "改了，壶把现在冲我。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "壶把冲我的时候是什么意思。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "你没赶上那时候。"
    "霍山又笑，这回笑完了没咳。"
    "他的拇指回到领口铜扣上，按住没松。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长的东西，就在这扣子底下。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "扣子底下是绳。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "绳底下是账。"
    "沈锋就着袖口又抹了遍葫芦，手上没停。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "账在柜上，铁掌柜的管。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你少装。"
    "伙计在门框边直了直身，耳朵转过来朝堂中。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我刀尖朝我自己，你那把朝里，这桌上没人欠谁的命。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "今晚没有。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "那明天呢。"
    "沈锋没答，端起自己那碗，喝了半口，放下。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "明天我先去后院搬酒。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "搬几坛。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "搬到你走为止。"
    "灯花爆了一下，霍山的影子在墙上晃了半寸。"
    "他低头看那只裂碗，指腹顺着裂缝摸了一趟。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "这只碗，先记我账上。"
    "伙计从门框边走过来，把裂碗收走，换上一只囫囵的。"
    "新碗墩在桌上，霍山没敲，手停在碗沿上。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "沈。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你报名那一个字，比十年前轻了。"
    "沈锋把斗笠往前推了半寸，压住桌角。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "酒喝快些，门要落闩。"
    "角落里的老客把碟底最后一颗咸豆捻起来，低头吃了。"
    "灯油烧下去半截，堂子里说话的人只剩两桌。"
    fv_spk_001 "徒弟还没回。"
    "看门伙计把这句话报给柜台，人就在空位后头站定，替宋青抹了一遍台面。"
    "空出来的位置上，抹布叠成方块，压着还没收的粗碗。"
    "霍山的拇指在领口铜扣上按了一下，松开。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "徒弟出去做什么。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "打酒。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "这个时辰打酒。"
    "沈锋袖口擦过葫芦，没接话。"
    "角落的老客往碟里添了新豆，筷子头在袖口上抹了两下。"
    fv_spk_002 "老位子。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯。"
    "老客蘸着碗里的酒，在桌面上画了半道痕，画完用手掌抹平。"
    "他的眼睛从霍山的刀上过去，又落在沈锋的斗篷上，停了一息。"
    "十年的杯碟还在原处，碟沿那一圈油渍没挪过。"
    fv_spk_002 "那位爷的刀，过所上几斤。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "九斤。"
    fv_spk_002 "重了。"
    "老客低头捻豆，不再接第二句。"
    "霍山笑了，笑完咳了一声，端碗喝了一大口。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "沈锋，你在这城里坐了几年。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "十年。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "坐得住。"
    "伙计把后门拉开半扇又掩上，门轴上过油，没响。"
    fv_spk_001 "街上没人。"
    "沈锋提壶给霍山的空碗续上，壶嘴照旧对着门。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "喝完这一碗，我落闩。"
    "霍山把碗墩在桌上，指头敲了两下，停住。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长十年前也这么坐过。"
    "沈锋的爪停在壶把上，缺爪的那一根收了收。"
    "角落的老客把咸豆碟往桌心推了半寸，没说话。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "先喝酒。"
    "灯花又爆了一下，霍山的影子缩回墙上，刀还横在桌面，刀尖朝他自己。"
    "伙计退回门框边站定，短尾巴贴着腿，不动。"
    "霍山端起碗，一口喝到碗底，碗沿碰了牙，响了一声。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "十年前他坐的就是这张桌。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "记下了。"
    "沈锋先给自己倒了半碗，壶嘴转回来对着门。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "过所上写着朔州关入册，刀九斤，人一个。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "他进了青隘，没出城。"
    "沈锋用袖口抹了下葫芦，搁回桌面。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "那年霜降后，街上查得紧。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "查什么。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "查人。"
    "霍山笑了一声，笑完咳了一下，爪按在桌沿。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "查到没有。"
    "沈锋没答，把碗里的酒喝了一口，碗空了才又提壶。"
    "角落的老客用筷子蘸了酒，在桌面画了一道，又画一道。"
    fv_spk_002 "黑水陂那晚，我在这。"
    "霍山的头转过去，没缺的耳朵先动。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "老丈见过我兄长。"
    fv_spk_002 "见过一回。"
    "老客低头捻了一颗咸豆，没接第二句。"
    "沈锋把帽檐往下压了半寸，肘抵住桌角。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "霍山，刀收了再说。"
    "霍山看了一眼横在桌面的刀，刀尖还对着自己胸口。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "刀是我兄长的。"
    "他伸手按住领口的旧铜扣，按了一下，松开。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "铜扣也是。"
    "沈锋的爪在桌面上停了停，缺爪那一根收进掌心。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "先收。"
    "霍山把刀提起来，收刀入鞘，一声。"
    "刀鞘横放回桌下，他摊开掌看了看，又收拢。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "沈锋，你是一壶春的老人。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "那年谁在柜上管账。"
    "沈锋没答，壶把转向自己，壶嘴还是对着门。"
    "伙计在门框边站直了些，短尾巴贴着腿。"
    "灯花又爆了一下，霍山的金眼在暗里看过来。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你知不知道。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "知道一半。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "哪一半。"
    "沈锋把空碗推到桌心，碗底朝天。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "他来的那一半。"
    "霍山的手停在鞘上，没动。"
    "角落的老客把咸豆碟又推了半寸，停在两桌中间。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "走的那一半呢。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "喝完这壶。"
    "伙计把门拉开半扇，看了看街，又掩上，落了闩。"
    "霍山自己提壶倒满，碗墩在桌上，指头敲了一下，停住。"
    "沈锋拎起壶，在那只满碗旁边又摆了一只空碗。"
    "霍山盯着那只空碗。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "谁的。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "老位子。"
    "角落的老客筷子头在袖口上抹了抹，没抬头。"
    fv_spk_002 "十年了，这张桌没挪过。"
    "霍山没接话，拇指按上领口的铜扣，按了一下，又按了一下。"
    "沈锋看见了，壶嘴仍对着门。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "客官，你坐哪边。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "老位子。"
    "霍山笑了一下，笑到一半咳了，咳完把重刀往桌心推了半寸。"
    if WIRE_QA:
        $ renpy.pause(0.8, hard=True)
        $ _wire_shot("ch02_tail.png")
        $ renpy.quit()
    jump vn10_ch03

label vn10_ch02_a:
    jump vn10_ch03

label vn10_ch02_b:
    jump vn10_ch03

label vn10_ch02_c:
    jump vn10_ch03

# ---------- Ch03 ----------
label vn10_ch03:
    $ vn3_bgm("emotional")
    scene bg vn10_da_tang_xi_jiao_san_zuo  # asset-inject:bg
    # CG: CG04《额前旧疤》：两只酒碗隔空对齐，两道眉骨旧疤同一位置
    "堂里只剩两桌，角落酒客的碗沿碰了一下桌面，又静了。"
    "霍山的没缺耳朵朝门那边扫过一遍，收回来，落在沈锋脸上。"
    call vn10_cg_mount_cg04  # CG 挂载: cg04
    "他把重刀从桌沿挪开半尺，刀尖仍旧对着自己胸口。"
    $ vn3_focus("huojun", "angry")  # asset-inject:focus
    huojun "沈锋，我把话摆桌上了。"
    "沈锋没抬眼，袖口在酒葫芦上擦了一下，又一下。"
    $ vn3_focus("huojun", "sad")  # asset-inject:focus
    huojun "霜降后第三日，年年这个位子，我问过掌柜的。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "十年了，你等我兄长，还是等查你的人。"
    "沈锋把葫芦放下，壶没提，碗也没动。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长的刀断在黑水陂，人没回来。"
    "霍山拇指按住领口的铜扣，指节泛白，又松开。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "那晚你也走了陂，过所上写得明白。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你来讲，我不催。"
    "沈锋坐直了些，背不靠墙，两只手摆在桌面上。"
    "他的蓝灰眼从葫芦上抬起来，先落在那口重刀上，再看回霍山的金眼。"
    "腰刀还在鞘里，搁在桌角，刀尖朝内。"
    $ vn3_focus("shenfeng", "angry")  # asset-inject:focus
    shenfeng "嗯。"
    "他把斗笠往前推了半寸，压住桌角，遮了半张脸。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "一个嗯字，十个人命，你倒省话。"
    "霍山笑了一声，笑到一半咳住，左手在桌沿底下攥紧又摊开。"
    "他摊开掌看了一眼，虎掌垫上的旧茧，再收拢。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我不是来动手的，今天不动。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我带刀进城，是让人看见我到了。"
    "沈锋的爪尖在碗沿搭了一下，没提壶。"
    "酒葫芦空的，擦了三遍还是空的。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你也姓沈，这事掌柜的不知道。"
    "角落酒客换了姿势，凳脚在地板上响了一声。"
    "沈锋的耳朵动了动，又压平，尾巴在凳边收住不动。"
    $ vn3_focus("shenfeng", "sad")  # asset-inject:focus
    shenfeng "接着说。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "十年前朔州关册上三个人，回来两个，走陂那条路的只有你和我兄长。"
    "霍山把铜扣终于解开，掏出一枚旧铜扣，放在桌面，推到两碗中间。"
    "铜扣上磨得发亮，边上有一道新磕的口子。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "这是我兄长的，陂边拾的。"
    "沈锋没去碰铜扣，先看那道口子，再看扣背的刻痕。"
    "看完，他把袖口搭回葫芦上，继续擦，一下，一下。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你擦那葫芦，是我兄长当年送你的那一只。"
    "沈锋的手停了。"
    "停了半息，又接着擦，壶把慢慢转向自己，壶嘴对着门。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "碗空了，我才提壶。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "那就说到天亮。"
    "霍山把铜扣收回领口，双手压回桌沿。"
    "大堂的灯芯爆了一下，角落酒客把最后一口酒喝完，朝柜台那边招手结账。"
    "看门伙计过去收碗，路过西角时放慢了半步，又走开。"
    "沈锋把擦净的空葫芦扣回腰侧，两手收回，搭在膝上。"
    "他不躲那双金眼，也不先开口，就坐着。"
    "霍山指头抵着桌面，指节磕出一声，停住没续。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我等你先说话。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "壶嘴对着门，话也这么走。"
    "重刀在桌面上压着，木纹里那道旧划痕正卡在刀背下。"
    "沈锋左眉的旧疤在灯下动了一下，是他在看铜扣刚才放过的位置。"
    "他不解释，不倒酒，也不起身。"
    "话头在霍山手里，他把九斤的刀往前挪了半寸，当作开口。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "先说人，再说刀，最后说陂。"
    "沈锋的爪尖在膝上收拢，搭成半拳，停在原处。"
    "灯芯又爆了一下，他把斗笠再压半寸，只露吻部那圈银毛。"
    "等着霍山下一段话落地。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长死在青隘，霜降后第三日。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "那年也是这个日子，你坐在西角。"
    "沈锋提壶，往霍山碗里倒酒，倒到七分停手。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "喝。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "先回话。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "人死了十年。"
    "霍山的拇指按在领口铜扣上，按住不放。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "十年，你一年不落，坐同一个位子。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "老位子。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "老位子祭谁。"
    "沈锋不答，拿袖口擦酒葫芦，一下，又一下。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我查过旧册，那年进城的刀客七个。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "走了六个，剩下那个没出城门。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你认得他。"
    "碗里的酒面晃了一下，是霍山的手指在桌沿敲。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "认得。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "他杀了我兄长。"
    "沈锋擦葫芦的手停了，葫芦口对着灯。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "他没出城，因为他也死了。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "谁动的手。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "我说到这儿。"
    "霍山笑了，笑完咳了一声，掌垫拍在桌上。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "一夜之期是你定的，天亮前把话说全。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "天亮前，我会说全。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "后半句呢。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "你也留了后半句。"
    "重刀横在桌上，刀尖对着霍山自己胸口，他没去动它。"
    "沈锋把壶放回原处，没往人那边偏。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "今晚有人要来杀你。"
    "霍山的耳朵扫了一下门口，缺角的左耳动了动。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "几个。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "两个，带铁棍。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你怎么知道。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "后巷有人问过路，问的是一壶春后门。"
    "霍山摊开掌看了看，又收拢。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "那你是护我，还是等他们动手。"
    "沈锋提壶，给自己倒了半碗，没喝。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "天亮前不动手。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "他们要动手呢。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "那是他们的事。"
    "灯芯短了一截，桌上两道影子压在一起。"
    "霍山把碗墩在桌上，指头敲了两下，停在第二下。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "先动手还是先说清，你挑一样。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "等天亮。"
    "沈锋把斗笠往前推了半寸，压住桌角。"
    "两只碗并排摆着，一满一半，谁也没再碰。"
    "霍山把碗推过桌面半尺，停在壶边。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "满的，喝。"
    "沈锋没接，把自己那半碗又推回去一寸。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "你先。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "这酒是我买的。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "钱我压壶底了。"
    "霍山低头看了一眼，壶底下果然压着几枚铜钱，码得整齐。"
    "他伸出爪子把钱拨出来，又推回沈锋那边。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "十年前你也不让我付账。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "十年前我没押刀。"
    "霍山笑了半声，咳了一下，端起自己那半碗，一口见底。"
    "他把空碗墩回桌上，指节在碗沿敲了一下。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "现在轮到你满着。"
    "沈锋提起壶，壶把转回自己手边，人没挪位子。"
    "他往霍山那只碗里续了半碗，自己那碗没动。"
    "霍山盯着那半碗新酒，没碰。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你倒了又不喝。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "酒在，人不急。"
    "帘子外头有脚步声，停在两步远，没进来。"
    "看门伙计隔着布帘站着，爪子搭在帘框上，一动不动。"
    "堂内灯芯爆了个小花，两只碗的影子又叠回去。"
    "霍山的没缺那只耳朵朝帘子那边偏了偏，又转回来。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "外头有人。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "伙计。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "伙计听什么。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "听灯灭不灭。"
    "霍山摊开掌看了看，收拢，把碗又往沈锋那边推了推。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "喝了它。"
    "沈锋用缺了一根爪的那只手按住碗沿，没推回去。"
    "两只碗在壶两边停着，一满一满，谁也没端。"
    "灯花又爆了一下，帘外的影子晃了晃，退半步，站定。"
    "沈锋提起壶，给自己那只空碗倒了半碗，酒线压得很细。"
    "壶嘴始终对着门，壶把转向自己。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "你兄长的事，说到哪了。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "朔州关的过所，册上有他名字。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "出关那日之后，再没人见过。"
    "霍山拇指按住领口的铜扣，按了两下，松开。"
    "铜扣磨得发亮，扣鼻处有一道旧裂。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯。"
    "他端起碗喝了一口，碗底重新落在桌上，没有声音。"
    "帘外的影子又挪了半步，脚步压得很轻，踩在门槛外那块松砖上。"
    "松砖响了一声。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "外头那位，听过这声没有。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "听过。"
    "沈锋用袖口擦了擦酒葫芦，擦到第三下停住。"
    "葫芦口的木塞换过新的，塞边一圈酒渍。"
    "他把葫芦立在壶旁边，塞口朝里。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "十年了。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你在这儿坐了十年，我兄长在这城里没了十年。"
    "沈锋没接话，把斗笠往前推了半寸，帽檐压住桌角。"
    "灯芯矮下去，两只碗的影子挨在一处。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "册子我看了，关吏换了三任，笔迹对不上。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "能对上笔迹的人，在青隘。"
    "沈锋伸出缺爪的那只手，指尖在桌面上敲了一下，停住。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "掌柜的账，十年一笔没落。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "每年霜降后第三日，我在西角，账上一行。"
    "霍山的没缺那只耳朵动了动。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "今年那行呢。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "写了。"
    "帘外的影子直起身，布帘掀开一条缝，又落回去。"
    "看门伙计的爪子从帘框上收了回去。"
    "霍山把碗墩在桌上，指头敲两下，停住。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "外头这位，是你叫来的。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "不是。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "他比约定早了一日。"
    "霍山笑了一下，笑到一半咳了，咳完把腰间重刀的刀柄往怀里正了正。"
    "刀柄缠的旧布条磨出了毛边。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "早一日。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "早一日是来送信，还是来送人。"
    "沈锋把壶提起来，往霍山那只满碗边上又添了一点，酒面齐到碗口。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "喝了它再说。"
    "霍山端起碗，一口见底，碗墩回原处，碗底压住了桌上一角旧账纸。"
    "账纸一角盖着一壶春的戳，戳边磨花了。"
    "沈锋看了一眼戳记，又看了一眼纸角，把纸从碗底抽出来，折成两折，压回壶底下。"
    "帘外的脚步声绕向后门那边，一步一步，不急。"
    "灯芯只剩一豆，两只碗，一空一空。"
    "沈锋用袖口把空葫芦又擦了一下。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "后门那条巷，通车马店。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我认得。"
    "霍山起身，重刀解下来横抱在臂弯，刀尖朝自己胸口。"
    "他走到帘边停下，没掀帘。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你坐这儿。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "老位子。"
    "霍山掀帘出去，帘子落下，晃了两晃，停住。"
    "沈锋把两只空碗摞起来，碗沿对齐，摆在壶旁边。"
    "灯芯爆了最后一下，灭了。"
    "黑地里只剩那只冲着门的葫芦，轮廓留着一线。"
    "柜台后头传来算盘珠响，三颗，停住。"
    jump vn10_ch04

# ---------- Ch04 ----------
label vn10_ch04:
    $ vn3_bgm("night")
    scene bg vn10_zhang_fang  # asset-inject:bg
    # CG: CG05《说书试探》：台上折扇与扣碗话本，台下两桌一满一浅
    "账房里一盏油灯，灯芯结了花，没人剪。"
    "柜台后头搬来的旧桌摆不正，桌腿下垫着半块砖。"
    "沈锋靠门坐着，霍山占了对面，两人中间搁着一只空坛。"
    call vn10_cg_mount_cg05  # CG 挂载: cg05
    "坛子是酒窖里起出来的，泥壳敲掉一半，封口的红布还剩一角。"
    "沈锋拿袖口擦了擦坛肩上的泥，擦出当年刻的一道横痕。"
    $ vn3_focus("shenfeng", "angry")  # asset-inject:focus
    shenfeng "霜降后第三日。"
    $ vn3_focus("huojun", "angry")  # asset-inject:focus
    huojun "我记得。"
    "霍山伸手把坛子转了半圈，让那道横痕对着自己。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "埋的时候你说的，旧债结清那天喝。"
    $ vn3_focus("shenfeng", "sad")  # asset-inject:focus
    shenfeng "嗯。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "债清了没有。"
    "沈锋不答，把腰间的酒葫芦解下来，放在坛子旁边。"
    "葫芦是空的，他拿袖口又擦了一遍。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我问你话。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "账在酒窖那头，你自己翻过。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我翻的是纸。"
    "霍山拇指按住领口的铜扣，按了一下，松开。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "纸上的数对得上。我兄长那一条，对不上。"
    "沈锋抬眼看灯，灯花又结了一层。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "你今夜进的后门，不是前门。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "前门有人看着我进。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯。"
    "霍山把重刀从背后解下来，横放在桌沿，刀尖朝自己胸口。"
    "桌面被压得吱了一声，垫脚的砖挪了半寸。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "刀先放下。话说前头。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "我的在鞘里。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我知道它在鞘里。"
    "沈锋起身，从架上取了两只粗碗，一只放在自己面前，一只推过坛子。"
    "他拍开坛口剩下的红布，泥屑落在桌面上，他用掌背扫到桌角。"
    "酒气涌出来，是十年前那种带土腥的浊酒。"
    "霍山低头闻了闻，没伸手。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "先动手，还是先喝。你选。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "坛子开都开了。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "那是我的话没说完。"
    "沈锋提坛倒酒，酒线细，倒了自己那碗的七分。"
    "他把坛嘴转过来，对着霍山那只空碗，停住。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "债分两种。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "说。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "一种钱能记，一种记在别处。"
    "霍山笑了，笑到一半咳了一声，咳完接着笑。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长记在哪一种。"
    "沈锋把坛子放下，坛底磕在桌面上，一声。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "喝完这碗，我领你去故纸房。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "故纸房里有什么。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "半页名录，一支笔迹。"
    "霍山盯着那只七分满的碗，碗里的酒面晃了晃，平了。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "这碗算什么。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "算你兄长那一份。"
    "灯花爆了一下，屋里亮了一瞬又暗回去。"
    "霍山抬手端碗，端到一半停在半空。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "喝了他的份，旧约就完了。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "旧约完不了。埋坛的人是你我两个。"
    "霍山把碗放回桌面，没喝，碗底转了小半圈才停住。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "那约里还剩什么。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "剩下的这半坛。"
    "沈锋把坛口用那角红布重新搭上，布角垂在坛外。"
    "他把自己那碗端起来，没喝，搁在灯下。"
    "两只碗一满一浅，中间隔着半坛土腥的酒。"
    "门外传来伙计上闩的动静，一声，又一声。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "先喝，后动手。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "动手的事，天亮再说。"
    "霍山的没缺的那只耳朵朝门那边扫了一下，又转回来。"
    "他端起碗，一口饮到一半，把碗墩在桌上，指头敲了两下，停住。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "酒是你当年挑的。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "你兄长挑的。"
    "霍山摊开掌心看了看，又收拢，握回碗上。"
    "灯芯的花更大了，沈锋伸手把灯剔亮了些。"
    "半坛酒立在两只碗中间，红布角垂着，没动。"
    "说书台上，苏三醒木一放，折扇一开。"
    $ vn3_focus("sujingyan", "angry")  # asset-inject:focus
    sujingyan "列位，霜降已过，苏某这本新话，今晚开个头。"
    "台下稀稀落落十几张桌，灯油味压着酒气。"
    $ vn3_focus("sujingyan", "sad")  # asset-inject:focus
    sujingyan "这本书记一位过路人，一身旧斗篷，一口旧刀，进了一间旧酒铺。"
    "书名没报，扇子先摇了两下，尾尖的白毛在灯下扫过台沿。"
    "沈锋坐在西角老位子，斗笠推上半寸，压住桌角。"
    "他拿袖口一下一下擦酒葫芦，擦完立在桌沿，没开塞。"
    "角落那张桌，碟里咸豆齐齐一圈，杯碟的位置跟十年前一个样。"
    "老周筷子头在酒里蘸了蘸，在桌面画了半道。"
    "半道没画完，他用袖口抹了，低头捻豆。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "列位，话说那夜，铺里两只碗，一满一浅。"
    "苏三掌心一拢，扇子合上了。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "满的那碗，是旧礼，扣碗为号，扣的是十年前的旧人。"
    "台下有人抬头，又有人低头斟酒。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "书钱照旧，一晚三文，听一段，算一段。"
    "柜台后铁掌柜把三枚钱压进钱匣，链子响了一声。"
    "沈锋没抬头，把壶提起来，往霍山碗里续了半碗。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "台上说的是谁。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "说书的饭碗，别戳。"
    "霍山的拇指按在领口铜扣上，按了按，松开。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "扣碗为号，这话本里的扣，跟你这碗里的扣，是不是一个扣。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "喝你的酒。"
    "霍山笑了半声，端碗饮尽，又把空碗墩回桌上。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我这碗扣着，算数。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "酒算数，账另算。"
    "苏三在台上又开扇，扇面朝台下扫了一圈。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "列位，旧礼的规矩，苏某也是听来的。扣碗的人不说话，碗扣着，事就压着。"
    "他把扇子拢到掌心，扇骨抵着桌沿，话慢了半拍。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "至于碗底下压的是什么，书里下一段才有，书钱也在下一段。"
    "台下一桌酒客笑出声，铜钱丢上台，落在醒木旁边。"
    "苏三捡起钱，报数仍是台上腔。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "三文，收讫，记账。"
    "老周在角落把碟底朝天，看门伙计过去添了半碟咸豆。"
    "伙计顺嘴问了一句。"
    fv_spk_001 "老先生，扣碗的规矩，真有这讲究。"
    "老周捻豆的手停了停。"
    fv_spk_002 "有。碗一扣，人不认人，只认碗。"
    "他说完低头，不再接第二句。"
    "沈锋的耳朵朝那边偏了一下，又摆回来。"
    "他提起壶，给自己倒了一碗，壶把转向自己，壶嘴对着门。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你倒酒，壶嘴从来不冲人。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "规矩。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "哪家的规矩。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "酒桌上的规矩。"
    "霍山把重刀往桌里推了半寸，刀尖仍朝自己胸口。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "好，今晚只谈酒。天亮了，再谈别的。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯。"
    "台上醒木一响，折扇重新展开。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "列位，接着说。那路人进了铺子，掌柜的没问来路，先问一句，喝酒还是喝茶。"
    "灯芯爆了个小花，苏三用手背拂了拂台面。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "路人说，喝酒。掌柜的说，酒有价钱，话也有价钱，先付哪一样。"
    "西角桌上，沈锋把三枚书钱压在壶底下，压得平平的。"
    "老周眯眼看了一眼那三枚钱，又低头捻豆。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "书钱你也付。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "听人说我自己的事，不能白听。"
    "霍山笑出声，咳了两下，又端起续满的碗。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "那我这份，记谁账上。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "记我账上。"
    "他伸手把霍山的钱压到自己那三枚底下，五枚叠成一摞。"
    "台上扇子摇着，老周把筷子头又蘸了蘸酒。"
    "这回他在桌面画了整道，画完，没抹。"
    "半坛酒还在两只碗中间，红布角垂着，壶嘴对着门。"
    "沈锋拿袖口擦了擦空葫芦，塞紧，立在桌沿。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "列位，今晚这一段，说到碗扣上为止。明晚三文，接着开。"
    "台下人陆续起身，板凳腿刮着地，响成一片。"
    "霍山把碗往桌心挪了半寸，指头在碗沿敲了两下，停住。"
    "坛泥没碰，红布角还垂在那儿。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "半坛封着，你搁到哪天。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "搁到能开封那天。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "哪天算能。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "到了就知道。"
    "霍山笑了一下，摊开掌看了看，又收拢。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "十年了，你说话还是这么省。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "省下来的，都在坛里。"
    "老周在角落把咸豆碟转了半圈，筷子头搁上碟沿。"
    "苏三抱着话本下台，折扇合着，走到桌边站定。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "沈爷，霍爷，苏某那段，可有说岔的地方。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "岔了三处。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "哪三处。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "年份，人名，还有结果。"
    "苏三的尾尖拍了拍腿侧，扇子在爪里攥紧了些。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "前三处好改。结果那处，苏某是照旧名录写的。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "名录也错。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "那正本在哪儿。"
    "霍山没接这句，端起碗把残酒喝净，碗底朝天搁下。"
    "沈锋提起半坛，掂了掂，坛身往自己这边转了转。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "先吃饭，再谈正本。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我进门到现在，只闻见酒气。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "后厨有面。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "几碗。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "两碗，外加一碟豆。"
    "角落的老周咳了一声，慢悠悠开口。"
    fv_spk_002 "豆是我桌上的，别惦记。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "老丈十年坐一张桌，豆也腌了十年。"
    fv_spk_002 "腌年头长，才有嚼头。"
    "老周低头捻了一颗豆，没再接第二句。"
    "苏三把话本搁在桌角，折扇抚平了两回折角。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "明晚要接着说，苏某总得先把岔的三处圆上。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "圆不了的就空着。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "空着听众不依。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "让他们不依去。"
    "苏三笑了一下，扇子又开了半扇，随即合上。"
    "沈锋把壶提起来，倒尽最后一线酒进霍山的碗。"
    "空壶在爪里翻了个面。"
    "他把壶倒扣在灯下，壶底朝上，对着灯火。"
    "壶底有一行刻字，笔画浅，磨得只剩半截。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "这壶哪来的。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "你兄长搁在我这儿的。"
    "霍山的拇指按上领口铜扣，按了一息，松开。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "刻的什么。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "你自己念。"
    "霍山凑近灯，金眼眯起来，一个字一个字地认。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "朔字底下还有俩字，磨平了。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "第三个字在。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "哪个。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "归。"
    "霍山直起身，指头又落回碗沿，敲了两下，这回敲得重。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "归哪儿。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "壶上没写。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你写了十年也没写。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "记下了。"
    "老周把碟底朝了天，朝柜台方向抬了抬手。"
    "看门伙计跑过去，添了一碟新的咸豆，端得稳。"
    "苏三站了一会儿，把话本收进袖里。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "壶底这行，苏某能写进明晚的书里么。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "写朔字，别写归字。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "为什么。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "归字还没到时候。"
    "苏三点头，扇骨在掌心磕了一下，转身回台后去了。"
    "霍山把倒扣的壶拿起来又放下，还是壶底朝灯。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "壶留你这儿，字我记住。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "记住了就好。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "面什么时候上。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "我这就去叫。"
    "沈锋起身，斗笠往前推了半寸，压住桌角，往柜台走。"
    "霍山独坐，碗沿上指头又敲了两下，停住。"
    "老周往他桌上瞥了一眼，把新碟的咸豆拨了三颗到自家碟里。"
    fv_spk_002 "先垫垫。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "多谢老丈。"
    fv_spk_002 "垫了面就有得等。"
    "霍山摊开掌看了看，收拢，把碗又挪回桌心。"
    "半坛酒立在他手边，红布角垂着，壶底那半个归字还朝灯。"
    "霍山坐着没动，半坛酒的红布角让门风掀了一下又落下。"
    "角落那张桌上，老周捻起一颗咸豆，丢进碟，没吃。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "老丈，这店开了多少年。"
    fv_spk_002 "记不清。"
    fv_spk_002 "豆子碟倒是十年没换过地方。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "十年，人换了几个。"
    fv_spk_002 "柜台后头一个看账的，灶上烧火的那位，门边守着伙计，三处都有人。"
    "老周说完低头捻豆，不再接第二句。"
    "霍山拇指按了按领口的旧铜扣，扣面磨得发亮。"
    "后厨帘子响了一下，伙计端着托盘出来，先奔柜台，再折向西角。"
    fv_spk_001 "沈爷的面。"
    "托盘上一碗面，两只空碗，一壶酒。"
    "伙计把面放下，碗摆齐，退了半步，等霍山动筷。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "放着。"
    "伙计应了一声，退回柜台。"
    "霍山没动筷子，先把重刀往桌里挪了半寸，腾出面碗前的位置。"
    "沈锋从柜台绕回来，手里拎着自己的酒葫芦，袖口擦了一下葫芦口。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "面凉了就不好吃。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长当年也这么说。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "看着门口。"
    "霍山这才拿筷，挑了一筷子，没吹，直接入口。"
    "吃了几口，把筷子搁在碗沿，抬头。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "朔州关的册子上记着我的刀，九斤。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "记得。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "记你那把没有。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "旧账上没有我。"
    "霍山笑了一声，咳了半下，又拿筷。"
    "沈锋坐下，提壶给他那只空碗倒酒，酒线压得很稳，倒到八分停。"
    "倒完壶把转向自己，壶嘴对着门。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我不劝你喝。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "你喝你的。"
    "霍山端碗一口干了，碗墩回桌上，指头敲两下，停住。"
    "老周在角落里蘸了酒，在桌面上画了半道横痕，停住没画完。"
    "沈锋的视线扫过那半道痕，没说话。"
    "老周用袖口把痕抹了，捻豆。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "霜降后第三日，我到了青隘，先去的陂上。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "水退了。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "退了，石头缝里还卡着半只草鞋。"
    "沈锋拿起葫芦，擦了一下，放下。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "哪年霜降。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "十年前。"
    "沈锋没接，把自己面前那只碗推到霍山手边，又摆了一只空碗在自己面前。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "边吃边说。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "面都坨了。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "坨了也是面。"
    "霍山低头又挑了一筷，嚼得慢。"
    "门帘掀起，进来两个散客，抖了抖身上的暮气，被伙计引到东边桌上。"
    "霍山的没缺的耳朵先扫了一下，认出是寻常脚夫，才把耳朵转回来。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "人多了。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "过路的，住一晚就走。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "那我把话留着。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "留到后头。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "后头是多后。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "灯灭之前。"
    "霍山把碗底最后一口汤喝了，碗墩桌，没再敲。"
    "沈锋给他续了酒，自己那碗没动。"
    "老周把碟里的咸豆数了数，还剩四颗，没添。"
    fv_spk_002 "沈锋。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "不急。"
    fv_spk_002 "十年前的咸豆，比现在咸。"
    "沈锋看过去，老周低头捻豆，不再接。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "老丈也在陂边住过。"
    fv_spk_002 "住过。"
    "老周捻完那颗豆，把筷子头在袖口上抹了抹。"
    fv_spk_002 "水来那晚，狗叫了一整夜。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "狗呢。"
    fv_spk_002 "第二天就不叫了。"
    "霍山摊开掌看了看，收拢，掌心拍在桌面，很轻。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "狗叫，是有人先过陂。"
    fv_spk_002 "我听见的就是这么个动静。"
    "老周把碟子朝门边推了半寸，起身去柜台结账。"
    "沈锋把葫芦塞上，斗笠往前推了半寸，盖住桌面那圈酒渍。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "灯灭之前，你把十年前那晚从头说。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "从头。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "从你兄长出门那天。"
    "霍山按了按领口的铜扣，扣面在灯下亮了一下。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "那天他带了两坛酒走。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "回来的路上，坛子呢。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "一件都没回来。"
    "沈锋把自己那碗酒端起来，没喝，搁到霍山那只空碗旁边。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "两坛。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "两坛，坛底都封着红布。"
    "沈锋看了一眼手边那半坛酒的红布角，垂着，没动。"
    "柜台那头，老周数完铜钱，一枚一枚压在碟底下。"
    fv_spk_002 "沈锋，添豆。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "灶上还有。"
    "老周抱着碟回角落坐下，碟子摆回原位，杯碟的边对着桌沿。"
    "霍山的碗空了，他把碗口朝下扣了扣，确认干净，摆正。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "酒还有半坛。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "留着。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "留到什么时候。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "你说完。"
    "霍山笑了，这回没咳，金眼在灯下眯了眯。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "好，我喝一口，说一段。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "喝多少你定。"
    "沈锋提壶，给霍山那碗续到八分，壶放回原位，壶嘴仍对着门。"
    "门外的天暗透了，伙计过去把门闩落了一半，留半扇透气。"
    "霍山端碗，喝了一口，放下，指头在碗沿敲了一下，停住。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "出门那天是个晴日。"
    "灯芯挑过一回，光稳下来，照见两只碗一只壶。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "出朔州关那天是个晴日。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "过所报的是贩皮货，连车三辆，赶骡的掌鞭有四个，账房跟着一人。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "账房是谁。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长。"
    "霍山把碗往前推了半寸，没喝。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "第三日到黑水陂，渡口收船早，摆渡的老头说船底漏了，得修一夜。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "修一夜，第二天晌午才开。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "随他去。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "岸上就一间车马店，我们歇那儿。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "半夜有人敲门，穿号衣，说渡船提前修好，趁夜里凉快好赶路。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "号衣是什么样。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "蓝底白字，字我记不全，头一个像渡字。"
    "沈锋拿袖口擦葫芦，擦了两下，停手。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "黑水陂没有蓝底号衣。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我后来问过，渡口的人说那晚没人去敲门。"
    "霍山摊开左掌看了看，再收拢。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我睡在外间，兄长睡里间。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "开门的是兄长。"
    "灯花爆了一声，伙计在柜台后头停了算盘，又拨下去。"
    $ vn3_focus("huojun", "surprised")  # asset-inject:focus
    huojun "我是被响动惊醒的，外间的桌翻了，灯灭了。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我摸刀，刀不在。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "刀搁哪儿睡的。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "床脚，够不着的地方，那晚有人先一步收走了它。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我追出门，巷子里没灯，跑丢了两回，最后追到陂边。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "水里有个黑影，扑下去，没够着。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "再回头，店里火已经起来了。"
    "沈锋给霍山的碗续了半碗，壶嘴仍对着门。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长没抬出来。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "官册上写的是失火，殁一人，账房货款无着。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "货呢。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "三车皮货，第二天一辆都不剩，车轴都没找着。"
    "霍山笑了一下，咳了两声，端碗压下去。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "查案的来过，画了图，问了三句话，走了。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "捕头是谁。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "换了几任，我记不清最后一任的姓。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "知道了。"
    "沈锋把斗笠往前推了半寸，压住桌角。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我找了十年，从朔州找到青隘。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "线索只有一截，当年渡口老头临终捎的话，说那蓝号衣的人，往后常在青隘出没。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "名字。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "没名字，只说腰上挂一枚铜扣，见人先摸扣子。"
    "霍山拇指按在领口铜扣上，按住没动。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "这扣子是你兄长的。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "他贴身戴的东西，落在我手里。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我挂上它，是想让认得这扣子的人，自己来找我。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "十年，没人认。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "到这个月，认了。"
    "沈锋的爪停在葫芦上，没擦。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "谁。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "前夜，长街南头，一个穿灰袍的兽人撞了我一下，指头在我领口捻过铜扣。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我回头，他往一壶春这条街走。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "独眼。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我没看清脸，但我看清了，他左手掌垫上有烫疤，老烫疤。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "当年那夜里间，灯是被人掌心按灭的。"
    "角落那桌传来碟子磕桌的轻响，老周没抬头，捻着咸豆。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "你今夜进一壶春，不是冲我。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "也是冲你。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "撞我的人进了这条街，这条街你熟。"
    "沈锋把葫芦塞好，搁在壶边，刀仍横在桌沿，刀尖朝内。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "那截旧名录，角落的这只喝十年了。"
    "霍山的没缺的耳朵朝角落扫过去，老周捻豆的手停了一停。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "名单上有蓝号衣的人。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "有，也可能没有。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "十年前他在这张桌上画过一回，画完抹了。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你问他。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "他答完就睡，你等。"
    "角落的鼾声换了个调，半息后又接上原调。"
    "沈锋提壶，把自己那碗倒满，没劝。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "前夜他往一壶春走，今夜他没来。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "他在等什么。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "等你看完名单。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "名单在你手里。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "在他手里。"
    "霍山的碗墩在桌上，指头敲了两下，停住。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你信他。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "我信他睡了十年没挪过那张桌。"
    "霍山摊开双掌看了看，收拢，按回刀柄。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "好，我等他睡醒。"
    "灯花又爆一声，伙计过去挑灯，门闩那半扇漏进来一线夜风。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "沈锋，还有一件事。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "说。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "那夜我扑下水，呛了陂水，上岸时手里攥着一样东西。"
    "霍山从怀里摸出一个油布小包，搁在桌上，推到两人中间。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你先看，看完再告诉我，认不认得。"
    "沈锋看了油布一眼，没伸手。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "戳记朝上。"
    "霍山解开布角，一截断掉的木质号牌露出半边，边角有烧痕。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "翻过来。"
    "牌背的戳记在灯下露出，一个渡字，缺了下半。"
    "沈锋的爪指在那缺角上停了停，收回，拿袖口擦葫芦。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "这牌子我见过。"
    jump vn10_ch05

# ---------- Ch05 ----------
label vn10_ch05:
    $ vn3_bgm("tension")
    scene bg vn10_ba_tai_nei_ce  # asset-inject:bg
    # CG: CG06《对簿柜台》：柜台账本与围裙口袋，打手棍梢压地
    "柜台后的布帘掀开，铁掌柜走出来，围裙角搭在手上。"
    "他身后跟着一个虎纹短打的壮汉，铁棍竖在身侧。"
    $ vn3_focus("qiantong", "angry")  # asset-inject:focus
    qiantong "沈爷用得好酒，柜上忘了添。"
    "铁掌柜提围裙角擦了擦手，手在口袋上按了两回。"
    "打手进场先扫了一圈门闩的位置，棍梢在地板上点了两下。"
    call vn10_cg_mount_cg06  # CG 挂载: cg06
    "沈锋坐在老位子没动，壶嘴照旧对着门。"
    $ vn3_focus("shenfeng", "angry")  # asset-inject:focus
    shenfeng "添过了。"
    $ vn3_focus("qiantong", "sad")  # asset-inject:focus
    qiantong "柜上记着，沈爷十年，碗碗是足数。"
    "铁掌柜把账本从柜台里挪出来半寸，又往怀里收回去。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "只是今晚这账，多了几笔外头的。"
    "打手的棍尾压在脚边，话不带骂腔。"
    thug "沈爷，棍上见，还是账上见。"
    "沈锋拿袖口擦了一下酒葫芦，擦完搁回桌面。"
    $ vn3_focus("shenfeng", "sad")  # asset-inject:focus
    shenfeng "账上有我名字。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "有名字，就有去处。"
    "铁掌柜的笑放深了两分，指节在柜面上敲了一下。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷说笑了，柜上不留人，只留数。"
    "打手往前站了半步，握棍换手，家伙头压低。"
    "后门那边门轴响了半声，看门伙计把门拉开半扇，又掩上。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "后门通巷子，出去就是长街。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷脚快，赶得上关城门。"
    "他说完又擦了一遍手，账本往怀里挪了半寸。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "只是柜上的规矩，人走了，账就是认下了。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "走了就是认账，沈爷是老客，懂这规矩。"
    "沈锋看了一眼后门，又看了一眼桌上的空碗。"
    "他把壶往自己那边收了收，壶把转向自己。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "掌柜的，我这碗还没喝完。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "那沈爷喝完再算。"
    "打手退了半步，等在原地，棍尾不离脚边。"
    "看门伙计从门框边退回来，油壶别在腰后。"
    "他蹲下去，先擦铰链，再往门轴上滴油。"
    "门板吃透了油，落闩的时候没响。"
    "麻绳一截一截缠上闩尾，最后一道闩落下，他退回门框边站定。"
    fv_spk_001 "门落了。"
    "铁掌柜听完这句，围裙角又搭回手上。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷，后门是留着给您走的，闩是留着给别人看的。"
    "沈锋拨开壶盖，往空碗里倒了半碗，没劝任何人。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯。"
    "他把斗笠往前推了半寸，压住桌角。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "看账的记一笔，西角老客，久坐。"
    "柜台后头算盘珠子起落，拨得不疾不徐，响声断断续续透过来。"
    "打手的棍梢换了个方向，虚虚点着地。"
    "沈锋端起那半碗，喝到碗底。"
    "铁掌柜把账本往怀里挪了半寸，指尖在封皮上压平一道折角。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷，西角那桌的碗，柜上收了。"
    "沈锋的壶还提在手里，壶嘴对着门，没转回来。"
    "角落酒客的碗空着，人没动，尾巴搭在凳腿上。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "碗收了，人还坐着。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "坐着好，坐着柜上好记账。"
    "铁掌柜的手在围裙口袋上按了两回，按完又提围裙角擦手。"
    "口袋里那件硬物的轮廓没显出来，围裙布压得平。"
    "沈锋袖口在葫芦上擦了两回，没停手。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "掌柜的，我这碗是第三碗了。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "第三碗，记账。霜降后的客，柜上从不亏待。"
    "算盘珠子又响，一颗停住，再没拨第二下。"
    "打手往堂中挪了半步，棍尾压在脚边，换了个握法。"
    "家伙头低了下去。"
    "霍山的凳子在桌腿上磕了一下，人站起半截又坐下。"
    $ vn3_focus("huojun", "angry")  # asset-inject:focus
    huojun "掌柜的，我这壶还没见底。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "霍爷的壶，柜上记着，添。"
    "看门伙计从门框边退开半步，把门拉开半扇，又掩上。"
    "门轴上过油，没响。"
    "铁掌柜看着那半扇门合拢，笑放深了两分。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷，天黑了。城门早落，长街不清净。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "柜台上有热汤，后院有草料。您那匹马，柜上也记着。"
    "沈锋把壶搁回桌上，壶把冲着自己，壶嘴没往人这边偏。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "老位子。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "老位子也是租的位子。"
    "堂里静了一瞬，角落酒客的爪在桌面上收拢。"
    "打手前倾的站姿压得更低，棍梢离地一寸。"
    "沈锋倒了一碗，没喝，碗沿搁在桌面，刀鞘那侧的袍角拢了拢。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "掌柜的，你那口袋里按了两回的东西，先掏出来。"
    "铁掌柜的手停在围裙角上，没再按。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷说笑了，围裙口袋，装的是抹布。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "抹布是软的。"
    "算盘珠子一颗没响，柜台后头没人接话。"
    "打手的棍尾离了脚边，又落回去。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "柜上做的是酒账，不是别的账。"
    "铁掌柜把账本翻开，添了一行，笔停住，念出声来。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "外客一，久坐。"
    "念完把账本合上，往怀里一收。"
    "霍山的爪按在桌沿，指节上的毛立起来。"
    $ vn3_focus("huojun", "sad")  # asset-inject:focus
    huojun "久坐两个字，也值得记。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "霍爷，柜上连您今天喝了几碗都记，一视同仁。"
    "沈锋端起那碗，喝了一半，又搁回桌面。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "记吧。记到官面来对账那天。"
    "铁掌柜的笑没动，右眼旧疤那侧的眉抬了一下。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷，捕衙十日一巡，柜上的账回回对得平。"
    "他提围裙角擦手，转向堂中。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "天晚了，散客出门，老客留下喝汤。"
    "角落酒客站起来，凳脚在砖上刮了一声。"
    fv_spk_002 "汤我自己带。"
    "他从怀里摸出一小袋铜钱，压在桌上，数都没数。"
    "铁掌柜看了一眼那袋钱，没让人去收。"
    fv_spk_002 "十年的酒钱，一起结。"
    "铁掌柜的手在围裙口袋上又按了一回，这回按完，手没拿开。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "客走好走。"
    "角落酒客往外走，路过打手身边，没停步。"
    "打手的棍梢抬了半寸，又放下。"
    "门开，人出去，门掩上。"
    "堂里剩下四桌空凳和西角那一桌。"
    "沈锋把最后半碗喝干，碗底磕在桌面上。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "掌柜的，你站的位置，离后门七步。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷好眼力。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "不是眼力。十年了，你每年都站那儿。"
    "铁掌柜没接这句，抬手朝柜台后头。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "看门的，落闩。"
    "看门伙计没应声，人已经到了门边。"
    "第一道闩落了。"
    "第二道闩落了。"
    "最后一道闩落下，他退回门框边站定，短褐的下摆还在晃。"
    "打手挪到堂中偏西的位置，棍梢点了两下地。"
    "砖面没响，他站住了。"
    "沈锋把空葫芦擦净，挂回腰侧。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "上闩是防谁的，掌柜的。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "防夜风，防野狗，防长街上不三不四的。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "我算一个吗。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷是老客。老客睡柜台，柜上都添被褥。"
    "霍山把空壶推到桌心，壶把朝外。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "掌柜的，汤呢。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "灶上这就热。霍爷慢用。"
    "铁掌柜说完，人往柜台后走，绕开堂中那根立柱，绕开打手。"
    "走过去七步，站住，回身。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷，您那口刀，柜上代存一夜如何。"
    "沈锋的爪搁在刀鞘上，没握。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "刀不离身，掌柜的。这是规矩。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "柜上也有规矩。"
    "两句话撞上，谁都没抬声。"
    "算盘珠子响了一下，又停。"
    "打手的握法换了一回，家伙头压低，前倾的站姿没改。"
    "看门伙计从门框边走过来，把药罐搁在柜台角，没报话。"
    "罐口冒汽，布条搭在罐沿上。"
    "沈锋看着那罐汽。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "给谁备的。"
    "看门伙计耳贴后，没回话，退回门框边。"
    "铁掌柜拨了一颗算盘珠子。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "柜上常年备着，霍爷练拳磕碰，用得上。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我没磕碰。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "那便是沈爷用得上。"
    "沈锋把碗倒扣在桌上，斗笠摘下来，压在倒扣的碗上。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "汤不喝，觉不睡。天亮我就走。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "走好。柜上送您到门槛。"
    "铁掌柜说完这句，转身进了账房，账本夹在臂弯里。"
    "门帘落下，帘角还在晃。"
    "打手留在堂中，棍尾压在脚边，换了个握法。"
    "账房那边传出翻账本的声音，纸页一下一下，翻得不急。"
    "打手在廊下换手握棍，棍头朝下，换到左手，又换回右手。"
    "灯芯偏了偏，他围裙上一片暗渍颜色深了一层。"
    "霍山把椅子挪近半尺，膝盖顶着桌腿。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "他翻账翻给谁听。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "翻给我们听。"
    "沈锋袖口擦过酒葫芦，擦一下停一下，又瞥了眼账房门帘。"
    "看门伙计从门框边过来，把桌上冷掉的茶壶拎走，换了壶热的。"
    "他没跟回去，就站在桌边俯下身，声音压得很低。"
    fv_spk_001 "后门落了三道闩。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯。"
    fv_spk_001 "药罐在灶上。"
    "他说完退回门框边，站定，不动了。"
    "霍山捏着热茶碗，没喝，碗沿一圈白汽。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "天亮走，走哪边。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "长街。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "长街两头都有人。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "那就走中间。"
    "翻账本的手停了，堂里静了一瞬。"
    "停了约莫十息，又翻起来，比先前慢。"
    "打手在廊下把棍梢点了两下地，点完抬头看这边。"
    thug "沈爷，夜长。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "记下了。"
    thug "坐着腿麻。"
    "沈锋不接话，把葫芦塞好，推到桌角。"
    "霍山把茶碗放下，碗底磕在桌面上，一声。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "坐不坐是我的事。"
    "打手不再开口，棍尾压回脚边。"
    "账房帘子掀开一角，铁掌柜端着灯出来，账本没带。"
    "他把灯搁在柜台角上，提围裙角擦了擦手。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "夜里凉，柜上添个炭盆。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "不用。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷说笑了，客人的身子柜上记着。"
    "铁掌柜一只手在围裙口袋上按了两回，按完冲打手抬了抬下巴。"
    "打手退到廊子尽头，靠着柱子，棍横在身前。"
    "铁掌柜转身要回账房，走到帘边又停住。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "霍爷那碗汤，灶上温着。"
    "帘子落下来，帘角还在晃。"
    "账本又被翻开，纸页窸窣，翻得不急。"
    "霍山盯着那道帘子，尾巴扫了一下椅子腿。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "汤里搁了什么。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "不知道。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "喝不喝。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "不喝。"
    "沈锋把斗笠往前推了半寸，压住桌角，靠回椅背。"
    "灯芯又爆了一下，打手围裙上那片暗渍在灯下黑得发沉。"
    "看门伙计往灶膛添了块柴，火光从门帘缝里透出来一线。"
    "霍山学他，也靠回椅背，两只手掌摊在膝上。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "就坐到天亮。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "看着门口。"
    "账本声翻过一页，又停了。"
    "打手把铁棍换到左手，棍尾压在脚边的地上。"
    "沈锋拿起酒葫芦，用袖口一下一下擦葫芦口。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "他站了多久了。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "两刻。"
    "打手换回右手，家伙头压低了半寸。"
    thug "沈爷，掌柜的说，客走后门不碍事，走前门要登记。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "不急。"
    "沈锋把葫芦搁下，没有提壶，碗还是空的。"
    thug "掌柜的还说，登记要写实名，写来处。"
    "霍山的手指在膝上收了收，又摊开。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我不写。"
    thug "那我就记一笔，外客一，久坐。"
    "打手说完，退了半步，前倾的身子没直起来。"
    "沈锋看着自己那只空碗，右爪少的那根爪搭在碗沿上。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "碗空了。"
    "他提壶给自己倒了半碗，没给打手让，也没给霍山劝。"
    "打手看着那半碗酒，棍梢在地上点了两下。"
    thug "沈爷喝您的。"
    "门帘动了一下，看门伙计从帘缝里探进半个身子。"
    fv_spk_001 "后巷有人。"
    "打手的棍立刻横过来，横在身前。"
    thug "几个。"
    fv_spk_001 "一个。拄拐。"
    "沈锋喝完那半碗，碗口朝下扣在桌上。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "拄拐的走不动。"
    fv_spk_001 "他在墙根站着，不敲后门。"
    "打手看向门帘，又看回沈锋，家伙头压着没抬。"
    thug "我出去看看。"
    "沈锋把斗笠又往前推了半寸，帽檐盖过眼眶。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "去吧。"
    "打手掀帘出去，铁棍在门框上磕了一声。"
    "堂里剩下灶火声，还有铁掌柜在柜台后拨算盘的响。"
    "铁掌柜提围裙角擦了擦手，账本往怀里挪了半寸。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷说笑了，柜上哪来这么多讲究。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "我没说话。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "您没说，就是没意见。"
    "沈锋用袖口擦葫芦，一下，又一下。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "那拄拐的，柜上记着，回头一并算账。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "算谁头上。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "算客头上。"
    "铁掌柜笑不动，把笑放深了两分，低头去拨算盘。"
    "霍山朝柜台那边偏了偏耳朵，尾巴垂着没动。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "他记的是你。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "记十年了。"
    "后巷那头传来棍梢点地的声音，两下，停了，又两下。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "他没动手。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "墙根站着的，棍够不着。"
    "看门伙计掩上门帘半扇，退回门框边上，站着不动。"
    fv_spk_001 "拄拐的走了。往黑水陂那边。"
    "沈锋把葫芦塞好，揣进怀里，碗扣着没翻过来。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "黑水陂。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "随他去。"
    "灶膛里柴响了一声，火光矮下去半截。"
    "铁掌柜的算盘停了，一只手在围裙口袋上按了两回。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "夜深了，柜上要落闩。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "落吧。"
    "铁掌柜朝看门伙计抬了抬下巴，伙计过去落了第一道闩。"
    "第二道闩落下，门框震了一下，梁上灰簌簌掉了几粒。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "落了闩，我们算里头还是外头。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "算里头。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "那第三道呢。"
    "沈锋没答，把扣着的碗翻过来，推到桌角。"
    "第三道闩落下的声音隔着两道门传进来，闷闷的。"
    fv_spk_001 "落了。"
    "看门伙计解下缠在闩上的一截麻绳，走回桌边，缠上桌腿。"
    fv_spk_001 "沈爷，桌上缠着，别绊。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "绊不着。"
    "伙计点头，退到灶边去翻药罐，罐盖响了一下。"
    fv_spk_001 "药好了。趴着别动。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "谁的药。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "你的。"
    "霍山低头看了看自己肩上那道布条，布条没渗出新血。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我不用。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "趴着。"
    "霍山看了看沈锋，又看了看药罐，把椅凳往桌边挪近了些。"
    "打手从外头回来，铁棍换了手，棍身上沾了点墙灰。"
    thug "掌柜的，墙根没人了，地上有个布卷。"
    "铁掌柜的手从围裙口袋里出来，空着。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "搁柜台。"
    thug "沈爷，布卷上没戳记。"
    "沈锋看了那布卷一眼，先看两端，再看纸角，没伸手。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "柜上收着。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "柜上记着。"
    "铁掌柜把布卷压进账本底下，账本又往怀里挪了半寸。"
    "打手退到门框边站定，棍尾压在脚边，前倾的身子没动。"
    "灶上的药罐开了，伙计舀出一碗，搁在霍山手边。"
    fv_spk_001 "趁热。"
    "霍山端起来，闻了闻，吹了吹，一口一口喝完。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "苦。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "苦得对。"
    "灯芯烧短了，伙计过去挑亮，堂里的影子重新各归各位。"
    "沈锋掏出葫芦，又用袖口擦了一遍葫芦口，塞好，没喝。"
    "后巷方向再没声音，只有黑水陂那边隐约的水响。"
    "霍山把空碗递还伙计，两只手掌又摊回膝上。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "布卷上写的什么。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "没戳记的纸，柜上不会拆。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "他会。"
    "沈锋用袖口擦了擦空碗沿，把碗摞在自己那只碗上。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "拆不拆，明早柜上有账。"
    "铁掌柜的算盘珠子响了一串，停住，又响一串。"
    "打手看看柜台，看看沈锋，退了半步，站回原地等。"
    "伙计把药罐从灶上端下来，用布垫着，搁在架子最里层。"
    "伙计把布条在桌角绕了两圈，打了个死结，拽一下，试了试紧。"
    "沈锋用袖口又擦了一遍葫芦，塞好，压在碗旁边。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "门上几道闩。"
    fv_spk_001 "三道，都落了。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "油壶带着。"
    fv_spk_001 "在腰上。"
    "看门伙计退到门框边站定，短尾贴着腿，不动。"
    "打手把铁棍换到左手，棍尾抵在脚边的地面上，点了两下。"
    thug "沈爷，掌柜的让捎一句话。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "说。"
    thug "账清了就散，账不清，棍子认人不认客。"
    "沈锋把斗笠往前推了半寸，帽檐压到桌角。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "回去告诉他，棍子比账贵。"
    "打手没接话，棍梢离地半寸，又落回去。"
    "铁掌柜从柜台后绕出来，拎围裙角擦了擦手，另一只手在围裙口袋上按了两回。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷说笑了。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "账本带来没有。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "柜上记着，不敢离身。"
    "铁掌柜把账本往怀里挪了半寸，手仍按在封皮上。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷要看哪一页。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "霜降前七日。"
    "铁掌柜笑了两分，笑纹压着右眼那道旧疤。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "那一页记的是酒账。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "酒账也行。"
    "沈锋伸手过去，掌心朝上摊在桌面。"
    "铁掌柜没动，算盘珠子在柜台方向又响了一串。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "明早过账，今晚柜上不拆本。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "知道了。"
    "沈锋把手收回来，重新去擦葫芦，这一回擦的是葫芦底。"
    "打手往侧门挪了半步，进场时先扫了一眼门闩的位置。"
    thug "掌柜的，外头有人翻墙。"
    "伙计耳朵动了动，贴向门缝，半晌没出声。"
    fv_spk_001 "不是翻墙，是夜鼠。"
    "打手退回原位，棍尾抵地。"
    "沈锋把葫芦塞好，搁在桌沿，壶把转向自己，壶嘴对着门。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "徒弟守灶后，别出来。"
    "灶后没有回声，只有柴灰落了一层。"
    "铁掌柜提着围裙角又擦了一遍手，转身往柜台走。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷，夜里凉，柜上添一壶。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "不用。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "记在账上。"
    "沈锋提壶给自己倒了半碗，没让，也没推辞。"
    "碗沿碰着桌面，响了一声。"
    "伙计从门框边挪开，把门拉开半扇，又掩上，门轴没响。"
    fv_spk_001 "沈爷，巷口的灯笼灭了。"
    "沈锋端起碗，没喝，眼睛落在门缝那一线黑上。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "几时灭的。"
    fv_spk_001 "刚灭。"
    "打手的握法换了，家伙头压低，前倾半寸。"
    "沈锋把碗放下，袖口又去擦葫芦，擦得很慢。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "掌柜的，你的人在巷口。"
    "铁掌柜在柜台后拨了一颗算盘珠子，没抬头。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "柜上的人都在店里。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "不忙。"
    "伙计解下缠闩的麻绳，扯了一截，绕在自己手腕上。"
    "沈锋把葫芦塞进怀里，左手搭上桌面那把刀的鞘口。"
    "刀尖朝内，没出鞘。"
    "巷子那头，石头滚了一下，又静了。"
    "打手棍梢点了两下地，朝侧门让出半步路。"
    thug "兄弟们在巷口候着，沈爷自便。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "候着吧。"
    "沈锋坐回凳上，半碗酒端起来，一口喝净。"
    "碗扣在桌上，壶留在原处，壶嘴仍旧对着门。"
    "伙计落回门框边，手按在腰上的油壶，不动。"
    "柜台方向，账本往怀里又挪了半寸。"
    "打手退到巷口，棍尾压在脚边，站定不走了。"
    "沈锋抬眼看柜台，铁掌柜正把算盘珠子拨回去。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷慢坐，柜上不打烊。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "不打烊好。"
    "铁掌柜提围裙角擦了手，绕出柜台半步，又停住。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "外客一，久坐，柜上记着。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "记吧。"
    "沈锋就着袖口擦葫芦，来回蹭了几遍，擦得匀净。"
    "伙计侧身让过背柴的散客，散客出门，他把门拉开半扇又掩上。"
    fv_spk_001 "沈爷，巷口还站着两个。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "等着。"
    "沈锋提壶，给空碗续了半碗，没劝谁。"
    "铁掌柜走回柜台，一只手在围裙口袋上按了两回。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "天要黑了，后门那道，伙计自会料理。"
    "沈锋没接话，碗里的酒喝到一半。"
    "算盘珠子响了三下，停了。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "霍爷今日不来？"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "他有他的路。"
    "角落酒客咳嗽一声，把空碗推到桌沿。"
    "伙计过去添了酒，退回门框，贴着框边站住。"
    "打手在巷口换了个站姿，棍梢朝地，不点。"
    "沈锋看了一眼侧门，门缝里进来一线天光，正在变暗。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "掌柜的，问一句。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷说笑了，柜上没什么可问的。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "走了就是认账。"
    "算盘珠子停在手底下，没再响。"
    "铁掌柜把笑放深两分，压在鬃毛里。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "柜上开门做生意，走一桌，来一桌，账都在。"
    "沈锋把碗喝净，扣回桌面，扣得很轻。"
    "他站起来，凳腿在地上蹭了一声。"
    "腰刀提在左爪，刀尖朝内，没碰柜台。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "那我去看看门。"
    "铁掌柜一只手先按上账本，账本往怀里挪了半寸。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "后门是伙计的活，钥匙就一串，柜上挂着。"
    "沈锋走到柜台前，斗笠摘下来，搭在臂弯。"
    "银吻对着灯，蓝灰眼落在柜台角上。"
    "柜角一道侧口，斜着塞进来的暗屉边，毛边在灯下露了新茬。"
    "茬口是白的，纸屑还挂在木刺上。"
    "沈锋看了三息，没伸手。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "新开的口。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "旧柜子，裂了就裂了，沈爷。"
    "铁掌柜怒时反而更客气，声音放平了。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "柜上记着，沈爷今夜这桌，免了。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "免酒不免事。"
    "伙计在门框边站直了些，手离开油壶。"
    "巷口打手往前挪了半步，棍尾换了只手压着。"
    "沈锋把斗笠扣回头上，推了推，帽檐压住眉。"
    # 回收：b 后门钥匙（ch17/ch27 回响）、c 添酒留客（ch06 回响）；a「后门也上闩」纯氛围已并组删除。
    if wire_auto:
        $ flag_后门钥匙 = True
    else:
        menu:
            "借看后门钥匙":
                $ flag_后门钥匙 = True
                jump vn10_ch05_b
            "加菜添酒不撵客":
                jump vn10_ch05_c
    jump vn10_ch06

label vn10_ch05_a:
    "后门两道闩都落下，门缝从里头别死，外头推不开。"
    "沈锋把闩柄压到底，木销卡进槽口，听了一声轻响。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "后路堵死，今夜只能守正门。"
    "宋青贴着柜角站定，手按住短刀，目光在前后门之间来回。"
    "堂里声气还压着，前后门都堵死，没人退得了第二步。"
    jump vn10_ch06

label vn10_ch05_b:
    $ flag_后门钥匙 = True
    "后门钥匙借到手，后路留了一道活口；门闩不落死，进退都有转圜。"
    "沈锋把钥匙掂了掂，收进袖口内侧的暗袋，没交给旁人。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "留一道活口，真出事时人不至于挤在一堂。"
    "宋青从柜角让开半步，给后巷方向留出一条能走人的缝。"
    "堂里的声气还压着，后门那道缝从头到尾没堵死。"
    jump vn10_ch06

label vn10_ch05_c:
    $ flag_添酒留客 = True
    "菜照样添，酒照样上，客人不撵，堂面上那张幌子照旧挂着。"
    "沈锋没去动门闩，只把西角那桌的豆碟往边上推了推。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "不撵客，就拿堂面盖着，夜里别先露底。"
    "宋青应了一声，把添上去的菜摆到靠门那桌，手没离刀柄。"
    "后门没落死，也没另留活口，只凭一桌酒菜把人留在堂上。"
    jump vn10_ch06

# ---------- Ch06 ----------
label vn10_ch06:
    $ vn3_bgm("suspense")
    scene bg vn10_zheng_men_men_ting  # asset-inject:bg
    # CG: CG07《捕头对簿》：油布包与腰牌，赵钧落座对面
    "前门闩刚落第二道，门板从外头被叩了三下，不轻不重。"
    "霍山的耳朵先转过去，左手按上了桌面那把重刀的刀背。"
    if flag_添酒留客:
        "堂上两桌残席还没撤，豆碟酒碗摆着，比寻常查夜多占了半间堂。"
    fv_spk_001 "谁。"
    "门外隔了两息才回话，声音低，压着门缝进来。"
    $ vn3_focus("zhaojun", "angry")  # asset-inject:focus
    zhaojun "捕衙查夜的，开门。"
    "伙计回头看了一眼柜台，铁掌柜点了下头，他抽了闩。"
    "赵钧进门，手里拎一个油布包，腋下夹一册旧卷宗。"
    "他先扫了一圈堂子，目光在西角的斗笠上停了半息，又挪开。"
    "棕熊个头高，进门得低头，肩背蹭着门框过去，木框响了一声。"
    "霍山的手没从刀背上挪开，两个人隔着两张桌子对上了眼。"
    "赵钧的掌垫压在腰间刀柄上，压了两息，才松开。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "霍爷，别多心，官物，我按规矩背在身上。"
    $ vn3_focus("huojun", "angry")  # asset-inject:focus
    huojun "规矩。"
    "霍山把那只手收回来，摊开掌看了看，又收拢。"
    $ vn3_focus("huojun", "sad")  # asset-inject:focus
    huojun "查夜的，不查灶房，专挑有客的堂子查。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "堂子客多，案子也多，我一年走到头就这几条路。"
    "赵钧走到柜台前，从腰上解下腰牌，往牌面上一蹭，铜碰铜，响得短。"
    "抬手的时候他左肩滞了一下，胳膊只抬到一半，就换成右手托着牌子送过去。"
    "铁掌柜没伸手接，只低头看了一眼牌上的字，又抬眼看人。"
    $ vn3_focus("qiantong", "angry")  # asset-inject:focus
    qiantong "查夜的，查什么。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "查火，查闩，查生面孔。"
    "他把腰牌收回腰上，系绳打了两个来回的扣。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "火我没看见，闩落了两道，生面孔，堂上就一位。"
    "他说到末一句，下巴朝西角抬了一下，又落回来。"
    "角落那张桌上，咸豆碟没动，老周用筷子头在袖口上抹了一道。"
    "赵钧挑了正中那张桌坐下，膝盖响了一声，凳腿在地上蹭了半寸。"
    call vn10_cg_mount_cg07  # CG 挂载: cg07
    "他把油布包搁在膝上，两手先在包角摸了一遍，绳结是死扣，他没解。"
    "腋下那册旧卷宗抽出来，折好，用一根麻绳勒了三道，勒得齐整。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "伙计，一壶热的，两个碗。"
    "伙计应声往后头去，赵钧的手一直搭在油布包上，没离。"
    "霍山起身，把重刀横着抱起来，坐到了赵钧对面那张桌。"
    "刀横在两人中间的桌面上，刀尖朝着他自己胸口。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "捕头夜里跑堂子，总不是为了查火。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "官差的腿，走到哪儿算哪儿。"
    "霍山拇指按了按领口的铜扣，金眼盯着那只油布包。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "包里是什么。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "捕衙的东西，该搁的地方，还没到。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "到了是哪儿。"
    $ vn3_focus("zhaojun", "confident")  # asset-inject:focus
    zhaojun "到了地方，霍爷自然看得见。"
    "堂上壶刚温上，热气从壶嘴里冒出一缕，往门那边斜。"
    "西角那只碗被人端起来又放下，碗底擦着桌面搁下，没磕响。"
    "赵钧的目光往那边去了一趟，收回时把卷宗往肘下夹紧。"
    "霍山的手指在桌沿敲了两下，停在第二下上。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "卷子上的名字，我一个都认得。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "认得的不录，不认得的才录，我十年就干这个。"
    "伙计把壶和碗端上来，热气扑了赵钧一鼻子灰须。"
    "他提壶给霍山倒了半碗，倒完，壶把转向自己，壶嘴对着门。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "夜长，霍爷坐着，我坐我的。"
    "他坐回自己那张桌，油布包从膝上挪到怀里，胳膊压着，绳结冲外。"
    "左肩又滞了一下，他把凳子往墙边靠了半寸，背抵上去，才坐实。"
    "铁掌柜在柜台后翻了一页账本，笔尖没蘸墨，停着。"
    "角落里，老周把咸豆碟朝门边的方向推了半寸。"
    "赵钧没看那碟豆，只把碗里的酒喝了一口，碗底磕在桌上，没响。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "闩还有一道，落上，今夜谁出门，喊我一声。"
    "霍山在对面坐下，膝盖没响，他把重刀横到桌上，刀尖朝自己胸口。"
    "门闩落下的声音从街面那头传过来，一声，停了停，又一声。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "过所册就在你那包里，还是得去衙门看。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "册子归了档，人得按规矩看。"
    "他解开油布包的死扣，一层油布，一层麻纸，最里面是一本蓝皮册子，边角磨得发白。"
    "他把册子立在桌上，没翻开。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "官物，霍爷莫动手，我翻，你看。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "翻吧。朔州关入册那一页，我兄长的名字。"
    "赵钧翻册子，指头在页角上停一下才掀，掀一页，等霍山点头，再掀一页。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "慢些，我不催。"
    "翻到一页，赵钧的手指停了，纸角上有先前折过的痕，压平了，痕还在。"
    "他没说话，把册子摊平，又往前翻回去两页。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "不对？"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "页码接不上。"
    "霍山俯身，金眼贴着页脚看。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "前页尾数三十一，后页头数三十四，中间少两页。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "页脚没有注补的字，不是我补录时留下的。"
    "赵钧把册子往前推半寸，让霍山看页脚那处。"
    "霍山看了很久，直起身，拇指按了一下领口铜扣。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "什么时候缺的。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "档案房今早才开箱，箱子锁着，钥匙两把，一把在我身上。"
    "他把册子折好，拿麻纸裹紧，绳头在包上勒了几圈，结头压平。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "缺页的事，我不出这个门说第二遍。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长的名字在不在那两页上。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "十年前的卷子，我亲手续过页码，那时候是全的。"
    "霍山坐回去，掌摊开看了看，再收拢。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "好。官面的事走官面，我等。"
    "赵钧把油布包重新打好死扣，搁回膝上，胳膊压住。"
    "柜台后铁掌柜的笔尖终于蘸了墨，又停着，没落下去。"
    "角落里，老周慢慢捻起一颗咸豆，没吃，搁在碟沿。"
    "赵钧的目光扫过去，停了一停。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "老哥，你这十年，就没挪过那张桌。"
    "老周把筷子头在袖口上抹了抹。"
    fv_spk_002 "桌挪了，豆碟就得挪，豆碟挪了，我心里的位置就乱了。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "我重录旧档十年，你坐了十年，咱俩谁也没打扰谁。"
    fv_spk_002 "捕头那年给我带过一回热汤，我记到今天。"
    "赵钧端着半碗酒挪到老周对面坐下，落座时膝盖旧伤咯吱一声。"
    "老周把咸豆碟往他面前推了推，碟里剩小半。"
    fv_spk_002 "吃豆。酒是好酒，豆是咸的，压得住。"
    "赵钧拈了一颗豆，没吃，搁在自己碗沿上。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "十年前黑水陂那案子，卷子上的人名，你还记得几个。"
    "老周蘸了酒往桌面上划，画到半路，筷子悬在酒痕上头没落下。"
    fv_spk_002 "那年也是霜降后，水涨，桥板没人修。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "我没问桥。"
    "老周把画了半截的痕抹了，低头捻豆。"
    fv_spk_002 "豆快没了，明儿记得让伙计添。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "你留半句，我等十年。"
    "老周抬起眼，眼皮耷着，又落回去。"
    fv_spk_002 "卷子上少的那两页，捕头心里比我清楚。"
    "赵钧的手放到腰牌上，摸了一下，才收回来。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "档案房的钥匙，两把，另一把在衙门里。"
    "老周把最后一颗豆分作两半，一半推到赵钧面前。"
    fv_spk_002 "吃豆。旧话不值钱，豆值钱。"
    "赵钧把那半颗豆拈起来，搁进嘴里，慢慢嚼。"
    "霍山在那头没出声，重刀还横在桌上，刀尖朝自己胸口。"
    "老周伏下来，换了睡姿，鼾声起了，是低的那一调。"
    "赵钧回到自己那张桌，油布包仍抱在怀里，绳结冲外，死扣没动过。"
    "他把碗里剩的酒喝净，碗扣在桌上。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "霍爷，明早衙门开箱，你随我进去看。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我要亲眼看页码。"
    $ vn3_focus("zhaojun", "confident")  # asset-inject:focus
    zhaojun "到了地方你自然看得见。"
    "霍山把刀收了，入鞘一声，拎起来靠在腿边。"
    "沈锋在西角的位子上，拿袖口一下一下擦着空酒葫芦，没插一句话。"
    $ vn3_focus("shenfeng", "angry")  # asset-inject:focus
    shenfeng "捕头，缺的两页，丢在箱里，还是丢在人手里，你分得清。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "官物丢了，我赔。赔得起的东西，我赔得起。"
    "他把斗笠摘下来搁在桌上，斗笠往前推了半寸，压住桌角。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "今夜就这样。明早辰时，谁到档案房门口，喊我名字。"
    "赵钧说完辰时的话，堂子里静了一瞬，酒客的筷子声又响起来。"
    "角落那张桌上，老周把筷子头在袖口上抹了一下，咸豆碟没动。"
    fv_spk_002 "捕头，坐一会儿。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "我站着。"
    fv_spk_002 "站着，腰板直，话说得也直。"
    "赵钧没接这句，手摸了摸腰牌，又放下。"
    "角落酒客把面前咸豆碟往赵钧那侧推了半寸。"
    fv_spk_002 "十年前你也这么说，说到地方自然看得见。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "那回看见了没有，你自己清楚。"
    fv_spk_002 "我清楚，你也清楚。"
    "老周说完低头捻了一颗豆，不再接第二句。"
    "赵钧的手按在刀柄上，停了一息，才挪开。"
    "他侧身坐到条凳上，膝盖响了一声。"
    "膝上搁着那个油布包，包角磨得发圆，绳结是个死扣。"
    "他一只手压在包上，另一只手把桌上的凉茶端起来，喝了一口。"
    fv_spk_002 "包里是什么，官物。"
    $ vn3_focus("zhaojun", "confident")  # asset-inject:focus
    zhaojun "捕衙的东西，到了地方你自然看得见。"
    fv_spk_002 "到了地方，人还在不在，是另一回事。"
    "赵钧没答话，把油布包往怀里拢了拢，绳结死扣朝里。"
    "角落酒客蘸了碟底的酒，在桌面上画了一道短痕，又画一道短的。"
    "两道痕并排留在桌面上，长短一样。"
    fv_spk_002 "那年名录上，一页排七个名字。"
    fv_spk_002 "缺的那页，排头是谁，我记不清了。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "记不清就别说。"
    fv_spk_002 "捕头，档案房里烧剩的灰，你拿回去过。"
    "赵钧的手停在茶碗上，停了一息，端起来喝干了。"
    fv_spk_002 "灰里能翻出戳记，翻不出名字。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "你到底想问什么。"
    fv_spk_002 "不问什么。"
    "老周低头捻豆，豆壳落在碟沿上，一片一片排齐。"
    "西角那桌，沈锋把擦好的葫芦挂回腰上，提壶给自己添了半碗。"
    "碗空了他才提壶，壶把转向自己，没往人那边转。"
    $ vn3_focus("shenfeng", "sad")  # asset-inject:focus
    shenfeng "捕头，豆碟推过去，就吃了。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "老周的豆，我吃了十年，不差这一回。"
    fv_spk_002 "那就吃。"
    "赵钧捏了一颗咸豆放进嘴里，油布包还压在另一只手底下。"
    fv_spk_002 "明早辰时，我也去门口。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "档案房，闲人免进。"
    fv_spk_002 "我站外头。十年前的名册，我认得半页。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "认得半页，就报给捕衙，别报给人听。"
    "角落酒客拈起碟底最后一颗豆，看了看，又放回去。"
    fv_spk_002 "豆放回去，还是咸的。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "话收回去，还是话。"
    "老周笑了一下，胡须抖了抖，端起酒碗抿了一口。"
    "霍山在另一桌，指头抵着领口铜扣，没松过。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "捕头，你膝上那个包，谁摸过。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "我。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "从档案房出来到这儿，中间没停过。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "停过一次，桥头，买鞋。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "包离过手吗。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "没离过。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "鞋呢。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "穿着。"
    "霍山点了下头，把碗墩在桌上，指头敲了两下，停住。"
    "赵钧低头看了一眼膝上的死扣，又看了一眼自己的鞋面。"
    "鞋帮上新补的皮子，针脚还硬。"
    fv_spk_002 "桥头修鞋的，换人了。"
    "赵钧的手按回刀柄，这回压了三息才松。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "什么时候换的。"
    fv_spk_002 "霜降前。外地口音，手艺不赖。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "姓什么。"
    fv_spk_002 "没招牌，没姓。"
    "角落酒客抹掉桌面两道酒痕，抹得很平。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "老周，你今晚话多。"
    fv_spk_002 "豆是十年前的豆，话不是。"
    "老周说完又低头捻豆，没再抬头。"
    "赵钧把油布包从膝上提起来，掂了掂，死扣没动过。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "明早辰时，桥头我也走一趟。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我陪你走。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "霍爷，你的事在档案房，桥头的归我。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "九斤的刀，走桥头够用。"
    "赵钧看了霍山一眼，又摸了一下腰牌。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "想跟就跟，别出声。"
    "沈锋把碗里最后半口喝了，碗底朝上扣在桌上。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "捕头，咸豆钱，记我账上。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "沈爷，吃我的豆，记你的账，这话不通。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "桥头的事，算我一份茶钱。"
    "赵钧捏起碟里最后一颗咸豆，放进嘴里。"
    "碟底朝天，角落酒客才伸手，朝门边喊添豆。"
    fv_spk_002 "伙计，添一碟，分开两处上。"
    "看门伙计应了一声，往后厨去了。"
    "赵钧把油布包拢进怀里，勒紧了腰间的链扣。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "老周，桥头那个修鞋的，左撇子还是右撇子。"
    fv_spk_002 "左。锥子往里走针。"
    "赵钧站起来，膝盖又响了一声。"
    "他摸出几枚钱，压在豆碟底下，压得很实。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "十年了，豆钱我付。"
    fv_spk_002 "账册上没这一笔。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "归了档的东西，我记性差。"
    "老周把碟沿那排豆壳拢到一处，用手背一推，推到桌角。"
    fv_spk_002 "捕头，桥头走针往里的，不止锥子。"
    "赵钧停在条凳边，一只手按着怀里的包。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "我知道。"
    "他往门口走了两步，又回头，看了看西角那桌。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "沈爷，明早辰时。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "老位子。"
    "赵钧推门出去，门轴响了一声，堂里的灯焰晃了晃。"
    "角落酒客把新添咸豆分成两碟，一碟推到霍山桌上。"
    fv_spk_002 "虎爷，吃豆。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我不吃白食。"
    fv_spk_002 "记沈爷账上。"
    "霍山摊开掌看了看，又收拢，捏了一颗豆放进嘴里。"
    "沈锋提起壶，给自己添满，视线仍压在门口。"
    "夜深了些，堂里只剩三桌，酒客的话音压低下来。"
    fv_spk_002 "沈爷，虎爷，听老话不讲？"
    "角落酒客用筷子头蘸了酒，在桌面上划一道横线。"
    fv_spk_002 "黑水陂那案子，十年前开河前，官船沉了一趟货。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "什么货。"
    fv_spk_002 "盐引。"
    "他划了一竖，横竖交在中间，抹掉一半，留个角。"
    fv_spk_002 "押货的没回来几个。"
    "霍山捏着咸豆的手停在半空，豆又放回碟里。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长那趟，走的也是黑水陂。"
    fv_spk_002 "嗯。"
    "他低头捻豆，不再接第二句。"
    "沈锋拿袖口擦了擦酒葫芦，葫芦是空的，擦了两下就搁下。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "筷子头抹袖口，你这张桌十年没挪过。"
    fv_spk_002 "挪了，豆就认不得家。"
    "霍山的碗墩在桌上，指头敲两下，停住。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "沈锋，你每年霜降后第三日坐这儿，坐了几年。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "十年。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你早就等着有人来问。"
    "沈锋提起壶，给自己那碗倒满，壶搁下就没再碰。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "喝你的酒。"
    "霍山盯着他，金眼在灯下亮了一下，又把重刀往桌里推了半寸。"
    "看门伙计在门边打了个哈欠，去看看天色，回来添灯油。"
    "后巷里有脚步声，两个人，走得不快，到门外停了。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "客人。"
    "门被推开一条缝，先探进来一根铁棍的头，再是半张脸。"
    "看门伙计迎上去，被一只爪子推回柜台后头。"
    thug "打酒。打两坛。"
    "持铁棍打手自己往柜台走，铁棍拖在石板上，响一声停一下。"
    "角落酒客收了收咸豆碟，杯碟没动。"
    "霍山的没缺的耳朵转过去，扫了那打手一遍，落回自己碗上。"
    thug "打手走得累，酒钱记谁账上都行。"
    "沈锋的斗笠往前推了半寸，压住桌角，人没抬眼。"
    "打手走到柜台前，铁棍往台面上一搁，把算盘震得跳了一下。"
    $ vn3_focus("qiantong", "sad")  # asset-inject:focus
    qiantong "客官，两坛要现钱。"
    thug "回头给。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "柜上规矩，现钱。"
    "打手把铁棍翻了个面，棍头指着铁掌柜，又慢慢压回柜台。"
    "霍山起身，膝盖没响，重刀还横在桌上没动。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "这位。"
    "打手回头，从霍山看到桌上的刀，又看到沈锋，铁棍收回半步。"
    thug "跟你没关系。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "柜上的规矩，就是关系。"
    "他从怀里摸出一块碎银，指头掂了掂，放柜台角上。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "两坛，我替他给。"
    thug "你替。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "酒你搬走，别碰柜台。"
    "打手盯着那块碎银看了两息，爪子把银拿起来，揣进怀里。"
    "铁掌柜看了霍山一眼，转身往酒窖口去，脚步比平时快。"
    "角落酒客用筷子蘸酒，在桌面划了一道，又抹了。"
    "打手等着，铁棍立在脚边，尾巴一下一下拍大腿。"
    "铁掌柜抱着两坛酒出来，坛口的泥封完好，往门边一放。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "自己搬。"
    "打手一手夹一坛，铁棍勾回手里，往外走。"
    "到门口他停了停，回头看西角那桌。"
    thug "沈爷。"
    "沈锋端碗喝酒，没应。"
    thug "明早有人给你带话。"
    "门被撞开，又晃回来，铁棍声往长街那头去了。"
    "看门伙计扶正门板，上门闩的手慢了半拍。"
    fv_spk_001 "沈爷，他认得您。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯。"
    "霍山重新坐下，掌垫按在刀柄上，两息，才松开。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "他认得你，你还坐着。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "酒还没喝完。"
    "沈锋把碗底的酒喝净，搁下壶。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我今晚就在这儿坐着，天亮为止。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "随你。"
    "角落酒客把碟底朝天，冲门边招手，伙计给他添豆。"
    fv_spk_002 "虎爷，豆还吃不吃。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "记我账上。"
    fv_spk_002 "行。"
    "灯油烧下去半截，街上的更声敲了两下。"
    "沈锋起身，把酒钱数出来压在壶底下，数了三遍。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "门闩上。明早我自己开。"
    "他拿起刀，斗笠扣在头上，出门前回头看了一眼霍山的刀。"
    "霍山把重刀往自己那边挪了挪，刀尖照旧对着胸口。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "辰时，老位子。"
    "门开了又合，风灌进来一线，灯焰歪了歪，又直起来。"
    "霍山一个人坐着，把碟里的咸豆捏一颗，慢慢嚼。"
    "角落酒客伏在桌上换个姿势，鼾声换了调。"
    "更声第三下敲过，长街没声音了。"
    "霍山拇指按了按领口的铜扣，按了两次。"
    "他把碗墩在桌上，指头敲两下，停住，不再敲。"
    "灯焰矮下去，伙计过来剪了灯芯，添了半勺油。"
    fv_spk_001 "霍爷，后头有间房，要不要。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "不用。坐到天亮。"
    "伙计应了一声，回门边坐下，抱着门闩打盹。"
    "霍山把九斤的刀立起来，靠在桌腿上，手搭在鞘口。"
    "桌上那碟咸豆还剩小半，他没再动。"
    "灯焰又矮了一截，长街的更声停了。"
    "灯芯烧到油面下，屋里只剩一点黄。"
    "霍山坐直，肩膀在斗篷下动了动。"
    "门闩那边伙计的鼾声起了一次，又落下去。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "沈锋。"
    "没人应声。"
    "霍山盯着门缝，门缝里透进来的风把灯焰压成一线。"
    "他伸手把灯碗往桌里挪了半掌。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "坐到天亮，是我自己说的。"
    "他拇指又按了一下领口的铜扣，这回按住不放。"
    "门缝外的长街起了脚步声，很慢，一步一步踩实了走。"
    "脚步停在门外，门板被叩了三下，不轻不重。"
    "霍山没起身，手从铜扣挪到桌沿。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "门没闩。"
    "门推开了半扇，赵钧站在门外，肩上落着夜露，油布包抱在怀里。"
    "他先看了一眼角落那张桌，老周还伏着，咸豆碟在他手边。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "霍爷。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "捕头这个时候来，不是查夜的规矩。"
    "赵钧进了门，反手把门合上，留了一条缝。"
    "他把油布包往怀里拢了拢，绳结勒得死紧。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "官物，夜里不便放柜上，我带着。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "带着就带着，跟我说做什么。"
    "赵钧在他对面坐下，膝盖响了一声。"
    "油布包搁在桌上，他两手压在包两侧，没松绳。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "卷子里缺一页，我补上了。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "补的什么。"
    $ vn3_focus("zhaojun", "confident")  # asset-inject:focus
    zhaojun "补的东西，到了地方你自然看得见。"
    "霍山看了那油布包一眼，看它的包角，磨圆了。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "这包跟了你多少年。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "跟卷子一样久。"
    "霍山伸出一根指头，点了点油布包。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "解开。"
    "赵钧摸了摸腰牌，又把手放回包上。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "不在店里看。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "那就说你要到的地方。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "黑水陂。"
    "灯焰晃了一下，角落的鼾声断了一息，又续上。"
    "霍山把刀从桌腿边提起来，横放桌面，刀尖朝自己胸口。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "天亮就走。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "天亮之前，我还有一站。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "哪一站。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "说书的那儿。"
    "霍山的金眼盯着他，指头在刀鞘上敲了一下。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "一个说书的，能补什么页。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "补的页脚注着一个字。"
    "赵钧站起来，油布包重新抱回怀里，绳结又勒了一道。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "霍爷在店里坐着，坐着比走着稳。"
    "他走到门口，停了停，手搭在门板上。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "长街上的动静，天亮前若再多起来，你从后门走。"
    "门缝拉开，他侧身出去，脚步声往长街北头去了。"
    "霍山坐着没动，手搭回鞘口。"
    "角落那只碟底朝天了，老周睁开一只眼，自己添了半碟咸豆，又伏下去。"
    "霍山把刀立回桌腿边，望着门缝透进来的一线灰。"
    jump vn10_ch07

# ---------- Ch07 ----------
label vn10_ch07:
    $ vn3_bgm("emotional")
    scene bg vn10_da_tang_xi_jiao_san_zuo  # asset-inject:bg
    # CG: CG08《后门暗号》：后门一长一短两记敲门，湿布包递入
    "霍山没回自己的座，径直穿过堂子，走到西角那张桌前。"
    call vn10_cg_mount_cg08  # CG 挂载: cg08
    "沈锋没抬头，袖口一下一下擦着酒葫芦。"
    $ vn3_focus("huojun", "angry")  # asset-inject:focus
    huojun "客官，这老位子，坐了几年了。"
    $ vn3_focus("shenfeng", "angry")  # asset-inject:focus
    shenfeng "十年。"
    $ vn3_focus("huojun", "sad")  # asset-inject:focus
    huojun "十年，年年霜降后第三日。"
    "沈锋把葫芦放下，提壶给对面那只空碗续了半碗。"
    $ vn3_focus("shenfeng", "sad")  # asset-inject:focus
    shenfeng "坐下喝。"
    "霍山没坐，金眼落在桌面上那把旧腰刀上。"
    "刀尖朝内，鞘口磨得发白，搁在碗边一掌宽的地方。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你认得这把刀该配哪个人。"
    "沈锋把壶把转回来，壶嘴对着门。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "嗯。"
    "霍山伸手，解开斗篷带子，黑斗篷卸在椅背上。"
    "满堂的话声矮下去，酒客们端着碗不动筷子。"
    "他握住背上重刀的鞘，九斤的刀连鞘横提下来，一格一声。"
    "看门伙计在门边把身子转过来，短尾压低，没出声。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长的过所上，押刀一栏写的是这刀。"
    "拇指按上领口的旧铜扣，按了一下，松开。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "册子入的朔州关，人没出青隘。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "坐着说。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我站着说完了。"
    "霍山拇指推开刀镡，九斤的刀出鞘半尺，寒光贴着灯。"
    "他把刀抽出来，刀尖斜挑，停在沈锋喉咙前三寸。"
    "堂子里一只碗磕在桌上，没人再动。"
    "沈锋的蓝灰眼从葫芦上抬起来，落到刀刃上，又落到霍山脸上。"
    "他没动腰间的旧刀，两只爪摊在桌面，掌垫朝上。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "拔。"
    "沈锋不拔，下颌在刀尖下动了一下，吻部的银毛贴着冷光。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "腰上那把，出鞘。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "这碗酒还温着。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我刀都出鞘了，你跟我说酒。"
    "霍山手腕沉了半寸，刀尖离喉咙只剩两指。"
    "左耳缺角的轮廓绷紧，橙毛黑纹在灯下压得发暗。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "十年，你年年坐在这儿，喝这儿的酒，听这儿的账。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长的尸首烂在陂上，你的刀连鞘都不出。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "刀出了，人回不来。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "拔出来。"
    "霍山一字一字掂，尾垂在腿后，纹丝不动。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "当着满堂的人，拔出来，跟我走一趟黑水陂。"
    "沈锋抬爪，不是去够刀，是拿袖口又擦了一下葫芦。"
    "擦完，他把葫芦墩在壶边，掌垫按在桌面上。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "霍山，我这条命是你兄长留下的。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "刀出鞘，得等它该出的那一天。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "等。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我等了十年，你等的是哪一天。"
    "刀尖在灯下晃了一晃，又稳回去，还是停在喉咙前。"
    "看门伙计侧过身，把门拉开半扇，又掩上，没落闩。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你连刀都不拔，是怕了，还是亏心。"
    "沈锋看着他，看得比方才久，右爪缺的那根爪在桌沿扣了一下。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "都不拔。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "好。"
    "霍山笑了，笑到一半咳了一声，咳完又笑。"
    "他收腕，刀锋贴着喉咙扫回去，回鞘一声。"
    "满堂的酒客同时把憋着的那口气吐出来。"
    "霍山拉开对面的凳子，坐下，把沈锋刚续的那半碗端起来。"
    "一口饮尽，碗墩回桌上，指头在碗沿敲了两下，停住。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "酒是好酒。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "人我没看准。"
    "沈锋提起壶，给他又续了满碗，壶嘴仍旧对着门。"
    "九斤的刀横在他自己手边，刀尖朝他胸口。"
    "看门伙计退回门框边，把刚才没落的那道闩落上了。"
    "沈锋没去碰自己桌角那碗酒，袖口搭上空葫芦，擦了一下。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "十年了。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "每年霜降后第三日，西角那张桌。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长的忌日，你记得比我还准。"
    "沈锋把葫芦塞回腰后，没接这句。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "他死在朔州道上的那个夜里，有人先他一步离了队伍。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "过所上七个名字，回来六个。"
    "霍山拇指按住领口的铜扣，按了一按，松开。"
    "铜扣磨得发亮，扣环边一圈旧绿。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "这个是他给我的，临出关前一夜。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "他说刀要是丢了，凭扣认人。"
    "沈锋的爪指在桌沿停住，右爪那根缺处抵着木纹。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "刀没丢。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "我替他背了三年，第三年开河前，送到他旧部手里。"
    "霍山的金眼眯了一线。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "旧部前年调走了，没再通音讯。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "没留话。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你怎么证明。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "证明不了。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "刀鞘里衬是他缝的，粗针脚，你拆开看。"
    "霍山不说话了，指头在碗沿又敲一下，停在半空。"
    "看门伙计把门板上的油壶提起来，往铰链上滴了一滴，手没停。"
    "角落里一个酒客把酒碗放下，碗底磕桌，很轻，没人回头。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "十年前，青隘城外三十里的破庙。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "有人在那儿见了一个人，替他递了一封信。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "信上没有落款。"
    "沈锋提起壶，给自己那碗续了半碗，壶嘴仍旧对着门。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "递信的人我不认得。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我认得。"
    "霍山身子前倾，重刀横在两人中间，刀背压着自己的袖口。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "独眼，左耳后一道旧疤，走路右肩先出。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长队伍里的斥候。"
    "沈锋端碗的手停了半息，碗沿的酒晃出一圈，又平了。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯。"
    "就一个字，他把那半碗饮了。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "老位子，你坐十年。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长的案，你一句不问。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "直到我来。"
    "沈锋把碗倒扣回桌上，碗底压着一张旧纸角的印子，没去揭。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "先吃饭。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "案在酒里跑不掉。"
    "霍山盯着他，眉骨的刀疤动了动。"
    "然后笑了，笑完咳了两声，抬手摆了一下。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "行。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "先吃饭。"
    "他抬爪朝柜台方向敲了两下桌沿。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "掌柜的，来两碗热汤饼。"
    "角落的酒客翻过一页书，纸声很薄。"
    "看门伙计落完最后一道闩，退回门框边，站定。"
    "沈锋把壶往桌心推了半寸，壶把转向霍山那一侧。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "刀先挪开。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "九斤压着桌子，汤饼端不稳。"
    "霍山看了刀一眼，没动。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "刀尖朝我，不朝你。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "我知道。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "桌子不知道。"
    "霍山又笑了一声，伸手把刀扶正，刀尖朝门，横在自己手边。"
    "他的掌垫在刀柄上按了一下，收拢。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "汤饼要两碗，一碗多搁葱。"
    "沈锋朝柜台点了一下头。"
    "灶上的水声滚起来了，堂里没人再说话。"
    "看门伙计解下缠闩的一截麻绳，绕在离得最近那条桌腿上，打了个活结。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "沈锋。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "吃完饭，我要一个名字。"
    "沈锋就着袖口蹭了蹭腰后那只葫芦，手上没再往下抹。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "先吃饭。"
    "灶上的水声滚了三滚，霍山的汤饼先端上来。"
    "他没动筷子，先把重刀往自己这边挪了半寸，刀尖还是朝门。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "沈锋，你这条街，十年没变。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "变的多了。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "哪家。"
    "沈锋提壶，给自己那只空碗续了半碗，壶把转回自己，壶嘴对着门。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "东街米铺换了主，南头车马店并了。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我问的不是铺子。"
    "沈锋端碗，吹了口气，喝了一口，才抬眼。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "一壶春外柜去年换了管事的，姓钱。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "铁掌柜。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "你知道。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我知道一半，缺你那半。"
    "霍山这才端起碗，扒了两口汤饼，葱多的那碗动得快。"
    "看门伙计靠着门框，耳贴后，眼扫了一遍堂口，又收回来。"
    "角落里有个老客把凳子往墙根拖了半寸，木脚在地上蹭出一声。"
    "满堂的碗筷声一下全停了。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "都吃。"
    "没人搭话。"
    "沈锋把碗放下，碗底磕在桌上，一声。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "吃你们的。"
    "碗筷声慢慢又起来，比先前轻。"
    "霍山用筷子头拨了拨碗里的葱，拨到一边，继续吃。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "过所上朔州关入的册，九斤，铁记柜台入的账。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "我记得。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长那把，入册在哪儿。"
    "沈锋拿袖口擦了一下手，擦完摊开掌看了看，收拢。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "这事不归我答。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "归谁。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "归当年的账。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "账在哪儿。"
    "沈锋没答，提壶把霍山的碗续满，碗空了才提的壶。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你倒酒倒得勤，说话倒省。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "省得快。"
    "霍山笑了一声，笑着笑着咳了一下，拿手背抵了嘴，把咳嗽压回去。"
    "他拇指抵着领口那枚铜扣，指腹在扣面上来回蹭。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "这扣子，我兄长的。"
    "沈锋的眼睛在那枚铜扣上停了半息，收回来，落在自己碗里。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "记下了。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "霜降后第三日，你年年坐西角这个位子。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "老位子。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "等谁。"
    "沈锋把斗笠往前推了半寸，压住桌角，没抬。"
    "灶上的火声小了，柜台的算盘响了两下，又停。"
    "角落的老客放下几枚钱，压在碗底下，起身，侧身从霍山背后过去，脚放得很轻。"
    "霍山没回头，筷子没停。"
    "看门伙计把门拉开半扇，又掩上，门轴上过油，没响。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "沈锋，你腰上那把，搁桌上十几天了吧。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "看着门口。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "刀不归鞘，人不安生。"
    "沈锋端起碗，把最后一口汤喝完，碗底朝天，墩在桌上。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "霍山。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "说。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "你进门先扫堂子，耳朵扫了一圈，扫到几个。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "七个。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "七个都低头吃饭，没人替谁出声。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "所以你要我说什么。"
    "沈锋的手落在自己腰刀的刀柄上，五指收拢，没拔。"
    "满堂的筷子声，又停了一拍。"
    "角落那桌的老客缩了缩肩，把凳子又往墙根靠了靠。"
    "看门伙计把身子往门框上贴了贴，尾短，纹丝没动。"
    "霍山把碗推开半掌，两只手摊在桌面，掌心朝上。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我这双手，没带家伙。"
    "沈锋的手在刀柄上停着，指节没松。"
    "灶上的水声停了，堂里只剩门外的风刮街面。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你的刀柄按了多久了。"
    "沈锋收回手，拿袖口去擦腰后的葫芦，一下，一下。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "天黑还早。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我在问你。"
    "沈锋把葫芦擦完，塞回腰后，双手平放在桌沿。"
    "满堂酒客都低着头，没人抬眼，也没人替谁出声。"
    "霍山盯着那只擦葫芦的手看了片刻，缺角的左耳动了动。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "好，天黑还早。"
    "他把桌上的碗摆正，重刀还横在原处，刀尖对着自己胸口。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我这条命，今日先押在这张桌上。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "押金不值钱。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "那我再加一样。"
    "霍山抬手按住领口的铜扣，拇指压在上面，铜扣磨得发亮。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长的东西。霜降前我兄长死在离青隘四十里的官道上。"
    "沈锋没接话，看了一眼那枚铜扣，视线又回到门口。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "过所上有他的名字，朔州关入册。人进关，尸抬出关。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "不急。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "嗯是什么意思。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "我听见了。"
    "霍山笑了一下，笑到一半咳了一声，咳完把咳声咽下去。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你笑什么。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我笑我自己。十年前在这堂里跟你动过刀，如今坐下来求你。"
    "沈锋提壶，给霍山那只空碗倒了酒，酒线不急不慢。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "喝。"
    "霍山看着碗，没动。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你没问是谁动的手。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "酒要凉了。"
    "霍山端碗，一口喝干，碗墩回桌上，指头在碗沿敲了两下停住。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "三日前，官道上第二拔过路的脚夫尸首也抬进关了。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "捕头封了路，卡子设了两处，查的不是货，是刀。"
    "沈锋的耳朵朝门的方向偏了偏，又转回来。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "跟我无关。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "跟西角那张桌子有关。"
    "看门伙计从门框边挪了半步，往街面上望了一眼，又把身子贴回去。"
    fv_spk_001 "街上没人。"
    "霍山从怀里摸出一块折了几道的旧布，布角磨毛了，搁在桌面推开。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长身上搜出来的。你自己看。"
    "沈锋先把碗挪开半寸，再拿那块布，先看布角的折线，后展开。"
    "布片上是半个戳记，墨色旧，边线缺了一角。"
    "沈锋看了很久，手指顺着那道缺角划了一遍。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "哪来的。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "他死的时候攥在手心里。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "攥在手心，戳记却只有半个。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "所以我在问你。"
    "沈锋把布片原样折回，折线对齐，压在自己碗底下。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "老位子。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "什么意思。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "天黑透之前，你坐在这里别动。"
    "霍山摊开掌看了看，又收拢，五指攥成拳抵在桌沿。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "沈锋，你少绕。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "不是绕。"
    "沈锋起身，斗笠往前推了半寸，压住桌角那一小块光。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "这半个戳记，这堂里还有一个人认得。"
    "霍山的手从桌沿收回，按上重刀的刀背。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "谁。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "先喝酒。"
    "沈锋朝柜台方向抬了抬下巴，壶把转回自己手边，壶嘴对着门。"
    "柜台后头算盘停了两响，铁掌柜从账册上抬起头。"
    $ vn3_focus("qiantong", "angry")  # asset-inject:focus
    qiantong "沈爷这壶，还是陈年的那坛。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "随他去。"
    "铁掌柜从柜下搬出酒坛，拍开泥封，先给沈锋的碗续满。"
    "满堂酒客的话声矮下去一截，几双耳朵都转向西角那张桌。"
    "铁掌柜提着壶走过堂中，壶嘴滴了一线酒，在青砖上洇开一小片。"
    $ vn3_focus("qiantong", "sad")  # asset-inject:focus
    qiantong "霍爷的碗也满上。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我不认得你。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "小店认得爷这把刀。"
    "铁掌柜把壶墩在两碗中间，指节在柜台上敲了两下，退回去。"
    "霍山的拇指按上领口那枚旧铜扣，按了一下，又松开。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "沈锋，戳记的事，跟这掌柜有关。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "先喝酒。"
    "沈锋端碗，喝了一口，碗底没离桌。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "霜降后第三日，我坐老位子，坐了十年。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "十年，就为等一个认得半个戳记的人。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "等两个人。"
    "霍山的碗停在嘴边，放下，没喝。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "另一个是谁。"
    "沈锋拿袖口擦了一下酒葫芦，擦完，葫芦照旧放回原处。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "该来的时候会来。"
    "门轴响了一声，看门伙计拉开半扇门，侧身让一个背筐的散客进来，又掩上。"
    "看门伙计立在门框边，短尾扫了一下地面，朝西角的方向看了一眼。"
    "霍山没回头，右手却已经搭上重刀的刀柄。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "沈锋，你安排人在门外。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "看门的，只看门。"
    "散客把筐放在东边墙角，要了半角酒，自顾自喝，没再朝这边看。"
    "铁掌柜在柜台上翻开一本旧账册，纸页发脆，翻动时一片一片响。"
    "沈锋的视线落在那本账册上，停了停，又收回来。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "铁掌柜的，景和四年的旧账，还在。"
    "铁掌柜的手指停在那页纸上，没往下翻。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷，那本账，十年没人动过。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "今天动。"
    "霍山的身子朝前倾了一点，桌面映出他金眼里的一点光。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "景和四年。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "你兄长的过所，入册的那一年。"
    "霍山笑了，笑到一半咳了一声，用手背压住嘴。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "好，好。我在朔州关查了三年，账册原来在这儿。"
    "沈锋起身，走到柜台，指了指账册。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "取来，拿到我桌上。"
    "铁掌柜把账册合上，双手捧着绕出柜台，脚步不快，尾巴垂着。"
    "堂里的酒客一个接一个搁下碗，有人起身，被看门伙计一眼扫回去，又坐下了。"
    "铁掌柜把账册放在沈锋碗边，压着那块折好的布片，退开半步。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷，这一页翻过了就有折痕，回头对不上，别怪我。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "对不上，怪我。"
    "沈锋翻开账册，一页一页往后找，爪尖压着页脚。"
    "翻到某一页，他停住，指腹在那行字上来回蹭了两遍。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "霍山，过来看。"
    "霍山离座，重刀留在桌上，刀尖还朝着他空出来的座位。"
    "他站在沈锋侧后，低头，缺了角的左耳朝前。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "念。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "朔州关，霜降后第三日，一人一骑，带刀九斤，过所入册。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "底下那行。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "同日，青隘一壶春外柜收货一宗，戳记为凭。"
    "霍山伸手，指头悬在那行字上头，没落下去。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "一壶春外柜，如今在哪儿。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "长街东头，还开着。"
    "霍山直起身，笑没了，眉骨的刀疤绷平。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "沈锋，你等的就是我今天这一问。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "知道了。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "门外的呢。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "散客不是我的。"
    "霍山的手按上腰侧，那里没刀，刀在桌上。"
    "散客放下碗，抬起头，左眼是一团旧疤，右眼朝着西角这边。"
    scout "沈爷好记性，泉记的戳记，我还留着一枚整的。"
    "霍山退回桌边，一把抄起重刀横在臂弯，铜扣在领口晃了一下。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "独眼，报个名。"
    scout "朔州关下，你兄长替我挡过一刀，我没来得及还。"
    "看门伙计从门框边挪开半步，手搭上了门闩。"
    fv_spk_001 "门落不落。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "落。"
    "木闩推进槽里，一声，看门伙计退回门框边上站定。"
    "独眼旧同袍把筐往墙角踢了踢，站起来，抖了抖下摆。"
    scout "戳记在我怀里，人在一壶春外柜等着收货。"
    scout "沈爷，霍爷，去不去。"
    "霍山把重刀往桌上一顿，碗跳了一下，酒没洒。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "沈锋，你的老位子，我坐够了。"
    "沈锋把碗里的酒一口喝净，提壶，把壶塞按回去。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "铁掌柜的，账册收好，布片压回我碗底。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "东西不动，账记沈爷名下。"
    "沈锋转身朝门走，斗笠檐压得低，路过东边墙角时停了半步。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "独眼，你走前头，隔半条街。"
    scout "成。"
    "独眼旧同袍先出了后门，门轴没响。"
    "霍山收刀入鞘，一声，跟着起身。"
    "沈锋走到门边，回头看了一眼自己那张西角的桌，碗底压着布片，账册还摊着。"
    "他伸手把账册合上，推到柜台方向，才迈出门槛。"
    jump vn10_ch08

# ---------- Ch08 ----------
label vn10_ch08:
    $ vn3_bgm("suspense")
    scene bg vn10_shuo_shu_tai  # asset-inject:bg
    # CG: CG09《后院井栏》：后院半口井，井沿旧布巾，两人隔井对望；干冷夜风，地面干结
    "矮门里是说书台，白日不开讲，条凳都倒扣在案上。"
    "霍山把重刀横放桌角，刀尖朝自己胸口，先坐了。"
    $ vn3_focus("huojun", "angry")  # asset-inject:focus
    huojun "说书的说过我兄长的旧事，你听过。"
    $ vn3_focus("shenfeng", "angry")  # asset-inject:focus
    shenfeng "听过一回。"
    $ vn3_focus("huojun", "sad")  # asset-inject:focus
    huojun "一个字一个字说给我听。"
    "角落那张桌没倒扣凳子，老周坐在原位，面前一碟咸豆。"
    fv_spk_002 "那年也说这码事，我记着几句。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "说。"
    fv_spk_002 "说书的说，朔州关外一场刀，姓沈的杀了霍家老大。"
    "老酒客拿筷子头在袖口上抹了一下。"
    fv_spk_002 "又说，霍家老二提刀南下，追进青隘，讨这笔账。"
    "霍山金眼盯着桌面，拇指按了一回领口的铜扣。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "追到柜台前，那姓沈的怎么答。"
    fv_spk_002 "书里就说半句，后半段没人接。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "半句是什么。"
    fv_spk_002 "姓沈的说，刀是我出的，账我认一半。"
    "老酒客说完低头捻豆，不再接第二句。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "认一半。"
    "霍山伸手把重刀往回收了半寸，刀尖离胸口近了一指。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "刀出在你手，命也停在你手，账怎么就剩一半。"
    $ vn3_focus("shenfeng", "sad")  # asset-inject:focus
    shenfeng "刀出在我手，这一半我认。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "另一半，书里那半句没说。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你替它说完。"
    "沈锋从腰后解下酒葫芦，拿袖口一下一下擦着葫芦肚。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "那日关外不下一个人出的刀。"
    "霍山笑了一声，笑到一半咳住，又笑。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "那我兄长那条命，摊给几个人。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "书里没写名字，我也只认得一个。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "就一个。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "就我。"
    "霍山摊开右掌看了看，又收拢，指节在桌面敲了两下停住。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "青隘城里认识你的，不止说书的。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "认得我的人，能坐满这张台。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "坐满的这桌人，谁做过那日的见证。"
    "沈锋把葫芦放回腰后，壶没在桌上，倒酒的提议先没出口。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "见证死了，名字我也带来一口，你若有兴趣，我出。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长的账，不劳你出力。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯。"
    "角落里老酒客把咸豆碟朝桌子中间推了半寸，没说话。"
    "霍山看了一眼那碟豆，又把刀往回挪，刀鞘横平。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "老丈，那半句你听了十年，后头有没有人添过字。"
    "老酒客抬眼，筷子上夹起一粒豆。"
    fv_spk_002 "添过一回，去年霜降后，有个独眼的坐过你这位子。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "他添了什么。"
    fv_spk_002 "他添说，认一半的人，那晚也在场，只是没出刀。"
    "霍山的爪子在桌沿压出一道白印，慢慢收回去。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "姓沈的，这一半账，你身边还站过人。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "站过。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "站着的那个，如今在哪。"
    "沈锋拿袖口又擦了一回空葫芦，擦完把葫芦搁上桌。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "等我提壶的时候，再说这一半。"
    "霍山收刀入鞘，一声，声音在空台上荡了一圈。"
    "他把旧铜扣从领口摘下来，摆在两张碗中间。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "壶提起来之前，这个先押在你桌上。"
    "沈锋看了一眼铜扣，拇指在碗沿上顿住，没去碰。"
    "铜扣立在桌面，扣脚朝着门的方向。"
    "老酒客把碟底的咸豆数了一遍，朝天放平。"
    "条凳外头，看门伙计的脚步声在门槛前停了停，又退回去。"
    "霍山两只手掌交叠压在刀鞘上，没再开口。"
    "沈锋把斗笠往前推了半寸，压住桌角一线阴影。"
    "铜扣停在两碗中间，谁都没伸手。"
    "账房方向有人拨了一下算盘，一粒珠子响，没了下文。"
    "角落的老酒客把筷子头在袖口上抹了抹，蘸了酒，在桌上划了一道痕。"
    fv_spk_002 "旧年我在黑水陂下头挑过两天土。"
    "他划的第二道痕短一半，停在桌面油渍边上。"
    fv_spk_002 "那年官差封陂，卷宗上写的是失火，人是从水里拖出来的。"
    "霍山的手掌在刀鞘上停住，抬眼。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "水里拖出来的。"
    fv_spk_002 "拖了三个，抬走的时候盖着席。"
    "老酒客低头捻起一颗咸豆，不再接第二句。"
    "沈锋的拇指在碗沿上碾了一下，把碗往里推了半寸。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长咽气前，嘴里就剩半句话。"
    "他盯着自己交叠的手背，声音放平了。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "他说，账不在朔州，在，后头两个字没吐出来。"
    "桌上那道酒痕慢慢干成一道白印。"
    "沈锋拿袖口擦了一下酒葫芦，擦得很慢。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "十年前霜降后第三日，黑水陂。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你记得日子。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯。"
    "霍山的眉骨上那道疤随着皱眉动了动，缺角的左耳转过来对着桌心。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "卷宗我抄了三遍，仇家的名字换了三个。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "第十个年头，有人告诉我，去青隘找每年坐西角的那个客人。"
    "沈锋的斗笠沿压着桌角，阴影盖住了他右爪缺的那一根。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "名字我只认得半句。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "哪半句。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "出钱的那半句。"
    "霍山笑了一声，笑到一半咳了，咳完把碗墩在桌上，指头敲了两下停住。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长的账，我只认旧版。"
    "他掀开斗篷一角，从怀里摸出一张折了四折的纸，压在铜扣旁边。"
    "纸角磨圆了，边上一枚朱戳褪成暗色。"
    "沈锋先看戳记，再看纸角，看到纸角就停了。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "这纸不该出官库。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "埋土的人手脚不干净。"
    "账房方向又拨了一下算盘，这回拨了三粒，停了。"
    "老酒客把碟子往桌心挪了半寸，咸豆数还是那么多。"
    fv_spk_002 "封陂那日，陂上的号房烧得最透。"
    fv_spk_002 "号房里住谁，我不知道，我只知道火是先从梁上起的。"
    "霍山的金眼从纸上抬起来，落在西角那张桌上。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "梁上起火，烧的是账册。"
    fv_spk_002 "我没有说这个。"
    "老酒客捻着豆，不再抬头。"
    "沈锋把壶提起来，先给霍山的碗满上，再给自己满上，壶嘴最后对着门。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "喝了这碗，地窖里还有一坛，十年前的酒。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "酒不是重点。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "酒下面压着的东西是。"
    "霍山的拇指按在领口的空扣眼上，按了两下，那里现在没有铜扣了。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你早知道我会来。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "每年霜降后第三日，我都坐在老位子。"
    "霍山把那张纸折回四折，收回怀里，铜扣留在两碗中间没动。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "铜扣押着，人和账一起跟我下地窖。"
    "沈锋端起碗，喝了一口，碗底磕在桌上。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯。"
    "他先起身，腰刀没动，留在桌面上，刀尖朝内。"
    "霍山看了那把刀一眼，把重刀横放回桌面，刀尖也朝着自己胸口。"
    "两把刀在桌上并排，中间隔着那张没人认领的铜扣。"
    "老酒客往门边看了一眼，把碟底最后几颗咸豆数了数。"
    "柜台后头灯芯响了一声，账房的算盘彻底停了。"
    "沈锋走到堂屋后门，门闩拉开一半，回头看了一眼桌面。"
    "霍山坐着没起身，两只手掌叠在一起，压在空刀鞘上。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "铜扣你先收着。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "押金是押给柜上的。"
    "他伸手把铜扣拢进掌心，扣脚朝下，握了一息，放在柜台边沿上。"
    "柜台后头有人伸手接了，没露脸。"
    "霍山笑了一下，这次没咳。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你这柜上的规矩，比朔州关的册子还硬。"
    "沈锋推开后门，一道凉气从门缝里进来，桌上的酒痕彻底干了。"
    "老酒客蘸了最后一口酒，在干掉的白印旁边补了一道短痕。"
    "桌面两道旧痕并排压着，长短不齐，一眼能辨。"
    "他把筷子在袖口上抹净，收回袖里，低头捻豆。"
    "后门那边传来沈锋的脚步声，一步一步，下了三级台阶。"
    "霍山提刀起身，刀鞘磕了一下门框。"
    "他跟着出门，门板没合严，缝里留着一线亮。"
    "铜扣停在柜台边沿，扣脚朝着门的方向。"
    "柜台后的掌柜把铜扣拈起来，对着灯看了看，压进账本底下。"
    "账本翻在十年前那一页，页角有一行小字，笔迹被指印蹭淡了。"
    "掌柜的合上账本，算盘珠子归了位。"
    "角落那张桌上的碟子，咸豆还剩七颗。"
    "霍山站在后院里，重刀横在臂弯，刀尖朝下。"
    "沈锋在后门口站定，斗笠推上去半寸。"
    "两人在院子里对望，中间隔着半口井。"
    call vn10_cg_mount_cg09  # CG 挂载: cg09
    "井沿上搭着一条洗旧的布巾，风一吹角就翻起来。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "沈锋，十年了。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "记下了。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你每年霜降后第三日坐西角，年年都来，年年不说话。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "今年怎么就不肯多说两句。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "你要问什么。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "黑水陂的案子，你当年在不在场。"
    "沈锋抬手拿袖口擦了一下酒葫芦，擦完不提。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "我问你一句，你兄长的名讳，你敢不敢当着我的面念一遍。"
    "霍山的拇指按在领口铜扣上，按住了没松。"
    "他沉默了一阵，下颌紧了一下。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长……霍川。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "两个字，我在齿间压了十年，今天压不住了。"
    "沈锋听完没接话，把葫芦塞子拔开又按回去。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "看着门口。"
    "霍山忽然笑了一声，笑声很短，收得也快。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你说可笑不可笑，我提刀进青隘，到头来要从一个老友嘴里问兄长的死因。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "老位子上，有些话不是我不说。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "是说了，你今晚走不出这个门。"
    "霍山的重刀往地上顿了一下，土面砸出浅坑。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你当我是什么，是来求你施舍真相的？"
    "沈锋把壶嘴转向门的方向，壶把留在自己手边。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "你兄长的事，我比谁都清楚。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "清楚到我自己都不敢在霜降这几天喝酒。"
    "院墙外传来一声犬吠，很快断了。"
    "霍山的左耳缺了一角，右耳却转了半圈，扫向墙外。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "有人。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "是巡夜的，这条街后半夜过两趟。"
    "霍山收回视线，重新落在沈锋脸上。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "今晚你给我一句话。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长是谁动的手，你知不知道名字。"
    "沈锋把葫芦收进怀里，两手空出来。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "知道。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "名字两个字，跟你兄长的名字一样短。"
    "霍山盯着他，金眼在夜里显得更沉。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "念。"
    "沈锋没念，反而抬头看了一眼天色。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "月亮快落了，院里看不清你的脸。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "进屋说。"
    "霍山没动，先把刀横回臂弯，才跟着走。"
    "两人从后门进大堂，堂里的灯比先前暗了一截。"
    "角落那张桌还亮着一盏小灯，碟子推在桌角。"
    "老周没抬头，只把筷子从袖里抽出来，在碗沿上磕了一下。"
    fv_spk_002 "霍爷，坐。"
    fv_spk_002 "老朽耳朵背，你们院里的话没听全。"
    fv_spk_002 "就听着一两个字。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "听见什么说什么。"
    "老周用筷子头蘸了一下酒，在桌面点了一个点。"
    fv_spk_002 "朔州关。"
    "他又蘸了一下，在点的旁边划了一道横。"
    fv_spk_002 "十年前过朔州关的队伍里，有一批兵器的过所，印章对不上。"
    fv_spk_002 "当年关上有个书吏，夜里数过所，数完就没了。"
    "霍山的刀在臂弯里转了半圈，刀鞘磕在桌沿。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "这书吏叫什么。"
    fv_spk_002 "名讳老朽记不全了。"
    fv_spk_002 "只记得是个瘦高个，说话嗓门细，右手缺半根小指；那是关上管过所的旧书吏，缺的是半根小指，不是整爪。"
    "霍山的手停在桌面上，指节压着木纹。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "缺半根小指。"
    "他重复了一遍，声音压得低。"
    fv_spk_002 "嗯。"
    "老周把筷子在袖口上抹净，低头捻起一颗咸豆。"
    fv_spk_002 "后来那批兵器往南走了，走的哪条道，老朽不知道。"
    fv_spk_002 "再后来，黑水陂出了事，两桩事隔了不到一个月。"
    "沈锋在对面坐下，把腰刀解下来搁在桌上，刀尖朝内。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "你这些话，跟捕头说过没有。"
    fv_spk_002 "十年前说过。"
    fv_spk_002 "捕头记了档，档在故纸房，落了灰。"
    "霍山的拇指又按住领口铜扣，这一次按得久了些。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "沈锋，你刚才要念的名字，是不是就是这个缺指的。"
    "沈锋拿壶倒了一碗酒，推到霍山面前，自己没倒。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "先喝。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我不喝。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "那就先坐。"
    "霍山站着没坐，重刀从臂弯卸下来，横放在桌面上。"
    "刀尖朝自己胸口，九斤的刀把桌板压出一声闷响。"
    "他把这口气压下去，下颌又绷紧了一下。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长霍川，临走前给我捎过一封信，信里就一句话。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "信里说，朔州关的过所有鬼，让我别去沾。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "结果他自己先沾了。"
    "角落的老周把咸豆碟往桌心推了半寸。"
    fv_spk_002 "那封信，还在不在。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "在。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "信纸我贴身带了十年，字都磨淡了。"
    "沈锋看着桌上的重刀，又看了一眼霍山按着领口的手。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "信在就好。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "纸上的字淡了，戳记淡不了。"
    "霍山愣了一下，手从领口放下来。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "什么戳记。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "你兄长写信用的纸，是从关上书吏那里领的。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "每一张都有关上的小戳，戳在纸角。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "你回去把信角对着灯看，看那个戳是圆的还是方的。"
    "霍山的呼吸沉了半拍，忽然又笑了一声。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "十年，我从来没看过信角。"
    "他摊开手掌看了看，再收拢成拳。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "好。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "天亮我就回去看。"
    "老周捻完最后一颗豆，把碟子推回桌角。"
    fv_spk_002 "霍爷，还有一句。"
    fv_spk_002 "那缺指的书吏没了以后，关上换了个管过所的。"
    fv_spk_002 "新来的那个，是个独眼。"
    "霍山按着桌面的手背绷起青筋。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "独眼。"
    fv_spk_002 "嗯。"
    "老周说完这句就不再接，低头去收筷子。"
    "沈锋把碗里的酒端起来，自己抿了一口。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "霍山。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "你那把刀过朔州关的时候，入没入册。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "入了。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "册子上写了刀名，写了重量，九斤。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "还画了刀的样子，画册的人手拙，画得歪。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "画歪好。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "画歪了才认得出是谁画的。"
    "霍山盯着他看了一会儿，没问这话什么意思。"
    "沈锋把袖口抬起来，一下一下擦着腰间挂的酒葫芦。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "过所入册的抄本，一壶春外柜有一份。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "铁掌柜替官面上的人抄脚账，抄了有些年头。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "一壶春。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "当铺也管这个。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "管。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "收了什么死当，柜上都要落一笔。"
    "沈锋说得很平，壶把转过来，壶嘴对着门。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "那独眼的，也在册上。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "不急。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长的名字呢。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "我去翻。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "现在。"
    "沈锋把壶放下，站起来。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "外柜这个时辰落了闩。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "明早开柜。"
    "霍山拇指按在领口那枚铜扣上，按了两下。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我等不到明早也行。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "你等得到。"
    "霍山笑了一下，笑着笑着咳了一声。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "沈锋，你还是这个样子。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "什么样子。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "话比刀快。"
    "角落里那声鼾换了个调，老周换了个趴的姿势，没醒。"
    "沈锋重新坐下，把两只空碗摞在一起。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "明早我去外柜，翻到名字就喊你。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "喊不到呢。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "喊不到，就是被人先撕了页。"
    "霍山的手从铜扣上挪开，摊开掌心看了看，又收拢。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "谁会撕那一页。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "撕页的手，不会只有一双。"
    "霍山把重刀从桌上拎起来，收刀入鞘，一声。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "行。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我睡车马店。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "明早几时开门。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "天亮一个时辰后。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我在门口等。"
    "霍山背上刀，走到门边，又停下。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你今晚也别睡太沉。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "随他去。"
    "门开了一下又合上，夜风灌进来，吹得角落那碟咸豆响了一声。"
    "沈锋看着桌上那两摞空碗，提壶给老周的杯子里续了小半杯，没喊醒他。"
    "他自己坐回西角老位子，用筷子头蘸了酒，在桌面上画了一个关卡的形状。"
    "画完看了两息，抬手抹掉了。"
    "他擦了擦空葫芦，把它挂回腰上。"
    "柜台后传来伙计收拾灯罩的动静。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "明早外柜开门，先来一碗热的。"
    fv_spk_001 "沈爷，给您留着灶火。"
    "沈锋把碗筷归拢到桌角，起身往后院走。"
    "经过角落那张桌时，他停了半步。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "碟子给你留着。"
    "老周的鼾声换回了原来的调。"
    "沈锋推开后院的门，院子里的水缸沿上搭着半条木盖。"
    "他掀开木盖看了看水面，又盖回去。"
    "回廊上的灯次第熄了，末了柜台上还留着一点光。"
    "他把腰刀解下来，横放在枕头边上，刀尖朝里。"
    "窗纸外头长街上犬吠一声，叫到半截便散了。"
    "沈锋抬手吹熄了灯。"
    "黑里，他数着脚步声。"
    "车马店方向来的，一双，落地重，走得不快。"
    "到了一壶春门口，停住。"
    "门外没敲门。"
    "站了很久，又原路走回去。"
    "沈锋在黑里把腰刀的位置摸了一下，没动。"
    "灶膛里的余火映出账房门缝一道细线。"
    "线里有影子过去，又回来。"
    "然后什么声音都没有了。"
    "桌上的咸豆碟还留着半碟。"
    "账房的旧台历翻在这一日，边角被人用指头压平过。"
    "霍山站在台阶下面，没抬脚。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "客官，借个地方坐坐。"
    "沈锋看了他一眼，侧身让开门。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "进来吧。"
    "灶膛里还有余火，沈锋拨了拨，火亮起来一点。"
    "霍山进门先用没缺的那只耳朵扫了一圈堂子。"
    "堂子里空的，只有角落那张桌上留着一碟咸豆。"
    "霍山把背上的重刀解下来，横放在桌上，刀尖朝着自己胸口。"
    "他在西角的桌边坐下，斗篷没脱。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "有酒没有。"
    "沈锋从柜后取了一坛，拎了两只粗碗过来。"
    "他把碗墩在桌上，指头在碗沿敲了两下，停住。"
    "酒倒进碗里，不劝，壶把转向自己，壶嘴对着门。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "自便。"
    "霍山端起碗，一口下去半碗。"
    "他放下碗，拇指按了按领口一枚旧铜扣。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "青隘这地方，就你这家店开着门早。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "开店的开得早，不稀奇。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你姓沈。"
    "沈锋拿袖口擦了擦酒葫芦，没接话。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "朔州关的过所上，我跟一个姓沈的同册入的关。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "同名的人多。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "那人使刀，刀尖朝内搁。"
    "霍山看着桌上沈锋那把横放的腰刀，看了很久。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "跟你的搁法一个样。"
    "沈锋把葫芦放下，提壶给他添满。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "喝你的酒。"
    "霍山笑了，笑到一半咳了一声，又端碗。"
    "角落那桌的老周不知什么时候醒着，筷子头在袖口上抹了抹。"
    fv_spk_002 "外头风冷，两位说话轻些。"
    "霍山朝角落看了一眼，声音压低了。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长十年前走的，走在黑水陂。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "过所、尸格、关防的戳，我一路都对过。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "对到青隘，就断了。"
    "沈锋看着他领口那枚铜扣，先看扣，再看他的手。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "铜扣是你兄长的。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "是。他走那年缝在我领子上。"
    "霍山摊开手掌看了看，又收拢。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我不问你认不认得他。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我只问，霜降后第三日，每年坐这个位子的人，是等谁。"
    "沈锋的爪指在壶把上停了一下。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "等一个没来的人。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "等了多少年。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "十年。"
    "霍山又笑了一下，这回没咳。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "巧了，我也是第十年。"
    "他把碗里的酒喝干，碗墩回桌上。"
    "壶空了，沈锋没再提新坛。"
    "老周伏回桌沿，换了个姿势，鼾声换了调。"
    "霍山伸手把重刀收回鞘里，一声。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "沈锋，这名字我要是记错了，你打我。"
    "沈锋把两只粗碗摞起来，端着往柜台走。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "没记错。"
    "霍山在原位坐着，没动。"
    "窗纸外面，天色从灰往白里走。"
    "门口的看门伙计下了门板，第一块，咔的一声。"
    fv_spk_001 "霍爷，起这么早。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "睡不着。"
    "看门伙计继续卸门板，一块一块靠墙立好。"
    "沈锋在柜台后把碗洗了，水声很轻。"
    "霍山的拇指又按了一次领口，按完，手垂回桌沿。"
    "角落那碟咸豆被老客捻去了几粒，还剩小半碟。"
    "沈锋擦干手，从柜后取了账本翻开。"
    "账本上昨日的末一行，墨迹还没干透。"
    "他提笔，在天头补了一个日期。"
    "补完，笔搁在笔山上。"
    "霍山看着他写完，才开口。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "今日黄昏，你还在这个位子。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "老位子。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "那我黄昏再来。"
    "霍山起身，把斗篷领子拢了拢，往门口走。"
    "走到门板边，他停了半步，回头看了一眼西角的桌子。"
    "桌面上还留着壶底一圈湿印。"
    "他跨出门槛，脚步落地重，往车马店方向去了。"
    "老客在角落里蘸了酒，在桌面画了一道短痕，画完没抹。"
    "沈锋收拾西角的桌子，把湿印擦掉。"
    "擦完，他把壶添满，壶嘴照旧对着门。"
    "账本还摊在柜台上，日期那一行的墨慢慢干成灰黑。"
    "长街上，第一辆板车碾过石面，轱辘声由远到近。"
    "看门伙计把最后一块门板靠好，回身掸了掸肩上的灰。"
    "灶膛里的火沈锋压小了，留一口给晌午。"
    jump vn10_ch09

# ---------- Ch09 ----------
label vn10_ch09:
    $ vn3_bgm("day")
    scene bg vn10_shuo_shu_tai  # asset-inject:bg
    # CG: CG10《碎碗拍案》：粗陶碗在爪中碎开，酒水顺指缝滴落
    "说书台上一盏油灯，灯芯剪过，火苗稳。"
    "苏三立在台口，醒木搁在右手边，折扇拢在左爪。"
    "台下座上七八分满，沈锋坐在西角老位子，斗笠推到桌角。"
    "霍山坐在他斜对面，重刀横在桌下，没上手台。"
    "柜边的铁掌柜拨了两下算盘，又停了。"
    $ vn3_focus("sujingyan", "angry")  # asset-inject:focus
    sujingyan "场钱三十文，列位随意，苏某只收茶水。"
    "他把一个木匣推到台沿，匣口敞着。"
    "有个伙计往匣里丢了几枚铜钱，当啷两声。"
    "苏三醒木一放，案板一响，满堂静了半息。"
    $ vn3_focus("sujingyan", "sad")  # asset-inject:focus
    sujingyan "列位，上月苏某受人所托，编了这本真事。"
    "折扇一开，扇面上没字，只一面旧白旗的图样。"
    "他从案下抽出一册话本，书页折了一角，折角正停在白旗那一段。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "话说霜降前后，朔州道上有一桩旧案。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "两位刀客，结义同行，护一车官银过黑水陂。"
    "台下角落酒客把酒碗转了半圈，耳朵竖起来。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "行到陂下，风紧，白旗起，号令本该同进同退。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "可有一人先动了。"
    "折扇在他爪里摇了两下，慢下来。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "他先动，先退，先出刀。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "兄长挡在车前，替他挨了那一刀。"
    "醒木搁在案上没动，苏三尾尖贴着案沿轻拍，节奏忽然乱了，半晌才顺过来。"
    "台下没人出声，只有碗沿磕牙的轻响。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "列位猜，那人是谁。"
    "他顿住，扇子开到一半，停在那儿。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "苏某不说名姓，只说四个字，背信弃约。"
    "西角桌上，沈锋拿袖口擦了一下酒葫芦，没抬头。"
    "霍山的爪落在碗上。"
    "碗是粗陶，碗壁有先前的细纹。"
    "他捏下去，先是没声音，然后咔的一声，裂纹爬过碗底。"
    "半只碗在他爪里碎开，酒水顺着指缝滴在桌面上。"
    call vn10_cg_mount_cg10  # CG 挂载: cg10
    "满堂的头都转过来。"
    "苏三的扇子当场合上了。"
    "他往台下看，看清了那张虎脸，看清了指缝里的碎陶。"
    "尾尖拍子又乱了半息，停在案沿外头。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "列位，茶水管够。"
    "他把话本往案里挪了半寸，折角那页朝下扣住。"
    "铁掌柜从柜台后探出身，看了一眼西角，又看了一眼台口。"
    $ vn3_focus("qiantong", "angry")  # asset-inject:focus
    qiantong "霍爷，碗钱记柜上。"
    $ vn3_focus("huojun", "angry")  # asset-inject:focus
    huojun "记我的账。"
    "霍山摊开左掌，碎陶一片一片拣出来，码在桌角，再收拢五指。"
    "沈锋把空了的碗往霍山那边推了推。"
    $ vn3_focus("shenfeng", "angry")  # asset-inject:focus
    shenfeng "换一碗。"
    "霍山没接话，拇指按了一下领口的铜扣。"
    "台上苏三重新开了扇，摇得比先前快。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "书归正传，那白旗之下，还有下文。"
    "醒木抬起来，没落下去。"
    "他眼睛扫过西角，扇子又合了一次，才慢慢张开。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "下文里，有一个人欠的，不止一条命。"
    "霍山笑了，笑完咳了一声。"
    $ vn3_focus("huojun", "sad")  # asset-inject:focus
    huojun "接着说。"
    "他敲了两下桌面，指头停在第二下上没抬起来。"
    "苏三的尾尖压平了，贴着案沿不动。"
    "苏三把醒木往案角挪了半寸，扇子搭在腕上没摇。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "那白旗插下第三日，城里换了主事的人。"
    "台下的酒客停了筷子，几双耳朵一齐转过来。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "主事的这位，面上带笑，袖里带账。"
    "他把折扇在爪心一转，扇面朝外亮了一亮。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "账上头一笔，就是西角那位霍爷，他兄长的命。"
    "霍山的碗墩在桌上，酒没洒出来一滴。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "苏三。"
    "台上的人尾尖抖了一下，又贴回案沿。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "列位莫急，苏某说的是话本，话本有话本的讲法。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "这话本，谁雇你编的。"
    "苏三扇子合上了，合得很慢。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "话本就是话本，列位听个热闹便好。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "钱从哪个门进来的，你从哪个门说出去。"
    "西角的沈锋提了壶，往霍山空碗里续了半碗。"
    "壶嘴对着门，他把壶放回原处，没说话。"
    "柜台后的铁掌柜探出半个身子，又缩了回去。"
    $ vn3_focus("qiantong", "sad")  # asset-inject:focus
    qiantong "霍爷，台上的事归台上，莫扰了满堂客人雅兴。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "雅兴。"
    "他笑了一声，笑完拇指在铜扣上按了第二下。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长的命，几两银子一个字。"
    "苏三的折扇在爪里转了半圈，没张开。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "霍爷，苏某吃的是开口饭，饭碗上头有人按着。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "按着的是手，还是印。"
    "台上静了一息，尾巴尖拍了案沿一下，乱了半息。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "这段书，苏某上月才接的，底本有人送来，苏某照本编的。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "底本现在何处。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "编完了，就交回去了。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "交给谁。"
    "苏三把醒木拿起来，又放下，没拍。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "霍爷，下头还有半本没说完，列位还等着听下文。"
    "满堂酒客里有人小声接了一句，说苏先生接着说。"
    "也有人没接话，碗沿抵着吻部，眼睛在两人之间来回。"
    "霍山站起来了，九斤的重刀还横在桌上，他没碰。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "底本上写我兄长什么。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "写他守的白旗底下，还压着一条暗账。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "暗账。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "底本上是这么写的。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "底本是人手，还是印戳。"
    "苏三的扇子攥紧了，扇骨在爪心里响了一声。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "有印，也有字。"
    "霍山往台前走了两步，靴底把台板的灰踏出一声。"
    "沈锋的爪搭上刀鞘，没拔，也没开口。"
    "苏三退了半步，后腰抵住案沿，醒木在案上蹭了一下。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "霍爷，苏某把话说全，你听了再动。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "说。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "底本送来那晚，来的人蒙着面，左手缺一根爪；那是台口递底本的夜路来客，左手，与堂里坐客无干。"
    "霍山站住了，金眼压下来，肩宽把台前的灯挡去半边。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "钱呢。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "铁掌柜的经的手，苏某只领了编书那份。"
    "柜台后铁掌柜的脸从酒架后露出来，两爪举在胸前。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "霍爷，小柜只是代转，银子上头有戳，小柜没敢看。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "戳是什么样。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "方印，角上带一横，其余小柜实在不知。"
    "沈锋把袖口在空葫芦上擦了一下，又擦了一下。"
    "霍山回头看他，他只朝台上抬了抬下巴。"
    "苏三摸出话本，从案下捧上来，纸角折过的地方又折了一道。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "抄底本时苏某留了心，折角处照原样折的。"
    "霍山没接书，只把掌摊开，看了看，又收拢。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "后半本谁定的调子。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "来人留了话，说白旗之下必有亏空，苏某只管编圆。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "编圆了，几两。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "编书三十两，交回底本另算。"
    "霍山咳了一声，笑比先前那次短。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "三十两。"
    "他把桌上的重刀拎起来，没入鞘，刀尖斜斜点着台板。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长守白旗那夜，城门没开。"
    "苏三的醒木在案上没再动，扇骨茬口朝下压着话本。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "苏某编书时，只当是编书。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "现在呢。"
    "扇子又合了一次，才慢半拍张开。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "现在苏某想把后半本的调子，问过霍爷再定。"
    "台下有人把碗搁下了，搁得很轻。"
    "沈锋提起壶，给自己也倒了一碗，倒完把壶放回原处。"
    "苏三把话本翻到折角那一页，捧着，没往下念。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "沈爷，这一页的印文，你在北边见过没有。"
    "沈锋看了纸角一眼，先看戳记，再看折痕。"
    $ vn3_focus("shenfeng", "sad")  # asset-inject:focus
    shenfeng "见过。"
    "苏三把话本又往台沿挪了半寸，印文那页朝外。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "见过，就是见过的意思。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "那苏某问下一句。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "北边那一案，案卷上写的凶手，是一个人，还是两个人。"
    "台下的碗一只接一只停了响。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "一个。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "案卷是这么写的。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "苏先生接着问，问刀是谁的，也问人是谁杀的。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "书里有这一段。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "持刀的姓霍，杀人的，书上没写姓。"
    "霍山的拇指按在领口铜扣上，按了一下，又按一下。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "没写姓。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "好一个没写姓。"
    "他端起碗，没喝，指节扣在碗沿上。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "编书的时候，这个姓是怎么落的笔。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "落笔之前，有人给过苏某一锭银子。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "银子说，这一页的姓，空着。"
    "霍山的指节压下去。"
    "碗沿裂了一道缝，酒顺着裂缝淌到桌面上。"
    "他没有低头看那只碗。"
    "沈锋的爪按在桌沿上，往下压了半寸，没说话。"
    "霍山看了那只爪一眼，把裂碗放下，没推回去。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "银子。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "多大一块。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "五两。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "现锭，边角有官戳。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "钱呢。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "钱在哪儿。"
    "苏三的尾尖拍了两下，第二下停住。"
    "他弯腰，从台板后摸出一个布包，解开，银锭搁在台上。"
    "银锭边上摞着三十文铜钱，码得整整齐齐。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "锭子退霍爷。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "场钱三十文，是这两晚列位坐下来的茶水，记在场账上。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "苏某分不清哪一文该留，索性都摆出来。"
    "霍山盯着那锭银子，看了很久。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "谁递的。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "没露脸。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "从门缝底下塞进来的，包银子的纸还在。"
    "他把手伸进袍袖，摸了一下，没拿出来。"
    "沈锋把爪从桌沿收回去，提起壶，往霍山那只裂碗里续了半碗。"
    "酒线碰到裂缝，渗下去一点，他停了手。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "喝。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "听完再动。"
    "霍山没喝，也没推碗。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "苏先生。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "后半本，姓还空不空。"
    "折扇合上了，扇骨茬口抵在话本封皮上。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "苏某想听霍爷自己说。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "说完，苏某照实写。"
    "台下有人小声说了句什么，旁边的人拿肘碰了他一下。"
    "霍山摊开右掌，看了看，再收拢。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "好。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我先问最后一件事。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "那锭银子上的官戳，是朔州关的，还是青隘的。"
    "苏三捧起银锭，凑到灯下，指腹在边角蹭了蹭。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "青隘的。"
    "霍山的指头在桌面上敲了两下，停住。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "沈锋。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "这锭银子，你认不认得。"
    "沈锋看了一眼戳记，没去碰。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "不认得。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "戳子的手艺，认得。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "说。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "一壶春外柜的收戳。"
    "台下第三排，一个角落里的酒客把斗笠往上抬了半寸。"
    "苏三把银锭放回原处，三十文铜钱仍压在旁边。"
    "他掏出说书台边挂的小账板，拿炭笔在上面划了一道。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "场钱三十文，退银五两，记好了。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "列位今晚这一场，算苏某请。"
    "炭笔搁回账板边上，笔头朝着台下。"
    "霍山把裂碗端起来，就着裂缝那一面，把半碗酒喝了。"
    "碗放回去，裂缝朝里。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "讲吧。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "从塞银子的那个晚上讲起。"
    "苏三把醒木往台角挪了半寸，离酒碗远些。"
    "折扇在爪里合着，扇骨抵住台沿。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "那晚一壶春外柜关门早。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "柜上就一个人，收戳、入册、锁箱，三件事。"
    "折扇开了一半，又合回去。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "银子进箱之前，册子先记一笔。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "记的是茶砖二十担，照市价折银五两三钱。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "银子是五两整。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "册上写五两三钱。"
    "霍山的指头在裂碗沿上敲了一下，停住。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "三钱去哪了。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "苏某没见过那本册子。"
    "折扇合上，扇尖点在台板上。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "苏某只见过收戳盖过的那张回单。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "回单也在柜上誊了一份，誊的那份入册。"
    "台下第三排的酒客把碗放下，没出声。"
    "沈锋提起壶，给霍山的裂碗续了半碗。"
    "壶把转回自己手边，视线没离门口。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "回单原件呢。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "按柜上的规矩，原件三日一焚。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "那批是霜降前两日焚的，灶在后院。"
    "苏三的尾尖在台板后拍了两下，第二下慢了半息。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "焚灶的灰，谁倒。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "看门的伙计，倒进后巷的灰堆。"
    "霍山笑了笑，笑完咳了一声。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "灰堆，灰堆好。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "纸灰烧不干净，边上总有没过火的。"
    "他把裂碗推开半寸，掌心摊开看了看，收拢。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "谁让你去外柜问的这一笔。"
    "折扇在爪里停住，没开。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "上月初八，有人递了定钱。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "要苏某编一段真事，说一壶春替人洗过一笔银子。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "讲的时候要指名道姓，讲完付尾款。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "名字。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "字条上没落名。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "定钱是三十文，跟今晚这堆一个数。"
    "台下第三排的酒客站起来，斗笠压着眉，往后门那边走。"
    "沈锋的爪按在腰刀鞘上，没拔。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "捕头来之前，谁也别动。"
    "那人停在门槛，回头看了看说书台。"
    "苏三把醒木拿起来，往台板上一放。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "列位慢走，明晚照旧开讲。"
    "那人推门出去，门闩弹回来响了一声。"
    "霍山站起来，重刀从桌下提出来，没入鞘，提在爪里。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "后巷的灰堆，现在还有多少没清。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "看门伙计隔三日清一次。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "今早清过一回。"
    "霍山走到台前，仰头看台上的人。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你收了三十文，讲了一半。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "尾款没付，后半段不算数。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "后半段是什么。"
    "折扇裂了声，扇骨从中间豁开一道茬口。"
    "苏三低头看了看爪里的裂扇，把折角抚平一回。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "字条背面还有一行小字。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "讲完那一晚，去后巷灰堆，把没烧尽的东西收走。"
    "霍山的掌垫按在台沿上，台板咯了一声。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "收走的，现在在哪。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "苏某没去。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "今早的灰，伙计倒进了黑水陂。"
    "沈锋把酒葫芦拿起来，袖口擦了一下，又放下。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "黑水陂回映，水浅。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "今夜退水，明早能下脚。"
    "霍山把裂扇从苏三爪里抽出来，对着灯看了看茬口。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "扇子我拿着。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你跟我走一趟黑水陂。"
    "苏三把小账板从台边摘下来，炭笔别回板侧。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "苏某这份工，明晚还得开讲。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "明晚的事，明晚说。"
    "霍山转身往外门走，裂扇插在腰后。"
    "沈锋把三十文铜钱扫进爪心，压回银锭旁边。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "徒弟，收台。"
    "台下角落里，那碗没动过的酒还搁在原处。"
    "霍山推开后门，院里的灯笼剩一盏还亮着。"
    "苏三跟在后头，下台时把折角抚平了一回，又抚平第二回。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "霍爷慢走。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "夜里水边滑，苏某这双腿不上秤。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "滑就抓着我肩。"
    "沈锋收了台边的银锭，压进柜台抽屉，锁头咔的一声。"
    "宋青从大堂里跑出来，手里攥着那只没动过的酒碗。"
    $ vn3_focus("songqing", "angry")  # asset-inject:focus
    songqing "师父，那碗酒，角上那位还留着。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "扣在案上，明早他自己来倒。"
    "宋青把碗扣进案底，又数了一遍柜台上的铜钱。"
    $ vn3_focus("songqing", "sad")  # asset-inject:focus
    songqing "三十文，一分不少。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，要不要点灯跟着去。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "不点。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "黑水陂那头，人多灯亮反而招事。"
    "沈锋从柜台后取了腰刀，连鞘挂回腰上，刀尖朝内。"
    "霍山在院门站定，没缺的耳朵先往巷口扫了一圈。"
    "巷口没人，只有檐水滴在石阶上，一声一声。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "走。"
    "三人出了后门，沿巷子往北，脚下是湿石板。"
    "巷子里酒气淡下去，换上泥腥味。"
    "苏三把说书袍下摆撩起来掖在腰间，尾尖扫过墙根。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "霍爷。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "到了水边，苏某该做什么。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "站高处，看水。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你眼睛好，认人认物，比认路强。"
    "苏三的折扇空着，爪里捏了捏扇轴，扇骨没声。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "认物行。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "认人，苏某认出来的那位，今晚不在台上了。"
    "霍山没接话，脚下的步子没慢。"
    "沈锋走在最后，左手扶着腰刀，右手空着。"
    "黑水陂到了，水面比白天窄了一半，露出两道石梁。"
    "退水贴着泥面走，泥面上一道一道水痕往外爬。"
    "霍山把裂扇从腰后抽出来，举到眼前，对着水面的反光。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "苏三。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "扇骨上的茬口，你摸过几回。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "一回。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "裂的时候苏某在台上，醒木刚落下。"
    "霍山把扇子递过去，苏三接了，拇指压在茬口上。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "断口是新茬，不是旧裂。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "苏某这扇子使了六年，没受过潮。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "那就是有人接了手。"
    "沈锋蹲下去，爪背贴着泥面，又抬起来闻了闻。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "泥底下有木屑。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "往石梁缝里看。"
    "霍山提着刀走到石梁边，单膝跪下去，没缺的耳朵贴向水面。"
    "梁缝里卡着半片木料，颜色跟扇骨一样深。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "苏三，过来看。"
    "苏三凑过去，鼻尖几乎贴着泥。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "是扇骨。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "这半片，跟苏某爪里那半，茬口能对上。"
    "苏三把裂扇往梁缝上比，两道断口一碰，严丝合缝。"
    "霍山伸手，把扇子和那半片木料一起扣进掌心。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "谁的爪能碰到梁缝。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你台上的人里，谁离这扇子最近。"
    "苏三的扇子合上了，话慢了半拍。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "收台的是徒弟。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "可徒弟收的是台面，扇子压在话本底下。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "话本底下，还有一份账。"
    "沈锋站起身，拍了拍爪上的泥。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "账在谁的爪里。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "小账板，苏某随身带着。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "炭笔别在板侧，数字没动过。"
    "霍山把那半片扇骨塞进怀里，按了按领口没有铜扣的位置。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "回去再看。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "水里看东西，眼睛先坏。"
    "水声在石梁底下换了个调，退到更深的一层。"
    "苏三把空扇轴捏在爪心，尾尖拍了两下，停住了。"
    jump vn10_ch10

# ---------- Ch10 ----------
label vn10_ch10:
    $ vn3_bgm("tension")
    scene bg vn10_da_tang_xi_jiao_san_zuo  # asset-inject:bg
    # CG: CG11《木牌对疤》：半块队记木牌与右眉旧疤，两桌之间一人拦位
    "门帘先动，一只爪伸进来，掌垫厚得压弯了竹帘骨。"
    "四条汉子进堂，为首那个肩上扛铁棍，棍头包黑布。"
    $ vn3_focus("huojun", "angry")  # asset-inject:focus
    huojun "堂子里没说书的。"
    thug "我们要的不是说书的。"
    "为首那条扫了一眼西角，铁棍从肩上卸下来，竖在身侧。"
    thug "霍爷，借一步说话。"
    $ vn3_focus("huojun", "sad")  # asset-inject:focus
    huojun "桌子没搬，椅子还在，要说话就过来。"
    "霍山的拇指按上领口，按了个空，又把手放回桌沿。"
    "西角沈锋没起身，倒酒的手停在半空，壶把慢慢转向门。"
    "门帘又响，宋青背着钱袋进来，先看见的是四条生毛色的影子。"
    "他把钱袋往柜台上一放，没卸肩，径直从堂子中间斜插过去。"
    $ vn3_focus("songqing", "angry")  # asset-inject:focus
    songqing "这是一壶春，收账的进来了，找人的请出去。"
    "尾巴竖成一根棍，右耳往后压，左耳朝前。"
    thug "小子，堂子里没你的事。"
    "为首那条抬掌就推，掌垫结着老茧，不快，也不收力。"
    "宋青横身挡在霍山桌前，脚跟没挪，整个被拍飞出去。"
    "他撞翻一张条凳，后背擦过桌角，滚到门槛边才停住。"
    "钱袋从柜台滑下来，铜钱滚了一地。"
    "霍山的椅子响了半声，他的爪先按住的是桌上的重刀。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "手别动。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "他拍的是个后生，这一下算他的。"
    "宋青趴在地上，耳朵先立起来，鼻子冲着门槛内侧嗅了一下。"
    "沈锋的腰刀连鞘躺在门槛边，是方才宋青撞翻凳子时震落的。"
    "宋青撑起半边身子，前爪没去捂后腰，先够那柄刀。"
    "爪垫压上刀鞘，他把刀拽到怀里，人跪着，刀横在膝前。"
    "腰侧短刀也出了半鞘，他看了一眼，又自己按了回去。"
    $ vn3_focus("songqing", "sad")  # asset-inject:focus
    songqing "师父的刀在这。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "谁再往前一步，我先出鞘。"
    thug "拿个空鞘吓人。"
    "为首那条又跨了半步，铁棍在手里转了半圈。"
    "宋青跪着没动，刀横在膝上，拇指抵住鞘口。"
    "尾巴贴着地，绷得笔直，右眉的旧伤在灯下发白。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "沈锋。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你的徒弟，替一个刚认识的虎挡了掌。"
    "沈锋在西角把碗放下，碗底磕出一声轻响。"
    $ vn3_focus("shenfeng", "angry")  # asset-inject:focus
    shenfeng "徒弟的账，记我头上。"
    "他没起身，只把壶盖扣好，壶嘴仍对着门。"
    "为首那条回头看了看西角，又看了看门口。"
    thug "一壶春今晚的事，我记下了。"
    "四条汉子退出去，门帘落了三下才停。"
    "宋青跪在门槛边没动，先把手里的腰刀举过头顶。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，刀没磕着。"
    "沈锋走过去，接了刀，插回腰侧，顺势把他从地上拎起来。"
    $ vn3_focus("shenfeng", "sad")  # asset-inject:focus
    shenfeng "后腰呢。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "擦了下桌角，不碍事。"
    "沈锋的爪在他后腰按了两下，宋青的尾巴抖了一下，又竖回去。"
    "霍山把散在地上的铜钱一枚一枚拾起来，放进钱袋，搁回柜台。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "掌柜的，这个月他护了我一下。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "记我账上。"
    "铁掌柜从柜台后面探出半个身子，接过钱袋，点了两遍。"
    $ vn3_focus("qiantong", "angry")  # asset-inject:focus
    qiantong "十文，一枚不少。"
    "宋青把衣襟里的旧木牌摸出来看了一眼，绳头还硬，又塞了回去。"
    "霍山抬爪，指头在他头顶敲了一下，不重。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "下次先躲。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "躲不开的。"
    "尾巴扫过柜台面，扫落一层浮灰，铁掌柜拍了拍柜台，没说话。"
    "宋青把木牌重新塞回衣襟，绳子在颈后绕了两道，结头压进领口。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "牌子上刻的什么。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "一个队记编号。"
    "霍山的视线停在他右眉那道旧伤上，停了很久。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "这道疤，哪年留的。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "记不清了。师父收容我那年就有了。"
    "霍山抬起手，拇指碰了碰自己右眉骨同形的疤，指腹压了一下才放下。"
    call vn10_cg_mount_cg11  # CG 挂载: cg11
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "巧。"
    "宋青的耳朵竖起来，又慢慢伏下去。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "你那只虎，看我做什么。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "看个熟人。"
    "柜台后铁掌柜清了清嗓子，把账本翻开一页。"
    $ vn3_focus("qiantong", "sad")  # asset-inject:focus
    qiantong "霍爷，您方才说要报账。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "对。褡裢里四百六十文，是这个月他替我跑腿的工钱，一枚不少，掌柜的过目。"
    "铁掌柜接过褡裢，铜钱倒在柜面上，数了一遍，又数了一遍。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "四百六十文，对上了。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "米行那边还欠着账，月底结。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "月底见真章。"
    "霍山把空褡裢折起来，收进斗篷内袋。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "四百六十文，买他一句话都不够。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "霍爷这句话什么意思。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "没什么意思。"
    "宋青端起柜台上的烫酒壶，往西角走，步子放慢，壶里的酒一滴没洒。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "霍爷的碗还在老位子。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "放回去。"
    "宋青把碗墩在霍山桌角，指头在桌沿敲了两下才停住。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "米行的欠条，押到月底。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "记我账上。"
    "霍山盯着他右眉看，宋青扭过头去，尾巴竖成一根棍。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你师父收你那年，有没有旁人看见。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "酒馆后门外，砖地上。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "你问这个做什么。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "不做什么。"
    "霍山摊开掌看了看，又收拢，指节捏得发白。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "喝酒。"
    "宋青没动，短刀在腰侧，手握在刀柄上没松。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "你到底是谁。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "一个过路的。"
    "西角桌边沈锋拿袖口擦酒葫芦，一下，又一下，壶嘴始终对着门。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "徒弟。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "壶里的酒凉了。"
    "宋青回头看了一眼壶，又回头看霍山，尾巴竖着没放下来。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "他看我眉疤看了三回。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯。"
    "沈锋把葫芦搁下，斗笠往前推了半寸，压住桌角。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "添酒去。"
    "宋青应了一声，脚没挪，短刀出半鞘，又自己按回去。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，他刚才问收容那年。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "我知道。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "添酒。"
    "宋青这才转身去柜台，尾巴在转身时扫了一下凳腿，走得慢，耳朵一直伏着。"
    "霍山的碗空了，他没催，指头在碗沿敲了两下，停住。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "他这脾气，随谁。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "随他自己。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "收容他那年，后门外那件斗篷，是什么颜色。"
    "沈锋擦葫芦的手停了，葫芦口朝下，控了控，没有酒。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "黑的。"
    "霍山笑了一下，笑完咳了一声。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我这件也是黑的。"
    "沈锋把葫芦收进怀里，抬眼看他，蓝灰的眼没什么波动。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "天下黑斗篷多了。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "是，多了。"
    "霍山拇指按住领口的铜扣，按了一下，又按一下。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "这扣子，也是我兄长的。"
    "沈锋没接话，把桌上的空碗翻过来，扣在桌面。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "酒钱记柜上。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "记他账上。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "记谁账上，柜上有数。"
    "柜台那边宋青拎着酒壶往回走，脚步声停在两桌之间。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "谁记账上。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "添酒。"
    "宋青把酒添满，壶把冲着自己，退到师父桌边站定，尾巴压平，手没离开刀柄。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "月底见真章。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "月底是几号。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "霜降后第三十日。"
    "霍山把碗墩在桌上，碗底磕出一声脆响。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "好，月底我来对账。"
    "沈锋拿袖口擦葫芦，葫芦还是空的，擦了两下收了手。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "老位子。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "老位子。"
    "宋青站在两桌中间，右手攥着刀柄，指节一节一节收紧，没松。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "霍爷，我师父收我那年，你不在青隘。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我说了我路过。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "那夜落的是灰雨，你斗篷下摆没有雨水印。"
    "霍山摊开掌看了看，掌心朝上，又收拢握成拳。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "眼睛倒尖。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "护师父的，眼睛都得尖。"
    "霍山看了一眼沈锋，又看了一眼宋青站的位置，正卡在他和西角桌中间。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "好徒弟。"
    "沈锋倒酒，碗空了才提壶，倒完壶放回原处，壶嘴仍旧对着门。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "他投到我门下那年起，就跟我要一样东西。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "什么东西。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "他那块队记编号牌。"
    "霍山的指头在碗沿敲了两下，停住，停得很长。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "编号多少。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "牌上刻的是队记，不是姓刻。"
    "霍山笑了一下，咳了两声，拇指把领口铜扣按得转了半圈。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "队记编号，好记。"
    "宋青尾巴绷直，耳朵伏平，攥刀柄的爪收得更紧。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "本来就是。"
    "霍山把重刀从桌面拿起来，刀尖朝自己胸口，慢慢收进鞘里，一声。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "月底对账，一人一笔。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "我的账我自己对。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "行。"
    "霍山起身，斗篷下摆扫过凳腿，钱袋留在柜台上没动。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "掌柜的，房钱押柜上，月底一起算。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "押几日。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "押到月底。"
    "铁掌柜把铜钱扫进抽屉，账本合上，压了一块镇纸。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "月底见真章。"
    "宋青攥刀柄的爪慢慢松开，尾巴放下来，扫了一下柜台边角。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，他也有一道疤。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "跟我这道，是一个位置。"
    "沈锋拿袖口擦酒葫芦，擦了三下，把葫芦放进怀里。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "添酒去，别站着。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "哦。"
    "霍山的手推在门板上，门开了一条缝，风灌进来，吹得灯焰歪了一下。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "沈锋。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "门没关，走就是。"
    "霍山没回头，肩上斗篷蹭过门框，停下来，站了半息。"
    "宋青端着烫酒壶从灶间出来，走得不快，壶口一滴没洒。"
    "他绕过条凳，横身先一步站到霍山跟前的过道里。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "客官，你的酒。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我没叫酒。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "掌柜的叫的，记你账上。"
    "霍山金眼落下来，从宋青头顶扫到腰侧的短刀，又扫回那道右眉的旧伤。"
    "他把门推开半扇又合上，转身，走回来。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "几两。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "酒钱月底一起算，月底见真章。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "谁教你的话。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "我师父。"
    "霍山哼了一声，在桌边站定，没坐。"
    "宋青把酒壶墩在桌上，转身去够空碗，腰间褡裢的绳结挂上了条凳角。"
    "褡裢落开，账绳滑出来，连着半张欠条，垂在桌沿外面。"
    "纸角发黄，戳记磨得只剩半个印，绳头是新打的结，硬。"
    "霍山的视线钉在那半张纸上，左耳缺角转了过来。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "拿过来。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "这是我师父的账，不给看。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "上头写的名字，你认得几个。"
    "宋青尾巴绷紧，短刀在鞘里出了半寸。"
    "他低头去看那半张欠条，爪捏着账绳没松。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "字我不认得，戳记认得，霜降年上的戳。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "哪一年霜降。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "牌上没写年份。"
    "霍山伸手，两指夹住纸角，往外抽了半寸。"
    "宋青攥绳，两个人谁都没动，灯焰又歪了一下。"
    "霍山看罢纸角，再看那道眉疤，握刀的手松了一线。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "绳头是新结的。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "上个月才换的绳。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "牌呢。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "不给看。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我问的是牌，不是你。"
    "宋青把账绳绕两道塞回褡裢，木牌从衣襟里摸出来，又按了回去。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "牌背的刻痕，苏先生说认不全。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "苏三说的。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "他上月来问过一回，师父没让他看。"
    "霍山摊开掌看了看，又收拢，指头在桌沿敲了两下，停住。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你师父，姓沈。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "嗯，我先喊师父再答话，你要问就等他答。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "急什么。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "你没坐，酒要凉了。"
    "霍山拉开条凳坐下，重刀解下来横放桌面，刀尖朝自己胸口。"
    "宋青尾巴垂下来，扫了下凳腿，耳朵立着没动。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "欠条上几个名字。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "三个，我只认得一个。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "哪个。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "不告诉你。"
    "霍山又笑了一声，笑到一半咳了一下，抬手按了按胸口。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你师父教的规矩。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "账上的人，只有师父能动。"
    "霍山拇指按住领口铜扣，按了一下，没解。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "那这半张，是谁让你掉出来的。"
    "宋青低头看条凳角，尾巴尖僵住，耳朵压平了半分。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "……挂的。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "挂多久了。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "记我账上，行不行。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "酒钱和这个，一回事吗。"
    "宋青没答，把空碗摞起来，抱在怀里，退了半步。"
    "霍山的手从铜扣上放下来，落在重刀的刀柄边，没握。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "月底，我来对账。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "对哪本。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你师父知道。"
    "柜台那边，铁掌柜翻开账本又合上，镇纸往左挪了一寸。"
    "沈锋坐在老位子，没抬头，指节在桌面上敲了一下。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "徒弟，添炭。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "哎。"
    "宋青应了，路过霍山桌边，把褡裢的绳结又绕了一道。"
    "那半张欠条的纸角，从褡裢缝里探出来，被霍山的金眼看了一路。"
    "宋青走到灶间门口，回头，霍山已经在给自己倒酒了，壶嘴冲着门。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "壶把转过去。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "为什么。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "壶把冲自己，壶嘴冲门，师父的规矩。"
    "霍山掌根压住壶身，把壶把转到自己面前，壶嘴转回门口。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "记下了。"
    "宋青尾巴扫过门框，钻进灶间，炭火把他影子拉长又截断。"
    "灶间炭火声隔着门板传出来，大堂里只剩霍山那桌还亮着一盏灯。"
    "沈锋坐在西角老位子，袖口一下一下擦着酒葫芦，擦完套回腰间。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "霍山。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "嗯。"
    "霍山把碗墩到桌上，指头在桌面敲了两下，停住。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "十年了，你就坐这个位子。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "老位子。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我问的不是位子。"
    "沈锋提壶，给霍山的空碗续上，倒到八分就收了手。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "先喝酒。"
    "霍山没碰碗，拇指按了按领口的铜扣，按了两回。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长的案子，卷宗里写着青隘。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你在这儿十年。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你先开口，还是我先开口。"
    "沈锋把斗笠往前推了半寸，压住桌角，蓝灰眼落在灯芯上。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "酒凉了。"
    "霍山笑了一声，端碗一口喝干，碗底在桌上磕出一声响。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "好，先喝酒。"
    "灶间门响，宋青端着一壶烫酒出来，走得慢，一滴没洒。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，烫酒一壶，给那位爷添上。"
    "宋青把壶放下，眼睛盯着霍山腰间的九斤重刀，尾巴竖成一根棍。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "小子，你师父教过你几手。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "月底见真章。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "月底。"
    "宋青把木牌从衣襟里按了按，绳结绕了两道，退到柜台边上。"
    "柜台后铁掌柜拨算盘，珠子拨得比平时响。"
    "角落酒客把碗转了半圈，又转回去，没说话。"
    "霍山的手落在刀鞘上，没解，指腹顺着鞘口的旧磨痕摸了一遍。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "沈锋，这刀十年没开过鞘。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你的刀呢。"
    "沈锋的爪在桌面下动了动，右爪缺的那根爪扣着桌沿。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "刀在。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "拿出来看看。"
    "沈锋没动，倒酒不劝酒，自己碗里空着，也没提壶。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "刀不看病。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我看病。"
    "霍山笑了，笑完咳了一声，用手背压住嘴，压了半晌才放下。"
    "他把重刀解下来，横放到桌面，刀尖冲着自己胸口。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "九斤，朔州关入的册。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你那把，几斤。"
    "宋青的手按在腰侧短刀柄上，攥紧了，没出鞘。"
    "沈锋拿袖口擦空葫芦，擦了三下，把葫芦放回桌上。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "够用。"
    "后门方向传来两声敲门，不急，一长一短。"
    "宋青的耳朵先竖起来，尾巴横着扫了柜台帮一下。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，后门的暗号。"
    "沈锋站起来，斗笠往上一推，露出左眉旧疤。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "徒弟，看堂子。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "哎。"
    "宋青横身站到霍山桌前，先把话说了才挪的脚。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "那位爷，刀留在桌上，人别动。"
    "霍山金眼看他从头看到尾，看到那根竖着的尾巴，停了停。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你拦我。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "我拦你。"
    "霍山把摊开的掌翻过来看了看，再收拢，坐回了凳子上。"
    "沈锋掀帘出了大堂，靴底声过了后院，落在后门那边停住。"
    "看门伙计从后门缝里挤进来，帽檐压得低，手上拎着一个湿布包。"
    "宋青迎上去，接过布包，掂了掂，交给灶间方向。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "放灶上温着，师父回来要。"
    "伙计点头缩回去，后门闩落，一声。"
    "宋青回到柜台边，尾巴放下来了，手还搭在刀柄上没挪开。"
    "沈锋从后门那头回来，斗笠重新压低，手里多了半页折好的纸。"
    "他把纸放在灯下，先看戳记，再看纸角，指尖在纸角停住。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "掌柜的，算盘停一停。"
    "铁掌柜的算盘声停了，大堂里只剩灯芯响。"
    "霍山没起身，金眼盯着那半页纸，眉骨上的刀疤在灯下动了动。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "什么纸。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "老规矩，先喝酒。"
    "沈锋把半页纸折回原样，塞进袖口，走回西角坐下。"
    "宋青从柜台边挪过来，先看师父的脸色，再看那截袖口。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，是一壶春外柜的戳。"
    "沈锋提壶，给自己倒了半碗，今晚头一回。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "记下了。"
    "霍山把桌上自己的重刀收起来，入鞘一声，横放回桌。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长死前一个月，在一壶春外柜当过一票。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "半页纸，什么当票。"
    "沈锋端碗，没喝，碗沿停在吻部下面。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "当票不认人，认戳。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "认谁的戳。"
    "宋青尾巴又绷直，耳朵转向柜台后铁掌柜那边。"
    "铁掌柜的手停在算盘上，一颗珠子拨了一半，悬着。"
    "灯芯爆了一下，宋青过去剪灯，剪完把剪刀放回原处，才开口。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "那位爷，月底见真章。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "月底是什么日子。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父跟人约好了的，就在这儿，这张桌子。"
    "霍山笑了，这回没咳，摊开掌看了看，收拢，握住自己的碗。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "沈锋，你约的是谁。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "月底。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我问名字。"
    "沈锋把碗里的酒喝了一口，放下，壶把转向自己，壶嘴对着门。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "徒弟，添炭。"
    "宋青应了一声，没挪步，站在霍山桌前，尾巴慢慢放平。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，炭够。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "再去添。"
    "宋青看了一眼师父的袖口，又看了一眼霍山横在桌上的刀鞘，转身进了灶间。"
    "大堂里剩两个人，灯芯的光把两张桌面隔开，一桌有酒，一桌有刀。"
    "霍山的手指在鞘身上敲了两下，停住，端碗喝干了。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "十年，一个月，一张当票。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "沈锋，你欠我一句名字。"
    "沈锋拿袖口擦葫芦，这回葫芦是满的，他也擦了三下。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "月底。"
    "灶间门缝里，炭火的光落在门板上，宋青的影子在门缝里停着，没走。"
    "沈锋抬头，冲灶间门缝那边说了一句。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "徒弟，酒壶。"
    "宋青端着烫好的酒壶出来，走得慢，壶嘴冲着门，壶把冲自己，一滴没洒。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "这壶谁烫的。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "徒弟。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "手稳。"
    "宋青尾巴竖起又压下去，耳朵贴了一下再立回原样。"
    "霍山倒了一碗，没喝，先看壶嘴，再看酒色，最后才端起来。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "青隘的烧酒，比朔州的烈。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "烈酒压刀气。"
    "霍山笑了一下，笑声短，喝完把碗墩回桌上，指头敲两下停住。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长的刀，过朔州关的时候入册，册子上盖的戳，是你认得的戳。"
    "沈锋把酒葫芦往桌里推了半寸，没接话。"
    "柜台后铁掌柜抬了下眼，又低头拨算盘，算盘珠子拨得比刚才轻。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "列位，打烊前最后一巡酒，柜上算半价。"
    "宋青攥着刀柄，指节顶出来，半天没松。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，朔州关的册子，我替您翻过。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "翻过什么。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "翻过一页，就一页，后头的页角有折痕。"
    "霍山的耳朵转过来，缺角那只没动，另一只对着宋青。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "折痕在第几页。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "我记我账上，您先喝酒。"
    "霍山盯了他一息，没追问，转回来看沈锋。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "十年前霜降后第三日，你在这城里。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "看着门口。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我在城外三十里。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "不急。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "就差三十里。"
    "沈锋拿袖口擦那只空葫芦，掌心蹭过葫芦身，擦到后来才停手。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "三十里，一昼夜。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "所以你欠我一句名字。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "月底。"
    "霍山把碗推回桌心，摊开手掌看了一眼，再收拢，扣在刀鞘上。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "月底，月底见真章。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "这话是我的。"
    "霍山的金眼转过来，宋青的尾巴一下子竖成一根棍，人却没退。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "小子，你师父教的。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "我自己练的。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "刀借我看看。"
    "宋青的短刀出了半鞘，寒光一线，他自己按了回去，手压在鞘口不挪。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "月底之前，谁借都不给。"
    "霍山笑了，这回笑得长一点，咳了一声，拿掌垫压了压胸口。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "好。"
    "说书台那边，苏三抱着话本下来，折扇夹在臂弯，走到两桌中间停下。"
    $ vn3_focus("sujingyan", "angry")  # asset-inject:focus
    sujingyan "列位，苏某散场了，蹭一碗。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "坐。"
    "苏三拉开条凳坐下，扇子先合上，扇骨在爪里转了半圈。"
    $ vn3_focus("sujingyan", "sad")  # asset-inject:focus
    sujingyan "霍爷方才那一段，比苏某编的本子硬。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "本子里写的谁。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "写一个赶脚人，过朔州关，册子上少了一行。"
    "霍山的手指停在鞘身上，敲了半下，没落第二下。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "谁让你写的。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "上月有人送聘钱到柜上，铁掌柜经的手。"
    "铁掌柜把算盘往旁边挪了一掌，人从柜台后出来，走到桌边，站定。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "钱是我收的，人我没见着，纸条压在钱底下。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "纸条上五个字，写朔州关仨字，另俩字写书名。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "书名。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "这本还没定名，苏某欠着。"
    "苏三把折扇搁在桌上，扇骨茬口冲着灯，没再转。"
    "霍山伸手，把那张话本翻过来，看戳记，再看纸角，翻完合上，推还给苏三。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "纸角的折法，朔州的。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "苏某也瞧出来了。"
    "沈锋提壶，给霍山的空碗续上，壶嘴冲门，倒完把壶把转向自己。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "喝。"
    "霍山端起来，这回没看酒色，一口干了，碗墩在桌上，指头敲两下停住。"
    "后门那边有脚步声，看门伙计探进半个身子。"
    fv_spk_001 "沈爷，巷口有人问一壶春收不收旧铜扣。"
    "霍山的手按上领口，铜扣在指腹底下硌了一下。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "多大岁数，几条腿。"
    fv_spk_001 "看不清脸，拄棍，一条尾，独眼。"
    "霍山把碗推给宋青，掌垫压着刀鞘站起身。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "小子，给我看着这碗。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "您去哪。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "后巷。"
    "宋青横身挪了半步，挡在霍山前头，尾巴竖着，刀柄攥在爪里。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父说月底，您这一去算不算提前。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "算问路。"
    "沈锋没起身，把斗笠往前推了半寸，压住桌角。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "让他去。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "徒弟，数他的碗。"
    "宋青回头看那碗，又看后门，霍山已经掀帘出去了，斗篷扫过门框。"
    "宋青把碗捧起来，垫了块布，摆在柜台正中，壶在左，碗在右。"
    "他数了一遍，数完把自己的木牌塞回衣襟，绳绕了两道，结头硌在手心。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "一个碗，一把壶，月底之前，一样不能少。"
    "铁掌柜在柜上记了一笔，笔尖蘸饱了墨，添上一行。"
    "账页上写，霍爷，碗一只，壶一把，代存。"
    "苏三把折扇捡起来，扇骨在爪里转了半圈，冲柜台那边拱了拱爪。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "苏某的碗，也算上。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "记上了。"
    "宋青站在柜台后，耳朵冲着后门，尾巴压住，扫了一眼柜上摞着的碗。"
    "后巷的风从门缝里进来，灯芯歪了一下，他把灯芯扶正，又数了一遍。"
    "三只。"
    "他把那行账页往里挪了一寸，压在算盘底下，爪子还搭在纸角上没松。"
    "后门板先是闷响两下，紧跟着整扇门被撞开，闩都没顶住。"
    "持铁棍的打手跨进来，棍头挑翻一张条凳，凳腿滚到柜台脚下。"
    thug "姓沈的，出来。"
    "宋青先看了一眼西角，沈锋的碗还在桌上，酒没凉。"
    "他从柜台后出来，横身挡在堂子中间，尾巴竖成一根棍。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "找谁说话，先找我。"
    thug "小子让开。"
    "铁棍抡起来，宋青矮身，短刀出半鞘又自己按了回去，用肩膀去接那棍扫来的横劲。"
    "棍身砸在背上，人踉跄两步，膝盖没沾地，爬起来先够地上的刀。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "动我师父先过我！"
    "沈锋放下酒葫芦，人已经站在条凳那头，腰刀没出鞘，鞘尾点了点地面。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "碗是我的，账也是我的。"
    thug "那就要连你一起算。"
    "棍再抡，沈锋侧半步，鞘从下往上磕在棍腰，木棍震得脱手，钉进房梁的灰里掉下来半寸尘。"
    "打手去捡棍，沈锋一脚踩住棍头，靴底碾了半转。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "出去，走后巷。"
    "打手弯腰捡棍，退到后门，门板又撞了一声，风灌进来，灯芯歪了。"
    "宋青扶着柜台直背，背上的灰褐布裂了一道口，他先够刀，再把刀按回腰后。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，没砸着碗吧。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "碗在，壶在。"
    "他转身要走，宋青的爪摸上刀柄，把那柄腰刀抱起来，往师父腰后递。"
    # 回收：a 喝止徒弟（ch28 回响）、b 伤线归刀（ch11/E3 回响，不进结局路由）、c 苏三压阵（ch11 回响）；结局归属统一收到 ch16 终章前菜单。
    if wire_auto:
        $ flag_喝止徒弟 = True
    else:
        menu:
            "喝止他。":
                $ flag_喝止徒弟 = True
                jump vn10_ch10_a
            "任他抱刀回腰后。":
                jump vn10_ch10_b
            "让苏三拖到柜台后观战。":
                jump vn10_ch10_c
    jump vn10_ch11

label vn10_ch10_a:
    $ flag_喝止徒弟 = True
    "沈锋抬手把宋青的爪从刀柄上按下去，没让他把刀抱起来。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "刀在鞘里，人先退开，别在这儿亮家伙。"
    "宋青抿住嘴，爪从刀柄上松开，垂回身侧。"
    "霍山把重刀往柜边挪了半寸，盯住后门方向。"
    "爪被按回袖边，宋青绷着肩站定，堂子里没再爆出响动。"
    jump vn10_ch11

label vn10_ch10_b:
    $ flag_伤线归刀 = True
    "刀收回腰后，旧伤这条线归在刀上，人不硬撑，站位先稳住。"
    "沈锋点头，由着宋青把腰刀抱好递回，刀鞘贴住腰侧。"
    "宋青按着刀站住，指节从刀柄上慢慢松开。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "刀归刀，人归位，别带着伤往前凑。"
    "沈锋把袖口往下扯了扯，盖住腕上旧伤。堂子里火没灭，人手都按在刀上。"
    jump vn10_ch11

label vn10_ch10_c:
    $ flag_苏三压阵 = True
    "苏三上前半步，把宋青往柜台后头带了带，局面先压到旁观位上。"
    "宋青爪离刀柄，退到柜台边，肩膀仍绷着没松。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "要看，站后头看；刀没出鞘，就别在堂子上拔。"
    "沈锋没拦，眼看着宋青退到柜台边，手仍搭在刀柄上。"
    "苏三背贴柜台站定，折扇收进袖里，没插话。"
    jump vn10_ch11

# ---------- Ch11 ----------
label vn10_ch11:
    $ vn3_bgm("night")
    scene bg vn10_jiu_jiao  # asset-inject:bg
    # CG: CG12《旧案卷》：封泥指印与砖洞干土，旧案卷起出窖
    "酒窖里点着一盏油灯，灯芯结了花，沈锋拿爪尖掐了掐。"
    if flag_伤线归刀:
        "宋青一进窖先摸腰间刀鞘，确认刀在；旧伤这条线归在刀上，人已经站定在师父侧后。"
    else:
        "宋青跟在后头，爪还贴着柜沿，方才被按下去的那股劲没全消，步子比平时紧。"
    if flag_苏三压阵:
        "苏三退在柜台后观战，宋青跟在师父侧后，没再往前凑半步。"
    "霍山跟在后头下了台阶，重刀没带，两手空着，缺角的左耳扫了一圈窖顶。"
    $ vn3_focus("huojun", "angry")  # asset-inject:focus
    huojun "第三排，第几块砖。"
    $ vn3_focus("shenfeng", "angry")  # asset-inject:focus
    shenfeng "最底下那块。"
    "沈锋蹲下去，把最底下一块青砖抠出来，砖后头是个土坑。"
    "坑里躺着一只酒坛，坛身裹着干稻草，稻草上落了十年的灰。"
    "他两手扣住坛肩，一下一下往外挪，动作慢，泥封没碰。"
    "坛子挪到灯下，泥封那头转过来，正对着霍山站的方向。"
    "坛肩上刻着两个名字，一笔一划，刀尖刻的，沟里积着黑灰。"
    "霍山凑近半步，金眼落在那两个名字上，下颌紧了一下。"
    $ vn3_focus("huojun", "sad")  # asset-inject:focus
    huojun "这坛埋了多久。"
    $ vn3_focus("shenfeng", "sad")  # asset-inject:focus
    shenfeng "十年。霜降后第三日埋的。"
    "霍山伸手想去碰坛肩，指头到半路停住，摊开掌看了看，再收拢。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "两个名字，一个是我兄长。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "另一个是我的。"
    "窖里静了一阵，灯芯又结了个花，没人掐。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "当年的酒，说好三碗。他走了，我替他喝。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "当年还有一句话。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "哪句。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "酒喝完，旧账翻篇。"
    "霍山的手垂回身侧，指头在掌垫上压出一道白印。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "翻篇，翻的是哪笔账。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "他欠我的一坛酒。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我欠他的呢。"
    "沈锋没答，站起来拍了拍膝盖上的土，拍了两下停手。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "沈锋，这坛酒能不能喝，你说了算。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "能不能喝，我说了不算。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "那谁说了算。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "坛子上两个名字，得两个人点头。"
    "霍山笑了一声，笑到一半咳住，咳完拿手背抹了下嘴。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我点了。你呢。"
    "沈锋把斗笠摘下来挂在臂弯，弯腰又把那块青砖捡回手里掂了掂。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "账没清，酒不能开。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "什么账。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "他教我酿酒的那笔。师份没定，账就挂着。"
    "霍山盯着坛面那两个名字，拇指按了按领口，领口没扣子，他按了个空。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "那债呢。我兄长的债，能不能拿这坛抵。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "抵不了的债，埋了十年也是抵不了。"
    "霍山往前踏了半步，影子压过灯，坛子那两个名字暗了一半。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "那你说，怎么才能抵。"
    "沈锋把青砖放回原位，按实，指头在砖面上抹平了灰。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "先喝酒，再算账。喝到碗底朝天，账摆在桌上，一笔一笔对。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "对完呢。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "对完该抵的抵，该还的还。"
    "霍山弯腰，两手把坛子抱起来，稻草灰簌簌往下掉，落在灯罩上。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "抱上去了。走哪边。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "后门。走大堂，撞见的人多。"
    "霍山抱着坛子往台阶挪，脚下的土被踩出两道印，泥封那头一直冲着他自己胸口。"
    "沈锋最后看了一眼砖台，把油灯拎起来，跟在后头。"
    "灯灭之前，砖台第三排最底下空出一个坑，坑底躺着半张压干的稻草。"
    "后门口，霍山把坛子搁在门槛里侧，蹲下身，指头碰了碰泥封。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "泥封没裂。你封的手艺在。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "封的时候用了三道泥，掺了糯米浆。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "开坛的泥刀呢。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "在柜台第二格，跟酒提放一处。"
    "霍山站起来，回头看了一眼怀里方向的坛子，又看向沈锋。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "碗呢。三碗的碗。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "三只碗，十年前就洗净了，倒扣在账房架子上。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "一直没动过。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "一直没动过。"
    "霍山的手垂在坛肩边上，没去搬，先在门槛上坐下了。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "那就坐下说。你坐里头，我坐外头。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "你坐里头。风从外头灌。"
    "霍山笑了一声，这回没咳，挪到门槛里侧坐下，把坛子拢进两腿之间。"
    "沈锋在旁边坐了，刀连鞘横在膝上，刀尖朝着窖口那头。"
    "后门外头的巷子里有人走过去，脚步声两下，远了。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "开坛之前，把账目念一遍。我兄长的账，你记了多少。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "三笔。一坛酒，一副刀鞘，一句没接住的话。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "哪句话。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "他说霜降后第三日见，我迟到了半日。"
    "霍山低头看坛肩那两个名字，看了一阵，抬手把泥封边缘的浮土抹掉了一圈。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "念完了。现在说开不开。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "碗先端来。"
    "沈锋起身进账房，端了三只倒扣的碗出来，碗底朝天，摞在一起。"
    "三只碗摆在门槛上，一列排开，碗沿朝北。"
    "霍山盯着那三只碗，指头在坛肩上敲了两下，停住。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "第三只碗，摆给谁。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "摆给空位。"
    "霍山把坛子正过来，两个名字那一面转向灯亮的方向，泥封朝外。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "开。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "泥刀没拿。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我带了刀，只是没在手边。"
    "沈锋没动，抬眼看后门外的巷子，巷子里黑着，只有更楼的梆子敲了两声。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "梆子二更。等宋青把泥刀送来再开。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "他敢来。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "他会来。月底见真章，他记着账呢。"
    "霍山的手从坛肩收回来，搭在膝盖上，缺角的左耳朝大堂那头转了转。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "那我等。等着的时候，先把第一笔账对了对。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "哪笔。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "一坛酒。坛在这儿，酒还没开，算清了没有。"
    "沈锋把三只碗又摆正了一遍，最北那只往前推了半寸。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "没开坛，不算清。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "好。那就都等着。"
    "门槛上两个人坐着，中间搁着坛和碗，谁也没再伸手。"
    "灯芯往下压了压，霍山把灯笼举在肩侧，光够到第三排酒架就停了。"
    "沈锋走在前面，斗笠摘下来拎在爪里，过门梁时肩压低半寸。"
    "地窖低，霍山进来后肩上那件黑斗篷蹭了一下梁木，灰落下来一层。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "这地方比我那年矮了。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "垫过一次地，土吃高了。"
    "灯笼往前递过去，光铺到西墙根，青砖上两道砖印一斜一横挨着。"
    "印子里的砖没归位，边缘留着一圈旧泥，指头宽的缝对着他们。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "当年就埋在这儿。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯。你按的左印，我按的右印。"
    "霍山蹲下去，膝盖抵着土面，掌心贴在左印上停了停，再收拢。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "坛口的绳是我兄长系的，绕两道。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "后来换成铁钩了，在窖口。"
    "两人起身，沿阶往回走到窖口底下，灯举高。"
    "铁钩从梁上垂下来，钩着一盏粗陶吊壶，绳在钩颈绕了两道，绳尾打了个死结。"
    "霍山伸手托住壶底，把壶从钩上摘下来，掂了掂。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "壶在，坛呢。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "坛让你拿上去了，就搁在门槛边。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我说的不是这一坛。"
    "沈锋没接话，转身又往西墙走，步子放慢，袍角扫过酒架底脚。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "埋坛那年说的什么，你还记着没有。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "记得。酒埋十年，谁先回城，谁开坛。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "还有半句。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "坛底的债，用这坛酒抵。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "对。我兄长押你的那笔，说好了酒熟即清。"
    "霍山把吊壶搁在最低一级阶面上，自己坐下去，膝盖顶着下巴，位子挤，肩背贴住窖壁。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "现在酒在坛里，十年过了，债算抵了没有。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "没开坛，酒没熟到嘴里，抵不了。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "那要开。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "要两个人都在。"
    "霍山笑了一下，笑着笑着咳了一声，抬爪抹了把下巴。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我人在，我兄长不在。这算数不算。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "你替他按印，就算。"
    "霍山摊开掌看了看，指头一根一根收拢成拳，又松开。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "那你倒酒。碗我带了三只，酒开了，账就在碗里清。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "急什么。坛埋在土里十年，起出来得先醒。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "醒多久。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "一炷香。"
    "霍山从怀里摸出那枚旧铜扣，拇指在扣面上碾了两圈，收回去。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "一炷香就一炷香。"
    "沈锋蹲到砖印前，爪尖抠进缝里，第一块砖起出来半寸，又停住。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "先说清一件事。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "说。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "抵的是坛底的债。坛外的账，另算。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "坛外的账是谁记的。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "店里记的，你弟子记的。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "那他也得在场。"
    "沈锋把砖推回原位，拍了拍土，站起来，袖口擦了一下酒葫芦。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "他就在上面。"
    "阶口那头传来脚步，宋青提着一盏新灯下来，短刀在腰侧，走到第三级站住。"
    "地窖窄，三个人的影在墙上叠在一起，灯笼的光挤在两道砖印上。"
    $ vn3_focus("songqing", "angry")  # asset-inject:focus
    songqing "师父，香我备好了，插在哪头。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "插砖印边。香灰落进缝里，就到时辰。"
    "宋青把香插进左印前，手指头点着数了一遍砖缝，尾巴竖成一根棍。"
    $ vn3_focus("songqing", "sad")  # asset-inject:focus
    songqing "霍爷，那我这账，能不能先记在我自己名下。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "看你倒酒的手稳不稳。"
    "香头亮起来，一线灰白往砖缝那边飘。"
    "沈锋蹲回砖印前，两只爪都搭在砖上，等着香灰落。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "数着，到灰齐，起坛。"
    "香灰一线一线往下掉，落在砖缝里，积出浅浅一道白。"
    "霍山蹲在另一侧，重刀横在膝上，没缺的那只耳朵朝窖口扫了一下。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "上头有人走动。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "看门的，脚步重，不用管。"
    "宋青把灯提到窖口台阶上，灯往墙边挪了半尺，光斜着打进砖印那一片。"
    "他不说话，尾巴垂着，眼睛跟着香灰走。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "灰要齐了。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯。"
    "最后一截灰折下来，落在砖缝里。沈锋两爪按住左印，往里一推，砖面松了半寸。"
    "他换了个角度，指尖抠进缝，整块砖起出来，里头是干的土。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，干土。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "埋的时候就是干土，没人动过水。"
    "霍山把重刀挪到一边，掌垫贴地，凑近了看那个砖洞。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "洞里没坛。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "往下看。"
    "沈锋两爪插进干土，一层一层往外拨，拨到三爪深，爪尖碰到硬物。"
    "他停了停，改用掌垫慢慢推土，露出坛口一圈封泥。"
    # CG: CG12《旧案卷》插入点：封泥指印特写
    "封泥完整，泥面上压着一个指印，压得很深。"
    call vn10_cg_mount_cg12  # CG 挂载: cg12
    "霍山伸爪要去碰，沈锋的爪先横过来，挡在坛口上头。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "先别动。看砖。"
    "沈锋把起出来的那块砖翻过来，砖背面有一道窑印，指腹在印上抹了一下。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "宋青，把灯拿下来，照墙。"
    "宋青提灯下来，蹲在沈锋身边，灯光贴着窖墙扫过去。"
    "左印往右数，第三块砖的窑印和手里这块一样，再往右，印就换了样式。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，这印不一样，第三块往右全是另一种。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "砖台原先在哪，你记得吗。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "记得，旧账上写砖台靠西墙，前年翻修挪到这边了。"
    "沈锋把砖翻回正面，比着墙上的洞口，洞口边缘的砖印和他手里这块对不上。"
    "他又抬头看第二排，第二排的印倒是齐的。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "怎么说。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "洞是后开的，砖是从别处拆来补的。原先埋坛的位子，不在洞底下。"
    "宋青的尾巴横起来，又慢慢压平。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "那坛是挪过。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "挪没挪，挪去哪，回账房对旧账再说。"
    "他把砖搁在洞口边，两爪重新捧住坛肩，一点一点往上传。"
    "坛底离开土的时候，带出一撮干土，落在他的膝上。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长的指印。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "泥上那个，是他按的。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "封泥上就一个印，按得深，是单手按的。"
    "霍山摊开自己的掌看了看，又收拢，拇指按在领口铜扣上没动。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，坛搁哪。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "搁砖台上，封泥朝上，谁也别转它。"
    "宋青先把台面抹了一遍，沈锋才把坛放上去，放得很慢，泥面一直朝着灯。"
    "霍山站起来，重刀收回背上，扣环响了一声。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "开坛吗。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "不开。今天只起坛。"
    "香脚还插在左印前，香根一圈灰。宋青伸手把香脚拔了，灰拢进掌心，倒回砖缝。"
    "沈锋从怀里摸出酒葫芦，拿袖口擦了一下，又收回去。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "灯留半盏，人上去，落砖。"
    "他把那块补的砖按回洞口，砖缝里抹了一把新土，土色和旧土差着一点。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，缝里的土色不对。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "回去换，先记账上。"
    "宋青从衣襟里摸出一小截炭条，在掌心里划了两道，又攥紧了。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "记我账上，土我来换。"
    "霍山在砖台前又站了一息，金眼落在封泥那个指印上，没再伸手。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "沈锋，这坛抬去哪。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "抬回账房，钥匙在我身上。"
    "宋青提灯先上台阶，灯光在窖口晃了两下。霍山跟在后头，脚步一步一步踩得很实。"
    "沈锋最后一个走，回头又看了一眼墙上那道对不上的砖印。"
    "他抬脚把洞口边散落的干土拨拢到墙根，拍了拍裤腿，转身沿阶上去。"
    "账房里只点了一盏油灯，灯芯结了个花。"
    "宋青把灯搁在桌角，退到门边，尾巴竖着没放下来。"
    "霍山把坛子放在方桌正中，砖地响了一声。"
    "沈锋反手关门，落闩，钥匙揣回怀里。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "灯挑亮些。"
    "宋青过去挑灯芯，火苗蹿高，封泥的红痕露出来。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "撬开。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "封泥不能撬，得沿着指印外一圈起。"
    "沈锋从腰后抽出一柄短起子，在灯上烤了烤。"
    "他把刀尖探进泥缝，手腕不动，只推。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，要不要我扶着坛。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "手别碰封泥。"
    "宋青按住坛肩，指头离泥边半寸，尾巴在身后打了个小弯。"
    "封泥裂了一线，再一线，整片起了下来，落在桌布上。"
    "泥面朝上，指印完完整整。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "这印我认得。"
    "霍山拇指按住领口铜扣，按了两下。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长按封泥，从来用左手拇指。"
    "沈锋没接话，把起子搁回桌沿，掀开坛口油纸。"
    "一股酒气混着别的什么味冒上来，宋青鼻子皱了一下。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "这酒里放了东西。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "闻出来是什么。"
    "宋青凑近又闻，耳朵压低了些。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "苦的，压在酒气底下，像药铺柜子最底下那格的味道。"
    "沈锋拿指头蘸了一点，抹在舌尖，停了片刻。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "乌头。"
    "霍山的手从铜扣上放下来，摊开掌看了看，又收拢。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "量不小。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "够放倒一头牛。"
    "沈锋把油纸原样折好，虚掩在坛口，没盖严。"
    "他转身从柜格里取出一只空陶碗，舀了半碗酒，摆在桌角。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "留着，别倒。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "给谁看的。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "给该看的人。"
    "宋青把封泥用干净布包了两层，绳绕了两道，塞进衣襟。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "这个也留着。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯。"
    "霍山绕着坛子走了半圈，停在坛底那侧，蹲下去看。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "底有刻痕。"
    "沈锋也蹲下，灯影斜过来，坛底一圈泥垢里露出一道划痕。"
    "沈锋用爪甲刮掉泥垢，划痕露全了，是个旧记号，笔画歪。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "钱记过所房的收讫记号。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "十年前的老记号。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "现在不用这个了。"
    "霍山站起来，膝盖响了一声。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "铁掌柜知道这记号吗。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "问他就知道。"
    "沈锋把碗往桌里推了推，让灯照着碗沿。"
    "宋青摸了摸衣襟里那块旧木牌的位置，手按在上面没动。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，明天去一壶春。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "天亮去，正门进。"
    "霍山看了一眼桌上的陶碗，又看沈锋。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你早知道坛里有东西。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "我猜了十年。"
    "霍山笑了一下，笑完咳了一声。"
    "沈锋提壶给自己倒了半碗酒，壶嘴照旧对着门。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "喝不喝。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "换一碗。"
    "沈锋把那只碗倒扣过来，另取了一只干净的。"
    "霍山伸手接了，指头在碗沿敲两下，停住。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "还是这个味。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "记账的酒，就这样。"
    "宋青把灯往坛子那边挪了半寸，光落在坛底那道刻痕上。"
    "沈锋把起子和布包的封泥并排收进柜格，锁上，钥匙贴身。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "今晚坛子不出这屋。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我守前半夜。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "不用，门闩够厚。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我要守。"
    "沈锋看了他一眼，把灯芯又拨高了一点。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "行，后半夜换我。"
    "宋青把自己那只碗洗了，扣在灶边，抹布搭在坛子肩上。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "那我也守。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "你天亮跑一壶春，先睡。"
    "宋青应了一声，走到门边，又回头看了看坛子，才拉开门闩出去。"
    "门合上，脚步声下了台阶，远了。"
    "屋里剩两个人，灯花爆了一下。"
    "霍山坐在条凳上，重刀横在膝头，没解鞘。"
    "沈锋从怀里摸出酒葫芦，拿袖口一下一下擦。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长当年也用这个坛。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "青隘的酒，他就认这一口。"
    "沈锋把葫芦塞好，搁在桌上，葫芦口对着坛子。"
    "灯油烧下去半指，霍山的耳朵朝门的方向扫了一圈。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "外头有人走过。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "巡夜的，戌时三刻，天天这时辰。"
    "脚步声过去，远了。"
    "霍山的金眼从门收回，落在桌上那只倒扣的碗上。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "留碗给谁。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "留了才知道。"
    "霍山把碗端起来看了看碗底，又放回原处，扣好。"
    "沈锋吹熄了外间的灯，只留账房这一盏，捻得很小。"
    "坛子的影子在墙上拉长，坛口虚掩的油纸缝里，酒气断断续续往外渗。"
    "灯苗矮下去，账房里只剩坛子和两个人的影子。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "他几年了。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "十年。"
    "霍山用拇指按了按领口的铜扣，按一下，松开。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你收容他那年，他知不知道自己的来历。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "不知道。"
    "沈锋提起壶，给霍山添了半碗，壶嘴收回去，对着门。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你打算瞒到几时。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "瞒到他不需要瞒。"
    "霍山笑了一声，笑到一半咳了一下，碗底磕在桌面上，指头敲两下，停住。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "他那块队记编号牌，在青隘，还是在朔州。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "在酒窖。"
    "霍山的金眼盯住沈锋，盯了三息。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "酒窖。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "记下了。"
    "沈锋用袖口擦了一下葫芦，擦过去，又擦回来。"
    "外间的门板响了一声，是风从门缝里过。"
    "霍山的耳朵朝门那边立起来，又落回去。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你把证物压在酒底下，压了十年。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "酒没坏，东西也没坏。"
    "霍山把黑斗篷的下摆拢了拢，坐直了些。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "带我去。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "喝完这碗。"
    "账房通后院的那扇小门闩着，闩木上包了铜皮，铜皮磨得发亮。"
    "沈锋起身，拔了闩，门开一条缝，后院的凉气先进来。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你这一手，是防官，还是防我。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "防顺手的人。"
    "沈锋先出去，霍山解下重刀横抱在臂弯里，跟着跨出门槛。"
    "后院地上铺着旧砖，砖缝里长着枯草，柴垛靠北墙码得整齐。"
    "酒窖的入口在柴垛东侧，一块木板盖着，板上有铁环。"
    "沈锋弯腰拉起铁环，木板掀开，土腥味和酒气一起涌上来。"
    "他点了一盏小灯，先下去，霍山把刀先递下去，再扶着洞口下来。"
    "窖里三排坛子靠墙立着，最里面一排的角上，空出一块。"
    "空处堆着两块青砖，砖上压着一块油布。"
    "沈锋把灯放在稳当的砖墩上，掀开油布。"
    "油布底下是一只木匣，匣面的漆裂了，铜锁扣还在。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "钥匙。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "没钥匙。"
    "沈锋从匣侧摸出一个布卷，解开，里面是几根细铁签。"
    "他把灯往匣前挪了半寸，铁签插进锁孔，手腕转了两下。"
    "锁扣弹开的声音在窖里很脆。"
    "匣盖掀起来，最上面是一张过所的抄副，纸角黄了，戳记按在右下。"
    "霍山俯下身，目光先落在戳记上，又挪到纸角。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "朔州关的火印。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "入册那一页也有。"
    "沈锋把抄副抽出来，底下压着半块铜扣，扣鼻断了，断口是旧的。"
    "霍山的手伸到一半，停住。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "这一半，你几时拿到的。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "他埋东西那夜。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "谁埋的。"
    "沈锋把铜扣拨正，断口朝上，灯照着断茬。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "沈锋。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "埋东西的人死了。东西我替他看。"
    "霍山直起身，摊开掌看了看，又收拢。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "匣里还有几样。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "你先看完最底下那本。"
    "抄副底下是一层油纸，油纸底下露出一本账册的边角，蓝布面，角上磨白了。"
    jump vn10_ch12

# ---------- Ch12 ----------
label vn10_ch12:
    $ vn3_bgm("emotional")
    scene bg vn10_jiu_jiao  # asset-inject:bg
    # CG: CG13《夜渡黑水陂》：霜夜渡口旧旗角与浮标并排，湿冷反光；地面干结无残冻
    "酒窖里点了一盏油灯，火苗压得很低。"
    "沈锋把灯芯剪短半分，光落在中间那张木案上。"
    $ vn3_focus("shenfeng", "angry")  # asset-inject:focus
    shenfeng "坐。"
    "霍山解下重刀，横放在案沿，刀尖朝自己胸口。"
    $ vn3_focus("huojun", "angry")  # asset-inject:focus
    huojun "从黑水陂说起。"
    "沈锋从怀里摸出酒葫芦，用袖口一下一下擦。"
    $ vn3_focus("shenfeng", "sad")  # asset-inject:focus
    shenfeng "那年霜降后第九日，桩子打进河底，前营报的是三十七根。"
    $ vn3_focus("huojun", "sad")  # asset-inject:focus
    huojun "我兄长那夜过的陂，走的是上游浅滩。"
    "他拇指按住领口的旧铜扣，按了两下才松开。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "军报上写他先降，后拔刀。"
    "沈锋把葫芦放平，没有提壶。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "旧版军报我抄过一份，字是营里文书写的。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "上面一条一条，你念我对你。"
    "霍山在案对面坐下，双手摊开在案上看了一眼，再收拢。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "念。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "第一条，酉时三刻，霍川下游栈桥先降，双手举过肩。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "这条我认。降是降了，刀还在腰上没解。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "第二条，戌时初，对岸起火，栈桥折了一段。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "火是浙字号那船点的，跟降没关系。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "第三条，戌时二刻，霍川拔刀，斩西岸哨一名。"
    "霍山的手指在桌面上敲了两下，停住。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "斩的是先动手那个。他降了，对面的人还在往前压。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "军报只写了斩，没写谁先压。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "所以军报不能用。"
    "楼梯口传来脚步，木梯响了三级停住，又响三级下来。"
    "那独眼人先瞥了眼楼梯口，再往窖底走。"
    "他在砖堆上坐下，先抱拳，只抬到胸口。"
    scout "沈锋。黑水陂前营斥候，旧职哨探，见过霍爷。"
    "霍山朝他点了下头，没起身。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你叫什么。"
    scout "我姓韩，韩五。当年在河两岸数桩子，一秋数了四趟。"
    "沈锋提壶倒了一碗，推过去。"
    "韩五把碗端平了，端稳了，才送到嘴边喝。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "桩子多少根。"
    scout "霜降前是四十一根。头一夜冲掉四根，剩三十七根。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "军报上写三十七。冲掉的四根没写。"
    scout "没写。第二天我补报过一回，文书记没记我不清楚。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "冲桩那夜，上游浅滩，你看见了什么。"
    "灰狼韩五放下碗，独眼皮下那道旧疤在灯下露出一条白线。"
    scout "箭雨躲了七支，第八支没躲过，这眼就是那夜留下的。"
    scout "浅滩上过了三个人。第三个过到河心，双手举过肩。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "举过肩之后。"
    scout "之后他拔了刀。刀拔出来，是护身，不是斩人。"
    scout "西岸哨先投的标枪，标枪落了空，人贴上来，他一刀挥回去。"
    "沈锋从案下取出一页旧纸，纸角折了三折，戳记朝上摊开。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "文书抄件。第三条写的是拔刀斩哨，没写标枪。"
    scout "文书没看见标枪。标枪是我捡的，沉在桩子根下，铁头还在。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "铁头现在何处。"
    scout "我包里有。随我十年，走水路一路带到青隘。"
    "韩五解开背上的旧皮甲系绳，甲上补丁叠着补丁。"
    "他从包里取出一只油布包，放在木案上，推到霍山那头。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你口供要画押吗。"
    scout "捕头赵钧那边差一个画押。押了，就入卷。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "画。"
    "韩五又端起碗，端平了，喝了一口才放下。"
    scout "押我自己按。我这个人只报我看见的，画押也一样。"
    "沈锋把旧纸按回三折，戳记压在最上面，推到灯下。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "一条一条，明天当着捕头再对一遍。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "对。"
    "酒窖里只剩一盏油灯，火苗贴着灯芯不晃。"
    "韩五把画押过的口供折成三折，塞回油布包，油布角又多压了一道绳。"
    scout "口供里报过桩子。黑水陂那一截水，我数过三回。"
    "霍山坐直了，碗往木案里侧挪了半寸。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "多少根。"
    scout "十三根。"
    "韩五伸出手，指头在案面上一根一根点过去。"
    scout "从北岸数起，一根一根都是旧木。前年深秋我沿水路走，看见新茬。"
    "灯芯爆了一下，韩五的独眼在火光里眯了半分。"
    scout "新茬在第八根。八根往北是旧木，往南也是旧木，就那一根换了新的。"
    "霍山的拇指按住领口那只铜扣，按住就没松。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "换了新桩，水底下做什么用。"
    scout "我不知道。我只报看见的。"
    "韩五把碗端平，喝了一口，碗底落在案上没出声。"
    scout "那年我躲在南岸芦苇里，躲了一夜。天亮前有人撑筏过水，筏上载的东西用油布盖着。"
    "沈锋拿袖口擦了一下酒葫芦，葫芦擦过了又放下。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "筏上几个人。"
    scout "两个撑筏的。岸上还站着一个，举过一回灯。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "灯举了几下。"
    scout "三下。举灯的手我记得，缺一根爪；那是陂下夜桩边举灯引路的手，记得的是灯影里那一只，不牵连堂中各位。"
    "窖里没人接话，灯芯又矮下去一截。"
    "沈锋把右手摊开，缺爪的那根指位朝灯，看了一眼，收拢。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "我在青隘十年，缺爪的爪子不止一只。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长下葬那天，尸首是从水路运回来的。"
    "霍山的手从铜扣上挪开，落在九斤重刀的刀背上。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "棺板钉了七颗钉。我亲手抠开过，里头的旧衣泡过水。"
    scout "泡过水，就走的是那条水路。十三根桩子那截。"
    "韩五又报了一句，声音压得和灯芯一样低。"
    scout "新茬那根桩子，木头断面是青的。青断面搁不到半年。"
    "霍山笑了半声，笑完咳了一下。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "十年前的事，桩子五年前才换。"
    scout "我报桩子，不报年月。"
    "沈锋提壶，往韩五的空碗里倒满，壶搁回两人中间。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "喝。喝完说车马店那头，你宿在哪间。"
    scout "靠街那间，窗对长街。夜里有人敲过窗，敲两下停。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "谁。"
    scout "我没看见。窗纸上映过一回影子，个头比你矮一头。"
    "霍山的碗墩在案上，指头敲了两下，停住。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "三天。三天后我沿水路走一趟，到第八根桩子下水，把底下东西摸上来。"
    "韩五退了两步，把窖底靠灯的位置让出来，先看了一眼后门的退路，才坐下。"
    scout "水下冷。九月的水咬骨头。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "咬骨头也去。"
    "沈锋把油布包拎起来，掂了掂，绳结还是他方才打的那道。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "口供明早送去衙门。画押这份，我亲自走。"
    scout "沈锋。你那把腰刀，我认得。"
    "灯下，沈锋把旧腰刀从腰间解下来，横放案上，刀尖朝内。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "认得就说。"
    scout "黑水陂那天，我趴在芦苇里，看见的最后一眼是这把刀。刀从水里拎起来，刀尖朝北。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "北岸有什么。"
    scout "北岸有白旗一面。旗杆插在旧营的土坡上，旗角烧掉了一半。"
    "霍山按着领口铜扣的手又落下去，铜扣在指头底下亮了一下。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "白旗底下呢。"
    scout "白旗底下蹲了个人，背对着我，脸瞧不真切，手里攥着把短刀，刀柄缠着白布。"
    "韩五指节抵着碗沿，把碗推开半寸。"
    scout "白旗是我挂出去的信号，旧营斥候都认得这规矩，见白旗就知道是报撤。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长死那天，撤令没到前营。"
    scout "我没说挂旗那天就是你兄长死那天。你别替我接话。"
    "灯芯烧到了头，火苗矮成豆大一点。"
    "沈锋起身，从架子上取了一盏新灯，点着，旧灯吹熄。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "旗杆那根木头，还在坡上吗。"
    scout "前年我去过一趟，旗杆早没了，土坡上只剩个坑，坑边还留着烧过的旗角，我捡回来一片。"
    "韩五从皮甲内衬里摸出一个旧纸包，纸包四角磨得发毛，放在案上推过去。"
    scout "旗角半片，你们看。布是旧营的粗麻，染料里掺过灰。"
    "霍山把纸包拆开，两根指头捏起那半片旗角，凑到新灯下。"
    call vn10_cg_mount_cg13  # CG 挂载: cg13
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "布边上有个铜扣眼。"
    scout "旗角是从一件衣裳上剪下来的，不是从旗上撕的。"
    "窖里静了一息，只有新灯的火苗响。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "衣裳上的扣眼，配铜扣。"
    "霍山松开指头，旗角落回纸包，他把纸包推给沈锋，拇指按回领口。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "这半片布，我出三日内来取。三日我不在，你们锁柜。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "布留在柜后。你回来取，凭暗记。"
    scout "暗记我来打，土坡那个坑我认得，桩子几根我也门清，三日后走水路，我跟你们同行一程。"
    "韩五抱拳，只抬到胸口，抱完就收。"
    scout "我宿对街车马店，窗对长街。有人敲窗，我数敲几下。"
    "霍山端起碗，一口喝干，碗底朝天墩在案上。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "三日。"
    "新灯的火苗稳住了，照着案上那半片旗角和三折的口供。"
    "沈锋把桌上的空碗挪开，袖口先抹过桌面一遍。"
    "他从怀里摸出三样东西，一样一样摆在酒桌上。"
    "第一样是浮标，一截削平的旧木，木身刻着道细痕，漆皮剥落。"
    "第二样是哨探，铜哨身上一道凹，绳结磨得发白。"
    "第三样是白旗角，折成三折的布，角上半个戳记。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "浮标是水路的桩子上摘的。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "哨探是哨位传令用的，绳结是打结人的手劲。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "旗角你自己认得。"
    "他说一样，指头把一样往前推半寸，推完收回爪。"
    scout "浮标我看。"
    "那独眼人凑近，仅剩的眼贴着桌面看了片刻，没伸手。"
    scout "这道痕是当年我刻的。桩子下水前，我按水线刻的记号。"
    scout "那年水退得早，桩子露了大半截。我刻在露出来的地方。"
    "他把浮标推回去，指头停在半路，又缩回袖口。"
    scout "哨探我不认得。哨位传令用铜哨，我不带这个。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "哨探不是认哨，是认绳结。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "前营打结，先绕两圈再收扣。你看这个扣。"
    "沈锋把铜哨举起来，绳结对着油灯，影子投在墙上。"
    scout "是前营的手法。谁打的结，我说不上。"
    scout "前营那几年，会这么打结的不下十个人。"
    "霍山在桌角坐着，拇指一下一下按领口的铜扣。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "旗角呢。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "旗角是戳记。半个戳，另一半在哪，没人说。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "你手里那半片，对上就是整记。"
    "霍山从怀里摸出纸包，没打开，只压在桌角。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "对上之前，先说这三样从哪来的。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "浮标是前日有渔人从黑水陂下游捞的。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "哨探是故纸房清出来的。旗角是柜上旧账里夹的。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "我一样一样问过来源，记了册子。"
    "他从怀里取出一本薄册，翻开一页，指头点着行。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "浮标，九月廿六，下游渔户张姓，得于陂下三里。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "哨探，九月廿九，故纸房西架底层。旗角，九月初二，柜后旧账第三册。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "渔人呢。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "走了。留了话，水路近日有新桩。"
    "那独眼人端起酒碗，端平喝一口，放下。"
    scout "新桩我去看过。"
    scout "陂下五里，旧桩七根，新桩三根。新桩的木头是新茬。"
    scout "旧桩的根数我数了三遍，七根，没多没少。"
    "他把碗往桌边挪了挪，指节按在碗沿上，不松手。"
    scout "当年水路旧桩是十一根。冲走两根，我又补了四根。"
    scout "补的四根，桩头削平，旧桩的桩头是尖的。"
    scout "如今七根里，三根平头，四根尖头。根数对得上。"
    "沈锋点头，把册子合上，压在壶底下。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "平头三根，是老桩。尖头四根，你补的。"
    scout "没错，老桩三根还立在坡上，我补的那些折了两根，浮标就是从折断那两根上摘的。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "新桩三根，谁打的。"
    scout "没看见人。新桩的茬口湿，三天以内。"
    scout "我只报看见的。人，我没看见。"
    "霍山的指头从铜扣上移开，敲了两下桌面，停住。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "三天以内。三日后我来取布，正好。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯。"
    "油灯的火苗偏了一下，又直起来。"
    "桌角那本薄册压在壶底下，壶嘴对着窖口。"
    "独眼旧同袍指节按着碗边，碗里的酒面晃了一晃，平了。"
    "酒窖里只点一盏灯，灯芯结了花，没人去剪。"
    "窖壁渗水，顺着砖缝往下爬，在墙根积出一小滩。"
    "独眼旧同袍把碗放下，掌心在膝盖上擦了一下。"
    scout "桩子的事，就这些。底下的事，我记不全。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "记不全的，说记不全。剩下的呢。"
    scout "剩下的，得画押。你们说了算。"
    "韩五的独眼从灯下扫过去，落回旧皮甲的补丁上。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "十年，怎么撑下来的。"
    scout "躲。前营散了那晚，我从水里走。"
    scout "水里冷，桩子一根一根数过去，数到岸。"
    "沈锋提壶，给三只碗都续了半碗，壶搁回原位。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "喝。"
    "独眼旧同袍端平碗，喝了一口，碗底没离过桌面。"
    scout "沈锋。你的刀，当年架在我脖子上的那下，我一直记着。"
    scout "记着，不是记仇。是记你收得快。"
    "沈锋拿袖口擦了擦酒葫芦，擦完塞回腰间。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "收得慢，你就看不见明早了。"
    scout "嗯。"
    "霍山起身，重刀横提在臂弯里，退了两步，把窖底让出来。"
    "退完先看了一眼窖口的梯子，才坐到木箱上。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "口供画押，你打算押在哪。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "押在纸角。戳记全的那页。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "捕头那边，何时递。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "布取回来，一起递。"
    "灯花又结了一层，火苗矮下去半寸。"
    "独眼旧同袍伸手进怀里，摸出一个布包，布角磨得发白。"
    scout "这个，十年前就该给你们。"
    "布包搁在两只碗中间，绳结打的是斥候的活扣，一抽就开。"
    "霍山的拇指按住领口铜扣，按了一息，移开。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "里面是什么。"
    scout "名册一页。前营上水巡夜的人名。"
    scout "我背下来，再誊的。原本烧了。"
    "沈锋没碰布包，先看绳结，再看布角，最后才看纸的方向。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "誊的，笔迹是谁的。"
    scout "我的。左眼没了以后，字往右斜。"
    scout "你们对名字就行，别对我的字。"
    "霍山伸两根指头，把布包推到沈锋面前，掌心朝上摊了摊，收拢。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你收。你认字比我快。"
    "沈锋解开活扣，抽出那页纸，就着灯，先看戳记，再看纸角。"
    "戳记磨平了，纸角有一处水浸的皱，皱得整齐，是被人折过再展开的。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "折过几折。"
    scout "三折。贴身带了十年。"
    scout "汗浸的，不是水。"
    "霍山凑过来半步，金眼顺着人名一列一列往下走，走到中段停住。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "这个名字。再念一遍。"
    scout "哪个。"
    "霍山的指头点在纸上，点住，没挪。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "倒数第二行。"
    scout "倒数第二行，巡夜的带班。"
    scout "带班人名，我背得最熟。"
    "灯花炸了一声，火苗跳起来，三张脸上的影子晃了晃。"
    "沈锋把纸放平在壶底下，压住，纸角朝窖口。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "念。"
    scout "带班的，叫霍川。"
    "霍山的碗在桌上墩了一下，指头敲两下，停住。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "再念一遍。"
    scout "霍川。巡夜带班，管三根老桩那段水。"
    "窖里静下来，只剩墙根那滩渗水，一滴一滴落。"
    "沈锋没提壶，先拿袖口擦了擦空葫芦。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "霍山。你兄长的名，谁给你报的。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "战报上写的。殁。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "没写巡夜。"
    scout "巡夜的名册，营里不誊进战报。"
    scout "烧之前，就这一页漏出来。"
    "霍山起身，重刀在臂弯里转了半圈，刀尖朝下，杵在砖地上。"
    "他退到梯子口，先看了一眼窖口的夜色，又回头看那页纸。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "布什么时候取。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "三日。你说过三日后。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "三日。这页纸，我先看一夜。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "纸留窖里。名，你现在带走。"
    "霍山站了一息，拇指按上铜扣，又放下。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "霍川。行，这名字我记下了。"
    "独眼旧同袍把空碗倒扣在桌上，碗底朝天，压住自己那半边影子。"
    scout "画押，等你们看完再说。我不催。"
    "沈锋把纸折回三折，塞进布包，活扣照原样打回去。"
    "布包放回壶底，壶嘴挪了半寸，正对着梯口。"
    "酒窖里只剩一盏油灯，灯芯结了个花。"
    "沈锋用爪尖掐掉灯花，火苗矮下去半寸。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "就这一盏灯，看得清字。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "看字够了。看人，你熟。"
    "霍山没接话，把灯往自己那边挪了挪，纸页压平在坛盖上。"
    "纸角有水渍，晕开一小片，字没散。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "这水渍，是黑水陂的。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯。渡口那夜落过雨，他包着纸睡的。"
    "霍山的手指停在水渍边上，没碰上去。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "他睡纸底下，人睡哪儿。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "桩子上。抱着桩，水到腰。"
    "霍山笑了一声，很短，笑完咳了半声。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "抱桩。他向来怕水。"
    "灯芯又结花，这回霍山掐的，掐完手在裤腿上抹了一下。"
    "酒坛的封泥裂了一道缝，酒气从缝里渗出来，混着灯油味。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "这坛是什么酒。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "高粱烧。埋了十年，没人动。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "为什么不动。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "坛口压着他半页账。要动，得先取账。"
    "霍山站起来，走到坛边，弯腰看那道封泥裂缝。"
    "他的影子罩下来，灯焰晃了一下，纸上的字暗了半拍。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "取账要开封。开封这酒就漏气了。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "漏气就漏气。酒是死物，账不是。"
    "霍山直起身，退回凳子上坐下，凳腿在砖地上磨出一声。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "沈锋，我问你一句实话。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "问。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "这十年，你来这窖，就为了守这坛酒。"
    "沈锋提壶，给自己倒了半碗，碗空了才提的壶。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "头三年，为账。中间四年，为等。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "后三年呢。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "后三年，忘了。忘了就来坐坐。"
    "霍山把那页纸折起来，折到一半停手，又展开铺平。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "不折了。看完再折。"
    "他从头又看了一遍，这回看得慢，一行一行，指腹压着行尾。"
    "窖顶滴下一滴水，落在砖缝里，声音很小。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "第三行这个数，对不上。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "对不上就对了。那笔货没到岸。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "没到岸，人呢。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "人跟货一起没的。桩子冲走了七根，第八根上绑着人。"
    "霍山的拇指按上领口铜扣，按住，没动。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "第八根桩。他记在这儿，就是等着有人来对。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "对。等了十年。"
    "霍山把纸推回沈锋面前，指尖离纸角半寸就收了手。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "纸你既看完了，我这会儿押坛酒，等开封那天，这坛就算在我名下。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "开封要两个人都在。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我出城三日就回。三日。"
    "沈锋把纸折回三折，塞进布包，活扣打回原样。"
    "布包压回壶底，壶嘴转了半寸，对准梯口。"
    "他抬手，把灯芯捻小了些。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "上去吧。灯留半盏，窖里怕潮。"
    "霍山先走，到梯口停了一步，回头看了一眼那道封泥裂缝。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "缝别再裂了。裂了酒气跑了，我这三日白等。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "封泥十年没裂过。你走后，我也不会碰。"
    "霍山上了梯，脚步声在窖口停住，又响，往上去了。"
    "沈锋坐在原地，没动，听着脚步声过完七级砖梯。"
    "灯焰矮下去，他伸手把坛盖上的浮尘抹了一道，抹得很慢。"
    "封泥裂缝里渗出的酒气淡了，他凑近闻了一下，点头。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "三日。"
    "他把油灯端起来，吹熄一半火苗，剩下半盏火贴着灯碗打转。"
    "半盏灯放在坛边，砖地映出一圈黄。"
    "他上了梯，走到第三级，回头再看一眼那圈黄光。"
    "黄光没动。他继续往上，七级走完，窖口的风灌下来，灯焰歪了歪，稳住了。"
    "沈锋合上窖板，压上一只空酒坛。"
    "空坛的坛底朝上，压住窖板正中，和他自己那半边影子对齐。"
    jump vn10_ch13

# ---------- Ch13 ----------
label vn10_ch13:
    $ vn3_bgm("night")
    scene bg vn10_da_tang_xi_jiao_san_zuo  # asset-inject:bg
    # CG: CG14《夜审名册》：油布包名册摊在灯下，三人影子叠在窖墙
    "黄昏的光从长街斜进大堂，落在柜台前的青砖上。"
    "门口木牌被风推了一下，撞回门框，响一声。"
    "霍山的重刀横在桌面上，刀尖对着自己胸口。"
    "他用拇指按了按领口的旧铜扣，没抬头。"
    "后巷那头先传来脚步，重，慢，一步一步不带虚的。"
    "赵钧侧身进门，怀里抱着油布包，绳结死扣。"
    "他站定，先把腰牌摸了一下，才开口。"
    $ vn3_focus("zhaojun", "angry")  # asset-inject:focus
    zhaojun "沈爷，霍爷，我带了卷子来。"
    "他把油布包搁在柜台，解开三道勒绳，一层层折页翻开。"
    call vn10_cg_mount_cg14  # CG 挂载: cg14
    "卷宗封皮上的字磨得发浅，边角卷了毛边。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "官面写的是八个字，阵没于乱军，尸不得归。"
    "霍山的碗在桌上墩了一下，指头敲两下，停住。"
    $ vn3_focus("huojun", "angry")  # asset-inject:focus
    huojun "乱军，黑水陂那年哪来的乱军。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "卷子上这么写，我就这么念。"
    $ vn3_focus("huojun", "sad")  # asset-inject:focus
    huojun "私斗变阵没，一笔就改了。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "我经手十年，只管对得上的。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "对不上的，接着对。"
    "他把卷宗翻到末页，推到桌面中间。"
    "末页有一道撕口，纸茬发白，茬口齐整，是新撕的。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "这页原来接着半页名录，到我手里就剩这半张。"
    "沈锋放下酒壶，先看戳记，再看纸角。"
    $ vn3_focus("shenfeng", "angry")  # asset-inject:focus
    shenfeng "谁撕的。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "归档之前就撕了，旧档里没注。"
    "赵钧又从油布包里抽出一张过所存根，摊开压平。"
    "存根上有朔州关的入册印，墨色沉，日期是十年前。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "霍爷的重刀入过关册，这行写的是令兄的随行物件。"
    "霍山俯身看那行小字，看了很久。"
    "他解开领口铜扣，取下来搁在存根边上。"
    "铜扣磨得发亮，扣鼻上有个錾出来的小记号。"
    "存根旁注里描着同样的记号，一笔不差。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长贴身带的东西，官册里记了这么细。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "入册的物件，都记。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "记了，人呢。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "尸不得归，四个字，我念过了。"
    "霍山摊开掌看了看，又收拢，坐回去。"
    "角落那张桌的酒客放下筷子，在袖口上抹了抹。"
    fv_spk_002 "捕头，那半页名录，我见过。"
    "赵钧转过头，膝盖响了一声，才慢慢坐正。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "老哥，坐了十年的地方，也认了十年的字。"
    fv_spk_002 "认不全，认得半页。"
    "赵钧把卷宗半掩，只露出名录残页的一角，挡着街面那一侧。"
    fv_spk_002 "上头有个人，无名无姓，采药的，那年深秋没回山。"
    fv_spk_002 "再往下，墨就断了。"
    "赵钧把那一角折回，绳结重新扣死，往怀里拢了拢。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "该搁的地方，我会搁。"
    "他起身，椅腿在地上拖出半寸。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "对不上，接着对，我这儿归了档，人也归了档。"
    "霍山拇指把领口那个扣眼按了按，扣没了，只剩线脚。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "捕头，这扣子，先押在你那儿还是我这儿。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "官物归捕衙，私物归私。"
    "赵钧走到门口，回头看了一眼桌上摊开的存根。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "存根明早我收回，看仔细些。"
    "门板在他身后合上，街面的光缩回一线。"
    "沈锋拿袖口擦了一下酒葫芦，把壶嘴转向门的方向。"
    "存根还摊在桌上，铜扣压着一个入册的日期。"
    "霍山的碗空了，他没提壶，指头在扣眼线脚上停着。"
    "霍山把铜扣从桌角拿起来，对着灯看了正反两面。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "入册的日期，比案卷上写的早三天。"
    "沈锋没接话，把壶往霍山那边推了半寸。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "册子上写的是九月初九。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "过所朔州关的存根，落的是九月初六。"
    "门缝底下又透进一线光，脚步声沉，一下一下压着地面。"
    "霍山把铜扣塞回领口的线脚里，没扣上。"
    "门开了，赵钧进来，油布包抱在怀里，绳结是死的。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "存根还没看？"
    $ vn3_focus("shenfeng", "sad")  # asset-inject:focus
    shenfeng "看了。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "看了就好。"
    "赵钧把油布包搁在桌上，解绳的时候摸了一下腰牌。"
    "绳结死扣，他解了三下才开。"
    "包里是卷宗，卷口有撕痕，撕口毛边不齐。"
    "他指头在纸边悬了一息，才落到卷宗上。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "对不上的地方，你们自己看。"
    "他把存根摊开，和卷宗撕口比在一条线上。"
    "存根右下角撕掉半页，毛边一路斜上去。"
    "卷宗那页的纸边是齐的，撕口对不上。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "纸也不一样。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "存根是官纸，卷宗这页是坊间纸。"
    "赵钧的掌垫压在刀柄上，压了两息，松开。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "官面的东西，我一件件对。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "对上了归档，对不上我记下来。"
    "他从怀里摸出一支炭笔，在页脚写了个字，很小。"
    "写完把卷宗折好，勒了三道绳。"
    "角落那张桌上，酒客的筷子头在袖口上抹了一下。"
    fv_spk_002 "捕头。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "老位子，坐着。"
    fv_spk_002 "你那半页名录，给我看看。"
    "赵钧没动，油布包往怀里拢了半寸。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "名录是卷子里的东西。"
    fv_spk_002 "我不拿，就看一眼。"
    "赵钧看了他一息，把卷宗解开一道绳，抽出那半页。"
    "他挡住半边，只给酒客看半页纸。"
    "酒客的爪子没伸，凑近闻了一下，又退回去。"
    fv_spk_002 "第三行那个名字。"
    fv_spk_002 "不叫这个。"
    "酒客蘸了点碟边的酒，在桌上划了一道。"
    "划了半个字，停住，拿袖口把水痕抹了。"
    fv_spk_002 "旧籍上那一笔，我十年前见过。"
    fv_spk_002 "写的不是这个名。"
    "赵钧把那半页收回卷宗里，勒回三道绳。"
    "他掏出炭笔，在另一页页脚又注了一个字。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "该搁的地方，我会搁。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "你这半句，我不记名。"
    fv_spk_002 "名字不名字的，无所谓。"
    "酒客低头捻豆，不再接第二句。"
    "霍山坐在原处，拇指把领口的线脚按了按。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "捕头，撕口的事，官面怎么走。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "官面走官面。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "你们走你们的。"
    "赵钧把卷宗放回油布包，绳结扣死。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "存根明早收回，我话放在前头。"
    "他站起来，膝盖响了一声。"
    "门外的街面暗下去，灯只剩桌上一盏。"
    "沈锋提起壶，给霍山的空碗倒了一碗。"
    "赵钧在门口停了一步，回头看了一眼角落。"
    "酒客的碟子还剩半碟豆，他没添。"
    "赵钧推门出去，油布包抱在怀里，绳结压着左肩旧伤。"
    "霍山的指头在碗沿上敲了两下，停住。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "沈锋。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "存根上那个日期，明早他收回去之前，得拓一份。"
    "沈锋把壶嘴转向门的方向，看了一眼桌上摊开的存根。"
    "他拿了张酒笺，覆在存根的日期上，拿指腹压平。"
    "酒笺上洇出一个淡淡的墨印。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "拓不了墨。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "只能描。"
    "沈锋从柜台借了支笔，就着灯，一笔一笔把日期描在酒笺背面。"
    "描完把酒笺折成四折，塞进袖口。"
    "存根还摊在桌上，铜扣的线脚压着一个入册的日期。"
    "角落的酒客伏在桌上，换了个姿势，鼾声换了调。"
    "赵钧把油布包从怀里拢出来，搁在桌角。"
    "包角磨得发圆，绳结打的是死扣。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "沈爷，包里的东西，明早要归了档。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯。"
    "沈锋没去碰包，先拿袖口擦了一遍酒葫芦。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "眼下这结，解一回就废。"
    "赵钧摸了摸腰牌，又把手放回桌沿。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "霍爷要看的半页，在末页底下压着。"
    "霍山的没缺那只耳朵动了动，目光落在绳结上。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "死扣。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你原是想连我看都不给看的。"
    "赵钧的掌垫压住刀柄，两息，才松开。"
    $ vn3_focus("zhaojun", "confident")  # asset-inject:focus
    zhaojun "官物，到了地方你自然看得见。"
    "霍山笑了一声，咳了半下，把碗墩在桌上。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "现在呢。"
    "赵钧没答，把油布包又往怀里拢了半寸。"
    "他捏着绳头看了一会儿，动手解那个死扣。"
    "死扣咬得紧，他解得慢，爪缝里勒出一道白印。"
    "绳头散开，油布包的口松了半指宽。"
    "沈锋把桌上摊着的存根收起来，折好，推回包口边上。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "要并卷，就换个活扣。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "省得你回回解一回废一回。"
    "赵钧抬眼看他，又低头看手里的绳。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "捕衙的东西，规矩上不许拆包。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "我没说拆包。"
    "沈锋伸出缺了一根爪的那只手，指了指绳头绕的方向。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "绕两道，收一道，留个活头。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "拉一头紧，拉另一头开。"
    "赵钧照着绕了两道，收绳的时候手停了一下。"
    "他摸了摸腰牌，才把活头收紧。"
    "新结打出来，不大，压在包口正中。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "活扣。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "回头巡检的若问起来，我说是并卷用的。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯。"
    "霍山的拇指按住领口的铜扣，隔着桌子看那个结。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "这结我兄弟从前也打。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "货担上的，走一趟打一个。"
    "赵钧把油布包提起来掂了掂，又搁回桌角。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "说书的明早若还问日期，你拿酒笺给他。"
    "沈锋从袖口摸出那张折成四折的酒笺，搁在包边。"
    "酒笺压着包角，活扣的绳头搭在笺上。"
    "角落的酒客醒了，直起半个身子，看了一眼桌角。"
    fv_spk_002 "捕头，结换了。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "换了。"
    fv_spk_002 "十年前那卷子，也是这么个结。"
    "赵钧的膝盖响了一声，他坐下，手按在油布包上没动。"
    fv_spk_002 "我记性好，捕头。"
    fv_spk_002 "豆吃完就记不清别的了。"
    "他把碟里的咸豆捻起一颗，低头不接第二句。"
    "沈锋把壶提起来，给霍山那只空碗续了半碗。"
    "油布包在桌角，活扣朝上，油布面上映着灯的一点黄。"
    "赵钧的指头在包角敲了一下，收手，搁回自己膝上。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "天亮前谁也别动它。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "动不了。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "结是你打的，我不懂官家的绳路。"
    "沈锋把壶嘴又转回门的方向，手搭在壶把上。"
    "灯芯爆了一下，油布包的影子在桌上晃了半寸，又停住。"
    "角落的酒客把咸豆碟往自己面前挪了半寸，碟底还剩三颗豆。"
    "赵钧坐着没起身，左手一直按着油布包的包角。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "活头留两指长，够明早抽开。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "并卷的时候，页脚我注一个补字。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "记下了。"
    "沈锋数了桌上的钱，压在壶底下。"
    "酒笺的四折边角翘起一点，被赵钧的指腹压平了。"
    "霍山把重刀横放的姿势换了个方向，刀尖仍对着自己胸口。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "描的日期在你袖口。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "看着门口。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "明早并卷，我在场。"
    "赵钧摸了摸腰牌，点头，没出声。"
    "油布包搁在桌角，活扣的绳头垂下来，搭在桌沿上。"
    "灯又爆了一下，三只碗都空了半口以上。"
    "角落的酒客伏回桌上，鼾声换了回来。"
    "赵钧把油布包往怀里拢好，绳结压在他掌心底下。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "我守上半夜。"
    "沈锋收了壶，把空碗一只一只摞起来。"
    "摞到最后一只，他把碗底的水渍拿袖口抹了。"
    "油布包随赵钧的呼吸起伏，活扣没松。"
    "灯焰矮下去半寸。"
    "桌角那点黄影子还在，绳头垂着，两指长。"
    "到这儿，包是系好了的。"
    "赵钧的手没离开包角。"
    "霍山的碗墩在桌上，指头敲了两下，停住。"
    "夜从门缝里进来一线，落在门槛前，没过门槛。"
    "灯油还剩小半盏。"
    "沈锋把葫芦塞好，搁回腰后。"
    "明早的事，都在包里压着。"
    "绳结是活的。"
    "留待并卷。"
    "赵钧把灯芯挑了挑，火苗立起来，屋子四角的影子退回去半尺。"
    "他没坐回原位，挪到门内侧那条板凳上，膝盖响了一声。"
    "油布包搁在他膝上，绳结冲外，死扣压在包角磨圆的那一面。"
    "沈锋靠着柜台，斗笠推上去半寸，露出左眉的旧疤。"
    "沈锋的重刀横在桌下，刀尖对着他自己那侧，刀柄贴着桌腿。"
    "后巷有夜鼠走过，踩得瓦片响了两下，又没了声。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "沈爷，后门闩我下半夜再看一遍。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "闩好的东西，再看也是闩好的。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "看一遍，睡得着。"
    "他说完，掌垫在刀柄上压了两息，才松开。"
    "灯焰晃了一下，把他的影子投在账房的格子上，宽得占了半面墙。"
    "霍山没睡，拇指按着领口的铜扣，按一下，松一下。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "这包里，到底是哪一页。"
    $ vn3_focus("zhaojun", "confident")  # asset-inject:focus
    zhaojun "到了地方，你自然看得见。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我等不到地方。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "那你就等。"
    "霍山笑了一声，笑完咳了半声，端起桌上凉透的茶喝了。"
    "茶碗墩回去，指头敲了两下，停住。"
    "沈锋从柜台后取了半坛酒，拍开泥封，给霍山倒了一碗。"
    "倒完不劝，壶把转向自己，壶嘴对着门。"
    "霍山看了看碗，没动。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我不喝这个。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "不急。"
    "沈锋把碗挪到自己面前，喝了。"
    "角落那张桌的杯碟没挪过位置，碟里剩几粒咸豆。"
    "老周伏着，换个姿势，鼾声换了个调，又伏回去。"
    "赵钧低头，把油布包的绳结又捏了一遍，指腹在死扣上停了停。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "说书的要是明早不来，卷子我先押回去。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "他会来。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "你怎么知道。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "他说过来。"
    "赵钧不再问，从怀里摸出腰牌，摩挲了一下，又塞回去。"
    "灯油矮了一指，火焰从黄转青。"
    "霍山站起来，肩膀碰了桌沿，桌面上的空碗晃了半圈。"
    "他走到窗边，用没缺的那只耳朵对着巷子，站了半刻。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "巷子里没人。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "没人好。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "没人，我睡不着。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "霍爷，守夜是捕衙的事。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我知道是捕衙的事。"
    "霍山又坐回去。沈锋把重刀从桌下捞出来，横放膝上，收刀入鞘，一声。"
    "沈锋起身，把灯芯剪短半分，火苗矮下去，稳住。"
    "他走到后门，门闩拿起来，掂了掂，重新插进去，推到底。"
    "门缝里那线夜色被挤成一根丝，断在门槛外。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "下半夜我来看。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "说好了我守上半夜。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "上半夜过了。"
    "赵钧看了看灯，灯影里看不出时辰，他摸出怀里的旧怀表，表盖磨花了，凑到灯前看。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "丑时了。"
    "他把怀表收好，抱着油布包站起来，膝盖又响了一声。"
    "他把包递过去，递到一半，手停住。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "沈爷，官物。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "我知道是官物。"
    "赵钧的手松了，包落在沈锋臂弯里。"
    "绳头垂着，两指长，随呼吸晃。"
    "赵钧坐进角落那张桌对面的空位，老周醒了半只眼，又闭上。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "老哥，你那碟豆，分我一粒。"
    "老周没睁眼，把碟子往对面推了半寸。"
    "赵钧捏了一粒咸豆，放进嘴里，慢慢嚼。"
    "灯焰又矮半寸，青里带黄。"
    "沈锋的鼾声起了，一长一短。"
    "沈锋把油布包搁在柜台内侧，包底压着一枚旧铜钱压平纸角。"
    "他坐回柜台后，腰刀横在膝上，刀尖朝内。"
    "巷子里的瓦片又响了一下，这回是风。"
    "沈锋坐着没动。"
    "灯油剩一指。"
    "他把灯芯拨到最短，屋里只剩桌角那点黄影子。"
    "绳结没打死，还能解开。"
    "结下压着一枚铜钱。"
    "后半夜的青隘落了点露水，窗纸潮出一圈深色。"
    "沈锋把腰刀从膝上挪开，平放在柜台内侧的案板上。"
    "刀鞘上有一道旧划痕，指头宽，斜着走。"
    "他就着袖口把葫芦抹了遍，掌心又蹭过葫芦肚。"
    "门口的脚步声先到，人后到。"
    "门板被推开一条缝，赵钧侧身进来，油布包抱在怀里。"
    "他把包先搁上柜台，才去掩门，绳结冲着自己。"
    "赵钧搬了条凳，坐下时膝盖响了一声。"
    "他把油布包往怀里拢了拢，绳结又紧了半圈。"
    "他解绳，解到一半停了，摸了摸腰上的腰牌。"
    "赵钧把包解开，里头是折成四折的案卷，外头勒着三道细绳。"
    "他一道一道松，松完把绳收进袖袋。"
    "案卷摊开，纸边发脆，页脚有一处小字，补。"
    "老周那只眼睁开了，这回没闭。"
    "老周低头捻了一粒咸豆，没再接话。"
    "沈锋没去碰案卷，先看纸角，再看戳记。"
    "沈锋把葫芦挪到案卷边上，壶嘴对着门。"
    "赵钧的手停在案卷上头，没往下翻。"
    "沈锋拿袖口擦了一下空葫芦，擦完搁下。"
    "沈锋的鼾声停了一息，又续上，调子变了。"
    "沈锋和赵钧都没朝那边看。"
    "老周往桌上一蘸，酒痕在桌面上走了半圈。"
    "老周用袖子把桌面酒痕抹净，低下头捻碟里的豆。"
    "赵钧把案卷折拢，拿麻绳一层层勒紧，结头塞进绳缝里。"
    "沈锋把壶提起来，给自己倒了半碗，没劝谁。"
    "赵钧摸了腰牌，摸完把手收回袖子里。"
    "灯芯烧到头，火苗歪了一下。"
    "沈锋起身，从柜下摸出新灯芯，换上，火苗立直了。"
    "赵钧把案卷收回油布包，包角磨得发圆。"
    "他打了死扣，死扣打完又看了一眼门。"
    "赵钧把油布包抱紧，往门口走，走到一半又回头。"
    "他走到老周桌前，捏了两粒咸豆，放了一粒回碟里。"
    "门板合上，露水气从门缝里渗进来一线。"
    "沈锋翻了个身，重刀磕在条凳腿上。"
    "沈锋把那粒咸豆放进嘴里，慢慢嚼。"
    "碟子里剩的豆，比来时少三粒。"
    jump vn10_ch14

# ---------- Ch14 ----------
label vn10_ch14:
    $ vn3_bgm("emotional")
    scene bg vn10_zhang_fang  # asset-inject:bg
    # CG: CG15《账房留票》：当票泉字戳压在话本折角上，账房孤灯
    "账房里一盏油灯，灯芯结了花，光缩在账桌一角。"
    "苏三站在桌边，折扇攥在爪里，扇面没开。"
    "沈锋坐在门边条凳上，腰刀横在膝上，刀尖朝内。"
    $ vn3_focus("shenfeng", "angry")  # asset-inject:focus
    shenfeng "坐。"
    "苏三把凳子往后挪了半尺才坐下，尾尖在凳沿外扫了一下。"
    $ vn3_focus("sujingyan", "angry")  # asset-inject:focus
    sujingyan "沈爷夜里叫人，苏某这身台上的袍子都没来得及换。"
    $ vn3_focus("shenfeng", "sad")  # asset-inject:focus
    shenfeng "上月那本旧版话本，谁出的钱。"
    "折扇在苏三爪里合得更紧了。"
    $ vn3_focus("sujingyan", "sad")  # asset-inject:focus
    sujingyan "列位听书，听得是热闹。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "我不是听书的。"
    "灯花爆了一声，苏三的耳尖压低半寸。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "有人递话来，说编一本真事的旧版，润笔照双倍给。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "银子是从一壶春外柜转出来的，人没露过脸。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "长相。口音。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "口音是本地的，话是隔着柜说的，柜高，看不见头。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "润笔多少。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "二十两，书钱。"
    "沈锋从怀里摸出一小锭银子，放在桌上，压住灯座一角。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "这锭成色，跟那二十两对得上么。"
    "苏三凑近看了看，又缩回去，扇子横在膝上，没敢搁别的位置。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "对得上。柜上的戳在锭底，苏某收的时候翻看过。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "钱在哪儿。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "没花。"
    "苏三从袖袋里摸出一个布包，搁到桌上，绳子结打了三道。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "沈爷拿去。这钱烫爪，苏某留不得。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "钱退了，书还在街上。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "书版是苏某刻的，底稿也还在。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "可那钱递到苏某爪里，这条链子就断在苏某这儿了。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "断不了。"
    "沈锋没去碰布包，只把腰刀从膝上提了提，又搁回去。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "你每旬去外柜做什么。"
    "尾尖在凳沿外乱拍了两下，苏三的扇子在膝上转了半圈。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "取唱本。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "唱本要每旬取。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "柜上的规矩，底稿夹在戏本里送出来，取完的旧稿再夹回去。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "谁接的手。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "朝奉。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "一壶春那位朝奉，左耳缺一块的。"
    "沈锋端起桌上的凉茶喝了一口，碗底磕回桌面。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "每旬哪一天。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "初十，二十，月底。都是午后。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "交稿的时候，朝奉说什么。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "不说什么，翻两页，点个数，把新一笔润笔压在稿子底下。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "有一回多说了半句，说东家看着这书，比看账本上心。"
    "沈锋的爪指在桌沿上敲了一下，停住。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "这句话，先前怎么不提。"
    "折扇彻底合上了，苏三把扇子立在桌上，立不稳，扶了一把。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "说了，苏某这嘴就得跟这盏灯一样，灭了。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "沈爷是头一个问到柜台后头去的。"
    "沈锋拿起桌上那本话本，翻到中间，有一页折了角。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "这折角，是谁折的。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "苏某自己，记那段词用的。"
    "沈锋把折角抚平，指腹压了两回，纸还是翘着。"
    "他又压了一回，松手，纸角慢慢弹回原来的形状。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "压了两回，还在。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "纸旧了，记下的东西压不平。"
    "沈锋把话本合上，推到灯下，书脊朝外。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "袖袋里还有东西。"
    "苏三的爪停在袖口，停了一息，才慢慢往里掏。"
    "掏出来一张当票，纸边磨了毛，折成四折。"
    "他展开，放到灯下，转了个方向让沈锋看。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "上月的二十两，苏某没敢留，转手当出去了。"
    "当票上写着：当银四十两，死当。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "二十两怎么当出四十两。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "柜上给估的，说是东家抬手。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "当的什么。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "苏某那把说了十年的醒木，外加一副台上的家什。"
    "苏三把当票往灯前又推了半寸，票角的朱戳对着光。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "戳是一壶春的，日期是上月十七。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "死当，赎不回来了。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "苏某没打算赎。"
    "沈锋把当票拿起来，先看朱戳，再翻到纸角看了一遍，纸角有爪尖掐出的一道细痕。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "这痕是谁掐的。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "苏某，掐了记日子。"
    "沈锋把当票压在那锭银子底下，布包和话本摆在两边。"
    "苏三看着桌上的三样东西，尾尖垂下去，贴住了凳腿。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "沈爷，苏某这条命，就换这一句真话，值不值。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "命先留着。"
    "灯花又爆了一声，沈锋伸手把灯芯拨亮了些。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "初十午后，你照旧去取稿。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "照旧。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "取完在门口站一息，数三下再走。"
    "苏三把折扇从桌上拿起来，扇骨在爪里咯了一声。"
    "他低头看了一眼扇骨的茬口，又把扇子插回袖袋。"
    "油灯的光落在当票那道朱戳上，戳印的朱砂还没褪透。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "沈爷，那四十两。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "柜上记着。"
    "苏三站起来，袍角扫过条凳腿，往门口走了两步，又停住。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "徒弟宋青那边，苏某的班先替着，就说是嗓子哑了。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯。"
    "门轴响了一声，账房里剩下一盏灯，三样东西，和桌沿上一圈没干的茶碗印。"
    "长街往南走到第三个巷口，一壶春外柜的幌子在暮色里晃。"
    "苏三停在幌子底下，抬爪把袖袋口按了按。"
    "话本的折角顶在布料上，他从外头抚了一下，折角还在。"
    "他往柜前走了两步，又退回来，站进巷口的阴影里。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "先听听，再递票。"
    "柜面里侧垂着半幅布帘，帘后算盘响了两声，珠子拨得干脆。"
    "一个伙计从帘后探出半个身子，往街上扫了一眼，又缩回去。"
    "苏三等那伙计退净了，才从阴影里出来，走到柜前。"
    "他从袖袋里摸出当票，票角那道折痕压着朱戳的边。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "死当，柜上兑银。"
    "帘后算盘停了。"
    "布帘掀开半边，铁掌柜站在帘后，围裙角搭在臂弯里，没系。"
    $ vn3_focus("qiantong", "angry")  # asset-inject:focus
    qiantong "苏先生。"
    "铁掌柜接过当票，先看朱戳，再把票翻过来，指腹在纸角捻了一下。"
    "纸角有毛边，新茬。"
    "他把票放回柜面，一只手在围裙口袋上按了两回。"
    $ vn3_focus("qiantong", "sad")  # asset-inject:focus
    qiantong "这张票，柜上没记档。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "戳是真的。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "戳是真的，纸不是柜上的纸。"
    "铁掌柜把票推回柜沿，算盘又拨了一珠，声音很短。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "官银的戳，落在私票上，先生叫苏某怎么兑。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "列位听书，都道苏某的嘴值钱。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "嘴值钱，票不值。"
    "帘后又有人拨了两下算盘，一下重，一下轻。"
    "铁掌柜的手停在算盘框上，没回头。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "票留下，人走，银两明日柜上送到铁记。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "苏某的规矩，一手票，一手银。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "柜上也有柜上的规矩。"
    "苏三的尾尖在袍摆后拍了一下，乱了半息，又停住。"
    "他把票从柜沿收回来，折痕那面朝里，卷进袖袋。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "先生那本新书，讲到官银那一段了没有。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "讲到一半。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "讲完之前，票在柜上放着，利息照算。"
    "苏三站在柜前没动，爪在袖袋里把折角又抚了一遍。"
    "折角没平，票纸在他指腹底下硌着一道棱。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "先生走好，帘子就不送了。"
    "布帘落下，帘后的算盘接着响，珠子一颗一颗，数得不紧不慢。"
    "苏三转身出门，在门口站了一息，数了三下。"
    "他沿墙根往北走，绕过巷口，贴着一壶春外墙走了半条街。"
    "墙根一溜拴钱的铁链，从外柜后窗绕到院角，链环上锈迹断了一截，新亮。"
    "他蹲下摸了摸链环，掌垫沾了一点铁锈末。"
    "链子贴着墙根绕了一圈，末头钉进外柜墙里，帘后那口算盘就在链子尽头。"
    "他站起来，把袖袋口掖紧，顺着原路往一壶春走。"
    "长街上的幌子一盏一盏收了，一壶春那面还亮着灯。"
    "一壶春后门虚掩着，门缝里透出账房的灯。"
    "他推门进去，沈锋坐在桌边，酒葫芦搁在桌上，壶嘴对着门。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "票没兑成。"
    "苏三把当票放在桌面上，折痕朝上，朱戳歪着。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "铁掌柜说，戳是真的，纸不是柜上的纸。"
    "沈锋把票拿起来，先看戳，再看纸角的新茬。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "纸哪儿来的。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "苏某没问出来。"
    "苏三从袖袋里摸出折扇，扇骨在爪里咯了一声，他合上，压在票旁边。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "外柜墙根有一圈铁链，绕到后窗，链环新换过一截。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "钱进钱出，走链不走门。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "帘后的算盘，苏某在外面听了一路，一直没停。"
    "沈锋把票放回桌面，拿袖口擦了一下空葫芦。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "票留在柜上，还是他们收回去了。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "票在苏某袖袋里。"
    "沈锋从桌上提起酒壶，倒了一碗，推到苏三面前。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "喝了，明早去巷口，看链子换环的时辰。"
    "苏三端起碗，没喝，碗沿停在吻部前。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "沈爷，这本话本讲到官银，还讲不讲完。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "讲。"
    "苏三放下碗，从袖袋抽出话本，翻到折角那页，掌心顺着折角慢慢捋过去。"
    "折角还在纸上留着一道印。"
    "他把话本合上，和当票摞在一起，压到桌角灯影最边上。"
    "灯芯爆了一下，光缩了半寸，票纸的朱戳在暗处还留着一点红。"
    "账房里只点一盏灯，灯芯上的油往下淌了一线。"
    "铁掌柜站在账桌后头，围裙角提在爪里，擦了两下手。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷这么晚还坐得住，柜上给添灯油。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "不用。"
    "沈锋把酒葫芦搁在桌上，拿袖口擦了一下，又擦了一下。"
    "铁掌柜从架上取了账本，翻开，往自己怀里挪了半寸。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "外客一，久坐，柜上记着。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "记着就好。"
    "铁掌柜拨了两颗算盘珠子，珠子撞在框上，没出响。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷要看哪本账，柜上拿哪本。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "十年前霜降后第三日，黑水陂那页。"
    "算盘珠子停了。"
    "铁掌柜把账本合上，笑放深了两分。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷说笑了，黑水陂是水路，柜上只记酒钱。"
    "沈锋的斗笠往前推了半寸，压住桌角。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "酒钱也行。那晚的酒钱，谁付的。"
    "铁掌柜提围裙角擦手，拇指在袋口蹭了半下。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "过了十年的酒钱，柜上哪儿还记得。"
    "灯芯又爆了一下，账本的毛边在灯下露出一道新茬。"
    "沈锋的目光停在那道茬上，停了三息。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "账本换过订线。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "旧账翻散了，柜上重钉的。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "重钉的账，页数对得上么。"
    "铁掌柜没答，把账本放回架上，放得很正。"
    "门帘掀开，苏三走进来，折扇握在爪里，没开。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "掌柜的，苏某的话本，上月在你这儿聘的。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "苏先生的书，柜上付的是润笔。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "润笔之外，那页官银，是谁念给苏某听的。"
    "铁掌柜提围裙角，又擦了一遍手。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "苏先生说书，念什么都是苏先生那张嘴念的。"
    "苏三的尾尖拍了两下，停了半息，又拍了一下。"
    "他把折扇合上，扇骨抵在掌心里。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "苏某记得，递稿子的是个看门的。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "柜上人手多，记不清哪一位。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "记不清，就一页一页想。"
    "沈锋从桌上拿起那摞纸，当票抽出来，泉字戳朝上。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "一壶春的外柜，是你家的戳。"
    "铁掌柜低头看了一眼，又抬起头。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "戳是柜上的戳，票是客人的票。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "客人是哪一位。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "当票不留名，柜上只认戳。"
    "沈锋把当票压回话本上，压在折角那页。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "那这本话本里的官银数目，你听过没有。"
    "铁掌柜的手压在围裙口袋外面，拇指蹭过袋口。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "书上的数目，做不得账。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "做不得账，苏某也念得出。台上台下，念的是同一个数。"
    "铁掌柜提着围裙角的手停住了。"
    "灯油淌到灯座边上，积了小小一滩。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷今晚，是想对账，还是想喝酒。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "先对账。"
    "铁掌柜笑不动了，把笑放深两分，转身去够架上的旧账。"
    "他的爪在几本账脊上挨个按过去，按到第三本，停了。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "黑水陂那本，柜上找找。"
    "苏三的尾尖在身后拍了一下，又拍一下，乱了半息。"
    "他把话本从桌角拿起来，把折角抚平，抚了一遍，又抚了一遍。"
    "折角抚平了，纸上的印还在。"
    "沈锋把当票抽出来，和话本分开，票面朝下扣在桌上。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "票先押在柜上，官银的数，明早对。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "柜上记着。"
    "铁掌柜捧着旧账本转回来，账本边上夹着一支秃笔。"
    "苏三把折扇攥紧了些，扇骨的茬口在灯下露出一道白。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "掌柜的，苏某念数的时候，你在台下第几桌。"
    "铁掌柜翻开账本，指头在纸页上停住。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "苏先生明早再问，柜上今晚要对账。"
    "灯芯又短了一截，光落在账本摊开的那页上。"
    "沈锋把酒葫芦收进怀里，壶嘴对着门的方向。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "对吧。"
    "苏三把话本合上，压回桌角灯影最边上，当票的泉字戳朝上，压在话本折角上。"
    call vn10_cg_mount_cg15  # CG 挂载: cg15
    "铁掌柜把账本往烛光外推了半寸，指腹在毛边新茬上捻了一下。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷说笑了，柜上的账，烂纸也比人嘴牢靠。"
    "沈锋没接话，只把桌角那页账纸捏起来，对着灯照了照背光。"
    "纸背透出半个泉字戳，油墨旧得发灰，边上一圈洇痕是水渍干后留下的圈。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "水渍。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "地窖潮，账房靠窖，纸受潮也是常事。"
    "苏三的折扇合上了，扇骨茬口贴进掌心。"
    "他的尾尖在袍角后拍了两下，第二下慢了半息。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "掌柜的，水渍走圆圈，灯烟熏的是黄边，这圈子太齐了。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "苏先生看纸比看客还细。"
    "铁掌柜提围裙角擦了擦爪，又擦一遍。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "柜上记着，苏先生的束脩，上月还差三成没结。"
    "苏三把折扇在桌上一放，扇柄对着自己，扇面朝着账本。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "账能等，纸角不能等。这页侧口的毛边，跟柜上如今这刀纸，差一个茬。"
    "沈锋把账纸搁回账本上，纸角与毛边新茬对了半寸，没对齐。"
    "灯芯爆了个小花，光晃了一下，铁掌柜的脸明暗各半。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "旧年立的纸是账房老周经手，人前年没走。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "没走。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "没走。柜上不留旧账的经手人，沈爷是知道的。"
    "沈锋的爪在桌面敲了一下，不重，落在那半寸没对齐的空处。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "经手人没走，账还在柜上走了十年。"
    "铁掌柜笑不动了，笑却放深了两分，鬃毛沿着颈线塌下去一层。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷要翻旧账，明早翻，翻到哪页柜上认哪页。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "那苏某今晚就念到这页。"
    "苏三的手指按住账纸，往灯下又推了一寸。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "黑水陂，霜降，外客一，久坐。列位听听，这久字底下还压着一个字。"
    "沈锋俯身，右爪那根缺指的空位抵在纸沿上。"
    "纸页边缘那处墨点被灯照透了，是个被划掉的入字，钩还剩半笔。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "入。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "笔误。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "笔误不改，划了十年。掌柜的，苏某上月受聘编书，聘钱是谁递的。"
    "铁掌柜的一只手在围裙口袋上按了两回。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "柜上不记得。柜上记得的都记在账上。"
    "苏三的尾尖彻底停了，扇子还在桌上，他没去拿。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "那好，苏某把聘书的落款背给沈爷听，背错一个字，这页账今晚就算笔误。"
    "沈锋直起身，把壶把转向自己，没往门口偏。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "背。"
    "灯芯又矮下去，铁掌柜先一步伸手，把账本从灯下合上了。"
    "苏三的手指还留在账本封皮上，没有收回。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "明早。柜上认账，也认时辰。"
    "沈锋看了苏三一眼，苏三把按在封皮上的手指一根一根收回来。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "明早就明早。徒弟那句，苏某先欠着。"
    "铁掌柜抱着账本退了半步，围裙下摆扫过桌腿。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷的酒钱，柜上今夜也免了。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "记账上。"
    "铁掌柜袖口蹭过柜角，转身往柜台走，脚步踩过一只碎坛的碴，没有低头。"
    "苏三把话本从桌角灯影里拿起来，抚平折角，抚了两回。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "沈爷，那半笔钩子，苏某在台上背到过。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "背书的人收了钱，背错一个字，钱翻倍。苏某没背错。"
    "沈锋提起空壶，朝柜台方向晃了一下，没出声。"
    "灯芯烧到根了，火苗缩成黄豆大的一点，账房方向传来算盘珠子的响。"
    "苏三把裂扇捡回爪里，扇骨茬口对着那点灯火举了举。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "扇骨留着，茬口对得住灯，苏某的话也对得住。"
    "沈锋的爪按在腰刀的鞘上，刀没出，鞘口的皮绳松了半圈。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "对得住就行。明早，老位子。"
    "算盘声停了一下，又响起来，比先前慢了几个珠子。"
    "苏三把折扇插回后腰，话本夹在腋下，朝后门方向看了最后一眼。"
    "后门的门缝里透出后院的土腥气，混着一点酒糟味。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "沈爷，明早的那页，苏某先占个前排。"
    "沈锋把倒扣的碗翻过来，扣回桌上，碗底压住了那道灯影。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "占着。"
    "苏三出后门时，门轴响了半声，他用手掌垫住门框，把那半声压回木缝里。"
    "后院堆着空酒坛，坛口朝天，接住檐角滴下的残酒，一滴，又一滴。"
    "他绕过坛堆，靴底碾过一摊酒糟，鞋帮上沾了湿痕。"
    "账房的窗纸透着灯火，算盘声从窗缝里漏出来，一声慢，一声更慢。"
    "苏三在窗下停了半步，折扇从后腰抽出来，又合着，没开。"
    "窗里铁掌柜的声音隔着纸传出来，比白日里客气了三分。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "看门的，夜里的门闩，落两道。"
    "门外应了一声，脚步往大门方向去了，靴底蹭着门槛。"
    "苏三把折扇插回去，绕开窗下，从酒坛堆另一侧往巷口走。"
    "巷口挂着一盏气死风灯，灯罩上糊了灰，火苗矮矮的。"
    "他在灯下站住，把话本从腋下抽出来，翻开折角那页。"
    "折角压出一道旧痕，痕里嵌着一点碎屑，他用爪尖剔了剔，没剔出来。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "列位，明晚这一段，得换个说法了。"
    "巷子里没人应，灯罩里的火苗晃了一下，又直回去。"
    "他合上话本，折角抚平一回，走两步，又回头抚平第二回。"
    "长街尽头传来更梆，两长一短，夜巡的梆子过了街角就远了。"
    "苏三把话本揣进怀里，往车马店方向走，尾尖在袍摆后一下一下地拍。"
    "拍子走到半路乱了半息，他自己察觉了，尾尖停住，垂下去。"
    "车马店的柜台后点着一盏小灯，店家趴在柜上打盹，听见门响抬起头。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "一间房，靠里的。"
    "店家推出一本宿簿，苏三报了个假名，腔还是台上的腔，字咬得圆。"
    "他数钱压在宿簿上，铜钱摞齐，一枚不多，一枚不少。"
    "店家把钥匙推过来，他接了，钥匙牌上刻着丙字，边角磨得发亮。"
    "上楼时木梯一级一级响过去，他踩着梯阶，末了几级踩着比先前发闷。"
    "丙字房里一床一桌一灯，灯芯剪过，火苗不高。"
    "苏三关门，落闩，把话本摊在桌上，压着灯座。"
    "他把折扇从后腰抽出来，裂口朝上，扇骨茬口对灯举了一回。"
    "茬口在灯下泛白，两半扇骨错开半指，他没去对齐。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "苏某这张嘴，说了十年的书，头一回给自己折了角。"
    "他把折扇放在话本上，扇骨压着折角那页，正好盖住那行字。"
    "桌上有个粗陶水碗，他倒了半碗凉水，喝了，碗底磕在桌面。"
    "窗外长街的梆子又响，三长，巡夜过半了。"
    "他吹灯，摸黑坐回床沿，靴子脱了一只，另一只卡在靴筒里。"
    "黑暗里他没躺下，爪搭在膝上，尾尖垂在床沿外，一动不动。"
    "楼下店家翻了个身，柜上的灯灭了，整条街只剩更梆。"
    "话本在桌上黑着，折扇压着它，茬口对着门的方向。"
    "同一刻，一壶春大堂的灯只剩柜上一盏，铁掌柜拨完最后一排算盘珠子。"
    "他把账本从桌上拿起，往怀里挪了半寸，又挪回去，压在算盘底下。"
    "账本侧口有一道毛边新茬，纸茬比旧页白，他拿拇指碾了碾。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "看账的，明早寅时来，这一页重誊。"
    "内间应了一声，脚步声近，又停在门帘外。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "誊完旧页，新茬那页，单收。"
    "他提围裙角擦了擦手，暗渍还是没擦掉，他擦第二回。"
    "柜上灯芯爆了个花，他伸手把灯往柜里侧挪了半掌。"
    "后院方向飘来酒糟味，他推开半扇窗，闻了闻，又合上。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷说笑了，柜上记着，明早的位子，照旧。"
    "这句话说给空堂听，堂里只有灯花又爆了一声。"
    "他把灯吹了，摸黑往内间走，踩过白日碎的坛碴，不低头。"
    "账本留在柜上，算盘压着，毛边新茬朝着门缝透进的那一线街灯。"
    jump vn10_ch15

# ---------- Ch15 ----------
label vn10_ch15:
    $ vn3_bgm("tension")
    scene bg vn10_zhang_fang  # asset-inject:bg
    # CG: CG16《酒坛见底》：账房摊牌，名录对到同一段空白，坛底只滴出一点（沈锋、霍山）
    "账房窄，一张账桌顶到墙，桌角油渍深得发亮。"
    "铁掌柜侧身坐在桌后，围裙上的暗渍朝里，算盘搁在手边。"
    "沈锋站在桌前，腰刀连鞘，斜靠在左腿外侧，刀穗垂着不动。"
    "门在身后掩上，油灯光只照到桌面一半。"
    $ vn3_focus("qiantong", "angry")  # asset-inject:focus
    qiantong "沈爷稀客，柜上头一回请沈爷进账房。"
    $ vn3_focus("shenfeng", "angry")  # asset-inject:focus
    shenfeng "掌柜的请，我就站。"
    $ vn3_focus("qiantong", "sad")  # asset-inject:focus
    qiantong "站着好，站着不沾油。"
    "铁掌柜拿围裙角擦了擦手，把一本账册从抽屉里端出来，摊在桌面正中。"
    "账本边角磨得圆了，侧口却有一截毛边新茬，纸茬发白，割口齐整。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "柜上记性不好，全靠这本账。沈爷既然来了，我念一遍，您替我听错处。"
    "算盘珠子被他一枚一枚拨开，先打酒账。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "霜降前二十日，酒六十三坛，赊出去九坛，收回五坛，坏了半坛。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "霜降后头一日，西角老位子，酒三碗，铜钱十二文，柜上记着。"
    $ vn3_focus("shenfeng", "sad")  # asset-inject:focus
    shenfeng "记对了。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "记对了就好。往后是老账，沈爷耐心听。"
    "他翻页的手指停在半途，指腹压住纸角，才继续翻。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "十年前，柜上代一壶春收过三笔死当。头一笔，官银两锭，四十两当票一纸。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "第二笔，铁器一担。第三笔没写货名，只写了外客一，久坐。"
    "沈锋的爪尖在腰刀刀穗上按了一下，没接话。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷说笑了，这些旧账跟您喝酒有什么相干。"
    "他把账本往怀里挪了半寸，灯光斜过来，照见侧口毛茬上粘着一小片纸屑。"
    "沈锋把手伸到桌上，掌心朝上摊在桌沿。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "账本给我看看。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "账是柜上的命。"
    "铁掌柜一只手在围裙口袋上按了两回，按完才把账本推过来一寸。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "就一寸。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷看戳记，别翻侧口。"
    "沈锋没碰侧口，先看封面右下的墨戳，戳记是一壶春外柜的印，年份磨淡了半边。"
    "他再捏纸角，指腹捻过毛茬，茬口是新割的，纸屑还没落定。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "撕过页。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "装订松了，柜上自己裁齐。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "裁齐用剪。这是刀口。"
    "铁掌柜笑不动了，把笑往深里放了两分，拨了一颗算盘珠。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷懂行。那我也说句懂行的。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "青石滩上有三处浮标，浮标底下三条船，船上金子，沉在黑水陂。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "这事账上没记，可沈爷的耳朵比账本灵。"
    "沈锋把账本推回去，推到桌沿，刀口那截毛边正对着铁掌柜的手。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "三条船，一条是我的价。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷说笑了。"
    "铁掌柜合上账本，压住那截毛边，另一只手搁在桌沿。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "四十两当票也摆上来了，官银两锭记在死当栏，一页不少。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "少的那页，在刀口上。"
    "账房里只剩算盘珠子碰框的一声，灯芯爆了个小火星。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷要听全账，就得坐下来听。柜上记着，您是久坐的客。"
    "沈锋坐下，凳脚在地上蹭出一声短响。"
    "霍山靠在门边，重刀还横在他臂弯里，没落桌。"
    "铁掌柜把灯往桌心挪了半掌，账本摊开，侧口的毛边新茬对着火光。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷既然要听，柜上就从头念。"
    "他提起围裙角，擦了两下手，才把指头按在账页上。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "十年前，霜降后第四日，黑水陂水路三船。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "船钱不是柜上的，是过路客自己付的。柜上只记了一笔中钱。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "中钱几成。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "三成，写在水脚栏里，沈爷可以对着灯看。"
    "沈锋没看灯，看的是纸角，纸角有一道折痕压得很死。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "第二笔，金子。北边来的货，柜上代收了两封。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "收条写的是茶价，入的却是死当栏，官银两锭对冲。"
    "霍山在门边咳了一声，拇指按了一下领口的铜扣。"
    $ vn3_focus("huojun", "angry")  # asset-inject:focus
    huojun "两封金子，几斤。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "霍爷，账上称过，十一斤三两。"
    $ vn3_focus("huojun", "sad")  # asset-inject:focus
    huojun "经手的是谁。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "账上没名字，柜上记着经手的手，右手缺一根爪；那是早年过账的经手人，右手，不是如今坐柜的人。"
    "沈锋把右爪平放在桌面上，缺的那根对着灯。"
    "灯芯又爆了一下，火星落在账本边，铁掌柜用围裙角按灭了。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷别急，第三笔才是要紧的。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "第三笔，死当。四十三张死当票，去年一整年。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "其中一张，四十两，官银，当的是一口刀。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "谁的刀。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "当票没写名姓，柜上的规矩，死当不问来路。"
    "铁掌柜把账本往怀里挪了半寸，另一只手缩进围裙底边。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "这三笔账，今日摆出来，是给沈爷面子。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "柜上还想说句体己话。"
    "他笑了一半，笑不动了，脸上的皮肉僵在那里。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "听全账的人，柜上记过三位。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "前两位的名字，如今刻在城外的乱葬岗碑上。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "第三位是沈爷，柜上还不想添这一笔。"
    "霍山把重刀换到左手，刀尖朝下，点在地上没出声。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "掌柜的，这算客气，还是算递话。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "霍爷，柜上做生意，从来不递刀，只递账。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "账念完了，念到哪儿，人心就到哪儿。"
    "铁掌柜拨了一下算盘，珠子归位，一声脆响。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷听完这三笔，要是还想添第四笔……"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "柜上劝一句，第四笔是买命的账，价高，也没人敢接。"
    "沈锋拿起桌上的空葫芦，用袖口擦了一下，又放下。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "掌柜的，账本借我一夜。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "账本不能离柜，这是柜上的规矩。"
    "铁掌柜合上账本，毛边新茬夹在指头中间，往怀里收。"
    "灯焰晃了一下，把三个影子在墙上叠成一团。"
    "霍山的耳朵朝门缝扫了一圈，门外没有脚步声。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "沈锋，他念的账，一半是给我们听的。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯，另一半，是念给门外的人听的。"
    "铁掌柜把账本塞进围裙里侧，胸口起伏了一下。"
    "他伸手把桌上的灯芯挑短一截，火苗矮下去，墙上的影子也矮下去。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷，夜深了，柜上要落闩。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "落闩前，把话说完。"
    "铁掌柜拎起围裙角擦手，掌心在布上来回蹭，手上不急。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷说笑了，柜上的话，刚才都摊在桌上了。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "那笔十年前的路钱，走的是谁的柜？"
    "铁掌柜拨了一下算盘珠子，珠子响一声，停了。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "霍爷，陈年的账，柜上翻不动。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "翻不动，还是不敢翻。"
    "铁掌柜把笑放深两分，露出一点牙。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "霍爷的刀在桌上，我的算盘也在桌上，各记各的。"
    "沈锋把壶把转回自己这边，壶嘴仍对着门。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "外客一，久坐。这行是谁添的。"
    "铁掌柜的手在围裙口袋上又按了两回。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "柜上记着，坐过的客，都得记一笔。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "记字是新墨。"
    "屋里静了片刻，灯焰贴着灯芯烧，芯头发出一点细响。"
    "铁掌柜低头看了看自己围裙上的暗渍，用指腹抹了一下，没抹掉。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷，柜上做的是小生意，墨水便宜，将就着用。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "将就着用，也讲个数。你开个数。"
    "铁掌柜笑了，笑声很短，出口就收住。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "霍爷说笑了，柜上开不起价。"
    "他弯腰，从桌底拖出一只小木匣，摆在桌角。"
    "匣子没上锁，掀开一条缝，里头码着几串钱。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "二位远来，这是柜上的一点茶水钱。"
    "霍山用没缺的那只耳朵扫了扫门缝，门外还是没有脚步声。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "茶水钱买不来我兄长的过所。"
    "铁掌柜把匣盖合上，扣紧，推到桌子中间。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "过所入册，册在捕衙，霍爷该去问官面。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "官面问过一遍了。册上少了一页。"
    "铁掌柜的手停了，停在匣盖上，没有收回去。"
    "灯焰又矮了一分，屋子四角的黑压下来一些。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷，夜里风大，话传得远。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "传得远，就当是替我送信。"
    "铁掌柜把手收回来，两只手一起按在围裙口袋上。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "柜上明白了。沈爷要的不是钱。"
    "他绕过桌角，走到灶边，拿火钳把灶膛里的火压了压。"
    "火星子跳了一下，落在灰里，灭了。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷在这张桌上坐了十年，柜上一向当作自己人。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "自己人，就把自己人的账算清。"
    "铁掌柜用火钳拨了拨灰，把一截没烧透的木柴推进膛心。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "旧账翻出来，灰都要扬起来，扬起来呛的是这一屋子人。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "呛不着你。你的后门开在哪个巷子，我认得。"
    "铁掌柜把火钳靠在灶边，回过身，笑还挂在脸上。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "霍爷认得路，那是霍爷的本事。"
    "他走回桌边，弯腰把那只钱匣提起来，掂了掂，又放回桌角。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "匣子留下，二位慢慢数。数完了，门在左手边。"
    "沈锋没看匣子，眼睛落在铁掌柜围裙口袋鼓起的那一块。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "掌柜的，账本在兜里发烫吧。"
    "铁掌柜的手在口袋上按了按，松开。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷这话，账本压在柜底，锁着。"
    "他转过身，走到柜台后头，弯腰，把一只黑漆木匣推进柜底最里侧。"
    "匣子贴着墙根往里推，木头刮着地面，拖出一声长响。"
    "他直起腰，拍了拍围裙上的灰，拍了三下。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "夜深了，二位慢走。柜上落了闩，外头的事，柜上就不知道了。"
    "他伸手把灯芯又挑短一截，火苗只剩豆大一点。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "路上黑，二位看着脚下。"
    "沈锋拿起空葫芦，用袖口擦了一下，插回腰间。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "掌柜的，替我记一笔。"
    "铁掌柜的手停在灯档上。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "外客一，明日还来。"
    "铁掌柜把笑放深两分，下巴朝桌沿略一低。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "柜上记着。"
    "灯焰矮下去，柜底那只黑漆木匣的边角，在暗里泛着一点油光。"
    "门板在身后合上，闩落进槽里，声音很实。"
    "长街上只剩檐角一盏残灯，火苗被风压得贴着灯罩。"
    "霍山把斗篷领口的铜扣按了一下，抬头看街两头。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "他没问我们问什么。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "十年了，柜上还替一个客人留位子。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "每年霜降后第三日，我来喝一碗。"
    "霍山的尾巴在斗篷下停住，没摆。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "今天你多问了一句匣子。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "他多按了两回口袋。"
    "街面石缝里积着白天泼的水，踩上去结了层薄霜。"
    "沈锋把斗笠往前推了半寸，影子压过第一块界石。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你说打手是听柜上的话。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "铁棍是新的，棍柄缠了布。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "缠布的手法呢。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "从外往里收口，收在虎口那一侧。"
    "霍山伸出没缺的耳朵，往街尾听了听，然后收回。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "没人跟。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "今晚没有。"
    "两人走过一壶春外柜，门板上糊的封条翘起一个角。"
    "霍山用爪背把翘角按平，按了两下没按住，松了手。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "封条是新贴的，浆糊还潮。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "柜上记着。"
    "霍山笑了一声，很短，收在喉咙里。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你学他说话。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "学得不像。"
    "街尾岔进后巷，巷口堆着几只碎坛，坛口朝下扣着。"
    "沈锋停在一扣碎坛前，蹲下去，用缺了一爪的右手拨开坛沿的碎瓷。"
    "瓷片下压着半截布条，靛青色，边口烧焦。"
    "他捏起来，先看布角，再翻过来看针脚。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "围裙上的布。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "洗不掉的那块渍。"
    "沈锋把布条在指上绕了一圈，收进袖袋。"
    "霍山蹲下来，左掌在膝上蹭了蹭。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "坛是今夜碎的，瓷茬还白。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "他踩过去，没低头。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "掌柜的怕的东西不在坛里。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "在匣里。"
    "巷子深处有水声，是黑水陂那边漫过来的细流。"
    "霍山站起来，重刀的背带在肩上磨了一声。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长的过所，朔州关入册，走的也是这条水路。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "我知道。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你知道什么。"
    "沈锋没答，站起来拍了拍膝上的灰。"
    "他退半步，把那只扣着的碎坛用脚尖转了半圈，坛底朝外。"
    call vn10_cg_mount_cg16  # CG 挂载: cg16
    "坛底刻着一个钱字，刻痕里的泥是新蹭上去的。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "铁掌柜。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "钱家的坛。"
    "巷口残灯忽然灭了一盏，是灯油烧到了底。"
    "霍山的金眼在暗里转向巷尾，缺角的左耳贴向风。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "脚步，一只，轻。"
    "沈锋把手按回腰刀，没有拔。"
    "脚步声停在巷口外，隔了一息，又退回去两步。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "看门的。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "来看我们走到哪。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "回去报账。"
    "那脚步声转身，越走越快，踩过街面薄霜，碎了两声。"
    "霍山把刀背带紧了紧。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "匣子明天还开吗。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "看门的会回话，掌柜的会挪匣子。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "那就今晚。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "今晚我喝茶，不喝酒。"
    "霍山顿了一下。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "什么意思。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "回车马店，先睡觉。"
    "沈锋转身往巷外走，斗笠边沿滴下一线檐水。"
    "他沿着巷外走几步便停一停，落脚专挑结了霜的石缝。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你留脚印给他看。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "柜上爱看账，就给他看账。"
    "后巷尽头连着车马店的灯，门缝里漏出一线黄。"
    "看门伙计的影子在街对面墙根缩了一下，又直起来。"
    "沈锋经过时没看那边，只把袖袋里的布条又按了一下。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "布条给我。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "明天给你。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "为什么。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "今晚它还是我的。"
    "霍山的尾巴从斗篷下扫出来，拍了一下自己的腿。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "十年前的账，你记在哪。"
    "沈锋在车马店门前站住，抬手摘斗笠，抖了抖檐上的水。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "记在每年霜降后第三日。"
    "他把斗笠挂在门边钉子上，推门进去，门轴响了一声。"
    "霍山跟进去之前，回头往街上看了一眼。"
    "街对面墙根空了，只剩那盏残灯，火苗又立了起来。"
    "车马店堂里点着两盏油灯，柜台后的老者抬头看了一眼，又低头拨算珠。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "两间房，靠里的。"
    "老者从梁上取下两块木牌，牌角的麻绳磨得发亮。"
    "沈锋数出六枚铜钱，压在柜面的算盘旁。"
    "老者把铜钱扫进抽屉，指了指楼梯口。"
    "霍山进门，先把没缺的那只耳朵朝堂后扫了一圈。"
    "堂后堆着草料，两个伙计在灯下铡草，刀口一下一下落。"
    "霍山的视线在那两把铡刀上停了停，才跟上楼梯。"
    "楼梯板第三级松了，沈锋踩上去时先落前掌，再落脚跟。"
    "霍山跟着踩同一块板，板子响了两声。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "十年前，黑水陂。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "卖路的是谁。"
    "沈锋在走廊尽头站住，掏出钥匙，钥匙环上还挂着半截红绳。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "先进屋。"
    "门开了，屋里一张板床，一方桌，桌上一盏灯，灯芯剪得很齐。"
    "沈锋把腰刀连鞘搁在桌上，刀尖朝内。"
    "霍山把九斤重刀横放在自己那张床沿，刀尖对着胸口。"
    "两把刀隔一张桌，谁也没碰谁。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我问的是人。"
    "沈锋坐下，拔开酒葫芦的塞子，往两只粗碗里倒酒。"
    "葫芦夹层里缝着半页名录，他擦葫芦时指尖总避开那道缝。"
    "酒线细，一碗只倒七分。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "喝完这碗再说。"
    "霍山没动碗，指头抵了抵领口。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长的过所，朔州关入册，出了关就没影。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "同一批入册的还有三个客商，都死在陂下。"
    "沈锋端起自己那碗，喝了半口，把碗放下。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "陂下的水，那年入秋前发过一回。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "水冲不走四个人的刀。"
    "沈锋拿袖口擦了擦葫芦，一下，又一下。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "冲不走。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "那刀在哪。"
    "沈锋把葫芦塞好，壶嘴转了个方向，对着门。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "刀沉在陂底。三把。"
    "霍山的指头在床沿敲了两下，停住。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "第四把呢。"
    "屋里静了一阵，楼下铡草的刀口还在一下一下落。"
    "沈锋又提起壶，把霍山那碗添满。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "喝了。"
    "霍山盯着他，金眼里没有笑。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你不喝满碗，我不喝。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "十年来我喝的都是半碗。"
    "霍山忽然笑了一声，短促，笑完咳了两下。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "好。半碗就半碗。"
    "他端起碗，一口干了，碗墩回桌上。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "第四把。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "第四把在柜上记着。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "哪个柜。"
    "沈锋把碗推回桌心，碗底沾的酒在桌上洇出一小圈。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "霜降后第三日，你自己去看。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我今晚就去。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "今晚柜上落了门闩。"
    "霍山摊开一只手掌看了看，又收拢。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你到底欠他什么，还是欠我兄长什么。"
    "沈锋没答，起身把灯芯拨亮了一分。"
    "灯花爆了一下，落在桌面，灭了。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "睡吧。天亮我带路。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "带去哪。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "黑水陂。"
    "霍山把重刀从床沿提起来，掂了掂，又放回去。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "陂底三把刀，你数过。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "去年枯水，我下去数过。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你早知道我兄长的刀在其中。"
    "沈锋脱了靴子，把靴筒口朝下，磕了磕，磕出一粒草籽。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "十把刀里，有一把刀柄缠黑绳。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "是我兄长的缠法。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "绳还是湿的。"
    "霍山盯着桌上那半碗酒，酒面已经平了。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "湿的。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "陂底不干。"
    "霍山吹熄了自己那盏灯，躺下去，靴子没脱。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "沈锋。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你要是又在骗我。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "我知道。"
    "霍山不再说话，缺角的左耳朝门的方向支着。"
    "沈锋吹熄自己那盏灯，黑暗里只有楼下铡草的刀口，一下，又一下。"
    "他把腰刀从桌上挪到枕边，刀柄朝自己，然后才合眼。"
    "后半夜有车马进店，轮轴碾过门槛，木料响了一声。"
    "沈锋睁开眼，没动，先听。"
    "赶车的吆喝了两声，卸套，饮骡，然后安静下去。"
    "隔壁霍山呼吸匀着，缺角的耳朵朝着门，人躺着没动。"
    "沈锋摸了摸枕边的刀柄，刀柄是凉的。"
    "他重新合上眼。"
    "再睁眼时，窗纸发灰，院里有人抱柴，柴枝断口的声音很脆。"
    "他坐起来，先拿袖口把酒葫芦擦了一遍，塞紧，挂回腰后。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "霍山。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "醒了。"
    "隔壁的声音隔着板壁过来，接着是靴子落地，一声沉，一声轻。"
    "霍山推门进来，重刀背在身后，铜扣按在领口上。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "店家说早汤有羊肉。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "先不去堂口。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "为什么。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "后门那匹骡子，昨夜多了一副鞍。"
    "霍山的拇指在铜扣上按了一下，停住。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你几时看的。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "车马进店那会儿，窗纸上有影。"
    "霍山笑了一声，笑完咳了半下。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "看影都能看出鞍来。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "鞍上有铜钉，走动的时候响。"
    "院里抱柴的人停了，柴放在地上，脚步朝正门去了。"
    "沈锋把腰刀掖进袍襟下面，斗笠往前推了半寸。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "走后门。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "汤呢。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "凉着喝。"
    "霍山掀开门闩，先探出半个肩膀，没缺的耳朵扫了一圈廊下。"
    "廊下晾着两条湿绳，绳头滴下来的水在地上积了一小片。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "绳换了新的。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "旧的收走了。"
    "两个人贴着廊柱过去，穿过堆柴的夹道。"
    "后门的门板虚掩着，门轴上抹了油，油是新抹的，指头一捻还黏。"
    "沈锋先出去，霍山跟进，把门带回原来的角度，多合了半指。"
    "外面是早市前的巷子，摊贩的板车还没支起来，只有一家烧饼铺起了火。"
    "沈锋不走街心，贴着墙根，每过一处门洞先停半步。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "去哪儿。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "一壶春外柜开门早。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "当铺。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "外柜收当，也记客。"
    "霍山跟上他的步子，重刀在背上一颠一颠。"
    "巷口过来一个挑担的，担子上是陶碗，两人让到墙边。"
    "挑担的看了他们的刀一眼，低头走了。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "铁掌柜知道你们来了多久。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "十年。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "他不知道我在。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "账上会记。"
    "烧饼铺的香气飘过巷子，霍山的肚子响了一声。"
    "沈锋从怀里数出几枚钱，压在墙缝里，指头点了两下。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "买四个，路上吃。"
    "霍山去铺子，沈锋留在巷口，斗笠压着，看街面上开板的一家一家。"
    "街对面，一个独眼的汉子靠着屋檐，正朝这边望。"
    "汉子见他被看，转身进了檐下的小门。"
    "沈锋没有动，只把手收回来，搭在腰后葫芦上。"
    "霍山拎着油纸包回来，纸包还烫。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "摊主问，给谁带的。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "你怎么答。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "给个饿的。"
    "两人分了饼，就着巷子里的风吃。"
    "沈锋吃了一半，把剩下的半张饼包好收回怀里。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "外柜在前面。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "先绕后巷，看卸货的门。"
    "霍山把最后一块饼塞进嘴里，拍了拍手上的芝麻。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "走。"
    "后巷窄，两侧墙皮发潮，墙根堆着空酒坛。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "卸货的门朝哪边开。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "往里开，门后有闩。"
    "霍山没缺的那只耳朵先动了动，扫了一圈巷口。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "没人跟。"
    "沈锋贴墙走了半条巷，在卸货门前停住。"
    "门缝里透着灯，里面有人拨算盘，珠子声一下一下。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "账房的灯。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "记下了。"
    "霍山伸手推了推门，门闩着，没响。"
    "门框下沿有几道新刮的痕，木茬发白。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "抬过重东西。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "往外抬，痕朝外。"
    "巷子深处有水声，霍山回头看了一眼。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "黑水陂离这儿多远。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "过两条巷，再下一道坡。"
    "霍山把重刀从背后转到身前，握着没松。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "先看陂，还是先敲门。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "先看陂。"
    "两人往巷子深处走，脚下避开碎坛。"
    "水声近了，风里带上来一股淤泥味。"
    "陂水不宽，水面上映着半轮月亮，岸边泊着两条平底船。"
    "霍山蹲下去，摊开掌看了看水面，再收拢。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "船底是湿的，刚靠岸不久。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "缆绳也新。"
    "沈锋蹲在船边，指头捻了捻缆绳上的毛刺。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "麻绳，三股，柜上用的那种。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "铁掌柜夜里往陂上送货。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "送什么，不知道。"
    "霍山站起来，拇指按了按领口的铜扣。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长那年的账，也过这片水。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "看着门口。"
    "陂对岸有脚步声，由远到近，然后停了。"
    "沈锋把斗笠往前推了半寸，压住月光。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "几个人。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "一个，走得很稳。"
    "霍山拉了沈锋一把，两人退到岸边的苇丛后面。"
    "对岸那人提着灯笼下了坡，灯笼罩着黑布，只漏出一条光缝。"
    "那人到了船边，把灯笼搁在船头，弯腰解开缆绳。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "看身形是看门的那个。"
    "那人把一样东西扛上肩，往船舱里放，动作不快。"
    "沈锋眯着眼看那东西的轮廓，长的，扁的，一尺多宽。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "木匣。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "匣子里是什么。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "不知道。"
    "那人放好木匣，直起身，忽然朝苇丛这边看了一眼。"
    "沈锋没动，霍山的手按在刀柄上，也没动。"
    "那人看了片刻，重新系缆，撑船离了岸。"
    "船往陂下游去了，水声拖着灯笼那条光缝，越来越远。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "跟不跟。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "不跟。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "回外柜。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "回外柜。"
    "霍山把重刀背回肩上，先一步往坡上走。"
    "沈锋落后半个身位，回头又看了一眼陂面。"
    "水面上什么都没有了，只剩月亮。"
    "那半页名录的另一半，在旧部那个独眼斥候韩五身上。"
    "他收回视线，跟上霍山的脚步。"
    "一壶春外柜的灯还亮着，门板下了两块，留一条缝。"
    "铁掌柜坐在柜台后面，围裙搭在膝上，手在围裙口袋上按了两回。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "两位回来了。"
    "沈锋进门，先看了一眼柜台，再看了一眼铁掌柜的手。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "掌柜的还没歇。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "柜上记着账，记完才歇。"
    "霍山进门，先把门缝里的风挡住，再站定。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "夜里送货的伙计，是看门的那个。"
    "铁掌柜拨了一下算盘珠子，抬眼看霍山。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "霍爷说笑了，看门的这个时辰在睡觉。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "陂上两条船，缆绳是柜上用的。"
    "铁掌柜笑不动了，把笑放深了两分。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "柜上做的是当铺的生意，不做船的生意。"
    "沈锋走到柜台前，把半张饼从怀里拿出来，放在柜面上。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "掌柜的，认得这个摊子吗。"
    "铁掌柜看了一眼饼，又看了一眼沈锋。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "东街的饼，沈爷买贵了。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "摊主问给谁带的。"
    "铁掌柜拇指在围裙口袋上按了两回。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷说笑了，柜上不认得摆摊的。"
    "霍山把重刀从肩上取下来，横放在柜台上，刀尖朝着自己胸口。"
    "铁掌柜看了那刀一眼，账本往怀里挪了半寸。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "霍爷这是做什么。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "刀摆出来，话也摆出来。"
    "铁掌柜把围裙搭回腰上，提围裙角擦了擦手。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "两位想问什么，柜上听着。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "夜里过陂的木匣。"
    "铁掌柜沉默了片刻，算盘珠子一颗也没动。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "柜上没有木匣。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我看见了。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "霍爷看见的，是水上的事。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "水上的事，归捕衙管。"
    "沈锋从柜台前直起身，看了一眼门缝外的巷子。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "掌柜的，十年前也这么说过。"
    "铁掌柜的手停在围裙口袋上，这回没有按下去。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷说的，是哪一年。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "霜降后第三日。"
    "铁掌柜把账本在怀里放正，抬头时脸上还是那副笑。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "柜上记着了。"
    "霍山的指头在柜台上敲了两下，停住。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "记在哪一页。"
    "铁掌柜翻开账本，摊到新的一页，提笔蘸了墨。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "外客二，夜访，久坐。"
    "他写完，把笔搁下，账本合上。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "两位还有别的事吗。"
    "沈锋看了看柜面上那半张饼，没有收回去。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "没有了。"
    "两人往外走，霍山最后看了一眼柜台后的灯。"
    "铁掌柜坐在灯下，手又放回围裙口袋上，按了两回。"
    jump vn10_ch16

# ---------- Ch16 ----------
label vn10_ch16:
    $ vn3_bgm("emotional")
    scene bg vn10_jiu_jiao  # asset-inject:bg
    # CG: CG17《官府封条》：窖口封窖取证，封条浆糊还湿，封条下压着一坛没起的酒（铁掌柜、赵钧）
    "酒窖里只剩一盏油灯，火苗贴着灯芯矮下去半寸。"
    $ vn3_focus("huojun", "angry")  # asset-inject:focus
    huojun "沈锋，坐过来。"
    "霍山把半壶酒从木架底层搬出来，掸了掸壶身上的浮灰。"
    "壶是粗陶的，壶嘴缺了个小口，塞子换成了一截卷起的麻纸。"
    "他把壶墩在两人之间的土台上，壶嘴对着窖门。"
    $ vn3_focus("huojun", "sad")  # asset-inject:focus
    huojun "十年前你埋的东西，我没动过。"
    "沈锋从阴影里走出来，斗笠还挂在背后，右手拎着一只空碗。"
    $ vn3_focus("shenfeng", "angry")  # asset-inject:focus
    shenfeng "就半壶。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "半壶够。"
    "霍山拔掉麻纸塞，先给自己倒了小半碗，酒线细，落在碗底没有声音。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "先说规矩。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "天亮前，要么交真相，要么交人头。"
    "他解下重刀，横搁在膝上，刀尖冲着自己胸口。"
    "刀鞘上还留着过所朔州关的红戳，戳印褪成了暗色。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "刀在这，话也在这，你自己挑。"
    "沈锋没接话，把碗放在土台上，袖口擦了擦碗沿。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "老位子坐了十年，就是这个规矩。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长的规矩。"
    "沈锋倒酒，壶把转向自己，壶嘴依旧对着窖门。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯。"
    "酒满到七分，他不再提壶，把手搭在膝上等霍山喝。"
    "霍山一口喝干，碗墩回台上，指头在土台边敲了两下，停住。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你每年霜降后第三日坐西角，我数过三年。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "三年前你还没进门。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我在门外数。"
    "油灯又矮了一截，窖壁上的酒坛影子拉长，压到两人脚边。"
    "霍山拇指按住领口的旧铜扣，扣面磨得发亮。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "这扣子是他留给我的，最后一面他背着这壶酒出门。"
    "沈锋的眼落在铜扣上，停了一息，又移回壶嘴缺口。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "壶是他填的酒。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我知道。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "所以酒摆中间，话也摆中间。"
    "沈锋把自己的腰刀从腰间解下，搁在土台靠外一侧，刀尖朝内。"
    "两把刀一横一搁，中间隔着一壶酒。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你守了十年，我找了十年。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "现在换一样东西，天亮前说给我听。"
    "沈锋拿袖口擦了擦腰间空出来的位置，那里磨出一块浅色。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "天亮还早。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "早也得把火折子备下。"
    "霍山从怀里摸出火折子，放在膝上刀鞘旁边，手指头能碰到的地方。"
    "沈锋看了火折子一眼，没问用途，只把空葫芦擦了一遍，收进怀里。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "灯灭了有它。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "灯灭了有它，人没了呢。"
    "沈锋没答，提壶给他续了小半碗，酒线照旧压得极细。"
    "霍山接过碗没喝，把碗转了半圈，碗沿的豁口对准自己。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "卯时到点，窖门开一次。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "要么你开口，要么我动手，说定了。"
    "沈锋点头，把壶嘴的缺口用麻纸重新塞上。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "说定了。"
    "霍山起身，拎着横在膝上的重刀走到窖门口，在门槛内侧坐下。"
    "重刀重新横上膝头，火折子挪到右手边，抵着门框的木根。"
    "他背对酒窖，金眼对着窖缝里透进来的一线夜色，左耳朝外扫了扫。"
    "窖里灯又矮一寸，沈锋坐在土台边没动，壶摆在两人中间的位置。"
    "门框上有一道旧刻痕，霍山的尾搭在刻痕上，一下一下扫着地上的灰。"
    "窖门口的夜色一线一线压窄，火折子的纸帽在门框根下泛着暗黄。"
    "霍山的重刀横在膝上，刀尖朝着自己胸口，两只手掌交叠按在刀背。"
    "窖缝里透进来的风扫过刀身，铁面浮起一层薄薄的凉气。"
    "他左耳朝外转了半圈，右耳朝里，两头都听着。"
    "门框旧刻痕上落了他尾巴尖扫下来的灰，堆出小小一道棱。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "卯时前别挪壶。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "挪了我就当你开口了。"
    "窖里没应声，只有麻纸塞壶嘴的窸窣一下。"
    "沈锋坐在土台边，把那半壶酒往两人中间又推了一掌宽。"
    "壶身上一道旧漆裂，裂口对着霍山那头。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "酒没开。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "开了才算数。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "算什么数。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "你兄长的账。"
    "霍山拇指抵着领口铜扣，指腹在扣面上压了压，松开又压住。"
    "铜扣磨得发亮，扣脚上一点绿锈没擦。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "这扣子他戴了十年。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我数过，十年。"
    "沈锋的袖口在空葫芦上擦了一下，又一下，擦得很匀。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "壶在这。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "话也在。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "你挑先后。"
    "霍山笑了一声，笑声在窖壁上弹了弹，短得很。"
    "笑完他咳了半声，咽了一下，压回去了。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我先问。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "霜降那晚，你在西角坐到几时。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "亥时。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "亥时几刻走的。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "三刻。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "三刻之后呢。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "走了。"
    "霍山的尾巴停在刻痕上，不扫了。"
    "火折子的纸帽矮下去一截，他伸手把它捻亮半分，指腹的爪尖抵着门框木根。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "走的哪条道。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "长街。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "过没过外柜。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "过了。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "过的时候，外柜的灯亮没亮。"
    "沈锋把葫芦放下，两只手掌摊在膝上，看了看，再收拢。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "亮着。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "柜台后头有人影，背对门。"
    "霍山的金眼眯了一线，眉骨的刀疤在灯下绷平。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "背对门。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "几点的人，背对门。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "我没停步。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "看见什么，就是什么。"
    "霍山的重刀在膝上抬起半寸，又放平，刀背底下压出一声闷响。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "半壶酒。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你搬来的时候，我就想问。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "这壶，是你兄长那年存在柜上的，还是你后来自己添的。"
    "沈锋没立刻答，把麻纸的塞口捏开一角，凑到鼻端闻了闻，再塞回去。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "柜上的。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "封纸是他的手笔。"
    "霍山伸长脖子朝壶封看了一眼，隔着一窖的暗，只看得见封纸的毛边。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "他封酒有个讲究。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "压角要压三折，头一折朝东。"
    "沈锋用爪尖把麻纸揭开半指，露出底下封纸的一角。"
    "封纸压了三折，头一折的折痕斜斜指向东边。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "朝东。"
    "霍山的拇指在铜扣上停住，按下去，没松。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "是他封的。"
    "窖里静了一阵，火折子的纸帽烧掉一小截，灰落在门框根。"
    "霍山把刀从膝上取下来，靠在门框内侧，刀尖仍然朝着自己。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "壶别动。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长的酒，天亮再开。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "天亮再开。"
    "沈锋把壶往自己这边收回半掌，壶嘴的缺口对准自己胸口。"
    "霍山重新坐正，重刀横回膝上，火折子挪回右手边。"
    "他的左耳朝窖里转了半圈，尾巴搭回刻痕，一下，一下，扫着地上新落的灰。"
    "火折子的纸帽又矮了一截，霍山用两指掐灭，掐口搁在门框内侧的砖棱上。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "窖里几坛是你自己埋的。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "三坛。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "东墙根两坛，脚边一坛。"
    "霍山的爪垫贴着脚边的坛肩，顺泥封摸了一圈，停在封口的麻绳结上。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "这结打的手法，北边驿站教的。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "过朔州关那年，押酒的官差打的。"
    "霍山把麻绳结又捻了半圈，松开手，掌心摊开看了看，收拢。"
    "窖外头传来第一声梆子，亥正，闷闷的，隔着土层只剩个点。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "更夫到街口了。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "梆子响三下他歇脚，去一壶春外柜换灯笼油。"
    "梆子第二声、第三声过去，之后街面静了。"
    "静了没多久，长街上起了一行马蹄，由南往北，蹄铁磕在石板上，一声压着一声。"
    "霍山没缺的左耳朝门口扫过去，尾巴从刻痕上抬起来，停在半空。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "几匹。"
    "沈锋没答，缺爪的右手按在坛盖上，数着。"
    "蹄声过了窖口，往北去，一声一声稀下来，散在长街尽头。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "四匹。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "四匹。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "蹄铁是新钉的，声音硬。"
    "霍山把重刀从膝上提了半寸，又放平，刀尖仍旧对着自己胸口。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "骑手压着马走，不赶夜路。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "北门外三里是岔口，岔口往东是黑水陂。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你数过几次。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "去年霜降后第三日，也有一行，三匹。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "往同一个方向。"
    "霍山的金眼在暗里转过来，落在沈锋的脸前，停了两个呼吸。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长走的那年，霜降后第几日。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "第三日。"
    "窖里没了声，只有霍山的尾巴落回地上，扫了一下灰。"
    "他把领口的铜扣捏在拇指和食指之间，铜扣边上有一道旧刻，刻口发黑。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "这扣我兄长戴了十年。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "他从不离身。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "离身那次，人在青隘。"
    "沈锋拿袖口擦了一下酒葫芦的腰，擦完，葫芦放回原位，没挪。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "铜扣是在哪家柜上过的。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "一壶春外柜，死当。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "当票上没有名字，只有一个戳。"
    "沈锋的耳朵动了一下。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "什么戳。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "看明早的当票就知道了。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "票在城北，今晚不去。"
    "他把铜扣按回领口，指节在扣面上压了一下。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "人多了，票就没了。"
    "窖外又起了一阵风，卷着长街的土腥味从门缝渗进来，火折子剩下的纸帽动了一下。"
    "沈锋把火折子往砖棱里推了半寸，压稳。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "天亮前还有两班更。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "两班更，够我把刀擦一遍。"
    "霍山从斗篷里摸出一块油布，摊在膝上，把重刀横过去，布角先折左边。"
    "沈锋的壶嘴缺口对着门，壶把转向自己，他没提壶。"
    "马蹄的尾音已经没了，长街尽头只剩梆子隔了很远的一声。"
    "霍山的爪垫顺着刀背推过去，油布吃住刀身的凉，一下，一下。"
    "霍山擦到刀尖，把油布翻了个面，折出干净的一角再往下走。"
    "刀身映着火折子那点光，黑纹里照出一线窄亮。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "沈锋，你这窖里多少坛。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "数得清的，不算。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长以前也这么说。"
    "沈锋拿袖口擦了一下酒葫芦，擦完放回桌角，没开盖。"
    "霍山的爪垫停在刀脊中段，按住，指头一根一根松开。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "朔州关入册的时候，这刀称过，九斤三两。"
    "他把刀翻过来，刀尖朝自己胸口，横在油布上。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "册子上写九斤，是关吏嫌麻烦。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你就不问问，我为啥带刀过你这条街。"
    $ vn3_focus("shenfeng", "confident")  # asset-inject:focus
    shenfeng "你到天亮自然会讲。"
    "霍山笑了，笑完咳了一声，肩膀跟着晃了一下。"
    "他把油布的四角折起来，包住刀，压到桌下砖地上，掌垫拍平。"
    "窖门缝里透进后院的灯影，一条线，落在桌腿上。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你这里的灯，还挂得这么低。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "低，风推不进来。"
    "沈锋把壶提起来，往霍山那只空碗倒了一层，不劝，壶放下。"
    "霍山端碗，先闻，再喝，喝完碗底墩在桌上，指头敲两下停住。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "酒没换。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "十年没换。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "十年前那只碗，也是这只。"
    "沈锋没答，把斗笠往前推了半寸，压住桌角。"
    "霍山的爪摸到领口铜扣，隔着布按了一下，收手。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "过所上还差一道印。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "哪一道。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "一壶春外柜那道，你柜上的人手一抖，我兄长那年就多了一个名字。"
    "沈锋的爪搭在壶把上，没提，壶嘴还是对着门。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "外柜的账，我看过三年。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "看出来了。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "那你还坐这儿喝酒。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "酒在窖里，账在柜上，两件事。"
    "霍山把碗推过去，碗沿对着沈锋那只空碗。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "我不喝。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "陪我一碗，明早的事好开口。"
    "沈锋提起壶，给自己那只碗倒到七分，碗底不墩，搁在原位。"
    "霍山端起自己那只，往沈锋的碗沿碰了一下，没出声。"
    "两个碗底都回了桌面，碗里的酒面各晃了一层。"
    "火折子的纸帽又动了一下，砖缝里渗进来一缕后院烧水的烟味。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "天亮第一班更，外柜开门。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "第二班更，长街东头会过一辆骡车。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "骡车上拉什么。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "两只空箱，箱子底夹层有账页。"
    "霍山摊开掌心看了看，收拢，握拳。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "拉车的是谁。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "拉车的人，我不认得。"
    "沈锋把碗端起，喝了一口，放下。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "骡车过卡，谁接。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "接箱的人袖口有黑线，你柜上见过这样的袖口。"
    "沈锋的爪停了一下，放到桌下，摸到包刀的油布一角。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "铁掌柜上个月换了新伙计。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "那就是了。"
    "窖里静了一阵，后院梆子敲过头更，声音隔着土墙闷下来。"
    "霍山把铜扣从领口摘下来，放在两个碗中间，扣面朝上。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "旧铜扣，我兄长留下的。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "天亮前，押在你这儿。"
    "沈锋看了铜扣一眼，没伸手，把火折子从砖棱里抽出来，往铜扣旁边挪了半寸。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "押字太重。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "那你说个轻的。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "先搁着，人回来再取。"
    "霍山笑了一声，这回没咳。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "行，先搁着。"
    "他把碗最后喝干，碗底朝下扣在桌上，起身，把黑斗篷的领口拢上。"
    "缺角的左耳转了一下，对着窖门的方向听了一阵。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "后门外头，有人踩过夜露。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "不是露，是后院泼的水。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "泼水的人脚跟不沾地。"
    "沈锋把壶嘴又转了半分，还是对着门，壶把收向自己。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "伙计走夜路，习惯踮脚。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "踮脚的伙计，端的碗稳不稳。"
    "沈锋没答，拿袖口把空葫芦擦了一遍，塞回腰间。"
    "霍山弯腰把油布包从桌下提出来，掂了掂，又放回去。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "刀先押在你这儿。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "我说了，押字太重。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "那也先搁着，人回来再取。"
    "火折子的纸帽烧短了一截，光在铜扣上晃出一圈细边。"
    "沈锋伸出爪，把铜扣往火折子这边推了半寸，指头没碰到扣面。"
    "砖缝里的烟味淡了，后院的灯影从桌腿挪到了砖地。"
    "霍山坐回凳上，两只爪摊在桌面，掌垫朝上。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "还有两班更，够你问三个问题。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "我一个都不问。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "那我先讲一个。"
    "霍山的爪收拢，握住桌沿。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "十年前霜降后第三日，你也在这个位子上。"
    "沈锋把斗笠摘下来，搁在桌角，笠沿压着壶把。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯，老位子。"
    "霍山盯着那个空碗，碗底还是扣着的。"
    "他把碗翻回来，推到沈锋面前，碗沿对着壶嘴缺口。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "再倒一碗，听完再喝。"
    "沈锋提壶，倒到七分，壶放下，壶嘴对着门。"
    "火折子的光矮下去半分，铜扣在砖桌上投出一点圆影。"
    "霍山的左耳缺角那边转了一下，对着窖门。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "远处梆子响了，二更过半。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "你讲，我听。"
    "霍山把爪从桌沿收回来，按在领口空了的那颗扣位上。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "十年前那晚，我兄长也是从你后门进的。"
    "沈锋的爪停在壶把上，没动。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "他进来的时候，肩上的箱子是满的。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "出去的时候，箱子空了，人也换了名。"
    "窖门缝的灯影晃了一下，后院有人走过去，脚步声两步就停了。"
    "霍山的右爪按在油布包上，指头一根一根压平。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "脚步停在后门。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "别动，听。"
    "门外的脚步又挪了半步，停在门缝正对的位置。"
    "沈锋把火折子往砖棱里推回去，光缩成一线。"
    "霍山的缺角左耳贴向门缝，金眼里那点光收住。"
    "门外的脚步退了一步，再退一步，然后沿着后巷走远了。"
    "沈锋把火折子抽出来，火光重新落在铜扣上。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "没跟进来。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "人是柜上的。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你怎么认得。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "左脚落地重，常年站柜台的人。"
    "霍山把爪从油布包上挪开，掌心朝上摊开看了看，又收拢。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "柜上的伙计，跟掌柜的是一个鼻孔出气。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "铁掌柜自己没露面。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "那更麻烦。"
    "窖里的灯苗矮下去，油快见底了。霍山把油布包又往怀里拢了半寸。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "铜扣给我看看。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "看可以，别离手。"
    "霍山解开油布一角，铜扣滚进沈锋掌心。扣面磨得发亮，背面錾着一个朔字，边角一道旧豁口。"
    "沈锋拇指先压在豁口上，翻过来，又翻回去。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "豁口是后磕的。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长死那晚，扣子就少了一角。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "朔字錾得深，官印的活。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "过所上也有这个字。"
    "沈锋把铜扣搁回油布上，拿起自己的腰刀，抽出半寸看刃口，再推回去。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "过所现在在哪。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "箱子里。空箱子。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "空箱子留着做什么。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "等过所回来填。"
    "霍山笑到一半转成咳，抬爪背压住嘴。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "柜上今晚要取东西。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "取什么。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "旧账。故纸房的柜子，第三排最底下那格，锁是新换的。"
    "霍山的指头在桌沿敲了两下，停住。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "新锁，旧格。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "记下了。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "那就守在那格锁跟前。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "守到什么时候。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "守到有人来开。"
    "沈锋把腰刀从桌上拿起来，系回腰侧，扣环咬合一声。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "灯灭了走。"
    "霍山吹熄油灯，窖里只剩砖缝漏进来的一线后院天光。"
    "两人在黑暗里坐了十来息，等眼睛习惯。"
    "霍山把重刀背回肩上，九斤的铁碰了一下砖壁，他伸手按住，没让它再响。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "走侧梯，别踩第三级。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "第三级怎么。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "响。"
    "两人贴着酒架往侧梯挪，霍山的尾巴扫过一只空坛，坛口磕了下架板。"
    "他停住，爪按在坛上，等了三息。"
    "后院没有动静。"
    "沈锋先上，霍山跟上，第三级那块木板两人都跨了过去。"
    "窖门推开一条缝，后院的天光落在两人脸上。"
    "后门那边，柜上的灯还亮着，灯影里有人坐着没动。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "坐着的那位，几点换班。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "不换。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "守通宵。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "看着门口。"
    "霍山把斗篷的领口拢高，铜扣扣上，拇指在扣面按了一下。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "那我从正面走。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "正面走，不喝他家的酒。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我自带。"
    "他拍了拍腰间的葫芦，从侧门进了大堂，脚步放成寻常客人的分量。"
    "沈锋留在门槛里，看着他的背影走向灯影，然后把门缝合回原位。"
    "柜上的灯影里，坐着的人抬起头。"
    "天光压到窖门口，赵钧把一卷封条摊在窖门木框上。"
    "封的是东墙根那口旧窖，窖门正对土台，坛位数得清。"
    $ vn3_focus("zhaojun", "angry")  # asset-inject:focus
    zhaojun "窖口封了。启封要两道押：捕衙一道，馆东一道，缺一不可。"
    "铁掌柜站在窖门另一侧，掌垫按在台账边角，看完封条又看赵钧。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "柜上认这一道押，坛里存的东西，柜上不先动。"
    "赵钧把浆糊刷过封条，纸角压平，落款先写自己的名，再推给铁掌柜画押。"
    "封条浆糊还湿，条下压着一坛没起的酒，泥封完好。"
    call vn10_cg_mount_cg17  # CG 挂载: cg17
    "霍山和沈锋被拦在窖门外半步，重刀与腰刀都没往窖门里送。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "封了窖，谁还进得来。"
    $ vn3_focus("zhaojun", "sad")  # asset-inject:focus
    zhaojun "官物在封里，门外的人，一个也不进。"
    "封条贴实，砖缝里的潮气漫上来，坛口泥封没再动过。"
    "大堂里灯芯烧到半截，角落酒客的碗底剩一层浑酒。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "掌柜的，添灯油。"
    "看门伙计应了一声，端着油罐往灯架走。"
    "霍山找了个背墙的位子坐下，重刀横放桌面，刀尖朝自己胸口。"
    "他解开自带葫芦的塞子，往碗里倒了小半碗，不喝，先闻。"
    fv_spk_002 "客官面生。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "路过。"
    fv_spk_002 "往北去还是往南去。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "等个人。"
    "角落酒客不再问，端碗转回身，尾巴搭在凳腿上不动了。"
    "沈锋从侧门绕回大堂，斗笠收在臂弯，坐回西角老位子。"
    "他拿袖口擦了一下酒葫芦，擦完搁在桌角，壶把转向自己。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷，还是老酒。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "不急。"
    "铁掌柜提壶过来，倒满，把空碗扣回去，退回柜台。"
    "霍山隔着三张桌子看他，金眼在灯影里没挪过。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "沈锋。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "霍山。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "十年了。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "十年整。"
    "霍山笑了一下，笑到一半咳了，抬爪抹了抹吻部。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你记这么清。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "账清。"
    "沈锋提壶，往对面空桌的方向偏了偏，没走过去。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长的事，你要查到几时。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "查到账平。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "平不了呢。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "那就一直记着。"
    "霍山拇指按了按领口铜扣，按完摊开掌看了一眼，收拢。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "铜扣还在。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "我知道。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你看过。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "看过戳记。"
    "霍山把碗墩在桌上，指头敲了两下，停住。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "今晚北边有人过境。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "几个人。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "马蹄算，六匹往上。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "走哪条道。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "黑水陂绕不过去，得穿长街。"
    "沈锋把斗笠往桌角推了半寸，压住。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "灯别熄。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "为什么。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "过境的认灯。"
    "霍山把葫芦塞好，别回腰间，手搭上刀柄没拔。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你守哪头。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "西角。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "那东头归我。"
    "街上传来第一拨马蹄，不急，蹄铁磕在石板上，一声一声。"
    "宋青从账房掀帘出来，抱着灯罩，站在柜台边没动。"
    $ vn3_focus("songqing", "angry")  # asset-inject:focus
    songqing "师父，后门拴好了。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "随他去。"
    $ vn3_focus("songqing", "sad")  # asset-inject:focus
    songqing "那位霍爷，是敌是友。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "先喝酒，再算账。"
    "霍山听见了，没回头，只把刀往怀里收了半寸。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "小子，眼睛不错。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "谢霍爷。"
    "苏三从故纸房出来，袖口沾着灰，手里捏着半页纸。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "戳记对上了，是外柜的出仓单。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "先收着。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "要念给你听吗。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "过境之后。"
    "苏三把纸折进袖子里，退到柜台后，帮着铁掌柜把灯罩卸下来擦。"
    "街上的马蹄多了，一行朝北，蹄声从街口一路排过去。"
    "霍山站起身，重刀拎在手里，没入鞘。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "东头。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "去吧。"
    "霍山从侧门出去，斗篷的下摆扫过门槛，脚步声很快没了。"
    "沈锋坐回西角，壶嘴对着门，提壶给自己倒了一碗，不喝，搁着。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，我守哪。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "看情况。"
    "赵钧从后巷的窗洞探进半个头，独眼在灯影里扫了一圈。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "六匹马，货压得沉。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "验过没有。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "没敢拦。人手不够。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "别拦，跟着。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "跟到哪。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "出城就回。"
    "赵钧缩回去，窗洞合上，巷子里脚步声往北去了。"
    "更夫的梆子在长街那头敲了头一响，亥正。"
    "街上马蹄一行朝北，蹄声散在长街尽头。"
    # 终章前唯一路由组：a 并肩守夜 → E1 守馆对饮，b 各守一端 → E2 分头出城，c 抱刀回腰 → E3 领错随衙。
    if wire_auto:
        $ flag_并肩守夜 = True
    else:
        menu:
            "并肩守夜":
                $ flag_并肩守夜 = True
                jump vn10_ch16_a
            "各自守一端":
                $ flag_各守一端 = True
                jump vn10_ch16_b
            "抱刀回腰，随衙补录":
                $ flag_抱刀回腰 = True
                jump vn10_ch16_c
    jump vn10_ch17

label vn10_ch16_a:
    $ flag_并肩守夜 = True
    "两人并肩守着这一夜，门户一左一右照应，桌上的壶搁在两人中间。"
    "沈锋靠在柜台这头，霍山守在那头，中间一张桌，两人能递上话。"
    "换班时两人对一眼，脚步都放得轻，谁也没先坐下。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "挨着守，比分开盯踏实。"
    "夜里风从门缝进来，两人各自把衣襟压紧，挨到天快亮。"
    jump vn10_ch17

label vn10_ch16_b:
    $ flag_各守一端 = True
    "两人各守一端，门与窗分开盯，谁也不挪谁的位子；夜里话少，刀声多。"
    "沈锋守正门，霍山盯后窗，两端隔着整个大堂，喊一声才听得见。"
    "谁也不往中间凑，目光各自钉在自己那片暗处。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "各盯一头，出了事各自应。"
    "一夜里两人压着声气说话，手一直没离开刀柄，直挨到天色发白。"
    jump vn10_ch17

label vn10_ch16_c:
    $ flag_抱刀回腰 = True
    "沈锋把腰刀抱回腰后，旧伤这条线当堂认下，天明随赵钧回衙补录供词。"
    "宋青按着刀站住，指节从刀柄慢慢松开；霍山留在馆里，堂面门户不撤。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你随衙走，馆里我看着；下文等传票。"
    "堂里留一盏没熄的灯，守夜的各自把门户看住，挨到天色发白。"
    jump vn10_ch17

# ---------- Ch17 ----------
label vn10_ch17:
    $ vn3_bgm("tension")
    scene bg vn10_da_tang_xi_jiao_san_zuo  # asset-inject:bg
    # CG: CG18《徒弟挡门》：成年弟子横身挡门，短刀按回鞘里（宋青、赵钧）
    if flag_后门钥匙:
        "后门钥匙在手，围馆时留得一条后路；撞门的人挡在前堂，退路从后巷走。"
    else:
        "后门上了闩，或只凭添酒留客，后路不通；围馆时只能守正门，两头挤在一堂。"
    if flag_并肩守夜:
        "昨夜并肩守下来，两人进门时还挨着走，中间那张桌照旧空着。"
    elif flag_各守一端:
        "昨夜各守一端，进门时两人各走各的，位子也没往中间让。"
    "黄昏的光从门缝进来，落在大堂中间那道砖缝上。"
    "宋青把最后一张条凳码到墙边，桌角压过的木纹还在他爪心里。"
    $ vn3_focus("songqing", "angry")  # asset-inject:focus
    songqing "师父，后院的水缸满了。"
    $ vn3_focus("shenfeng", "angry")  # asset-inject:focus
    shenfeng "嗯。"
    "沈锋把酒葫芦从腰间解下来，拿袖口一下一下擦。"
    "苏三坐回说书台下第一张桌，折扇在爪里开着，没摇。"
    $ vn3_focus("sujingyan", "angry")  # asset-inject:focus
    sujingyan "沈爷，今夜的话本，苏某一段也不想开。"
    $ vn3_focus("shenfeng", "sad")  # asset-inject:focus
    shenfeng "不开就不开。"
    "折扇在爪里合上了。"
    "赵钧站在柜台边，油布包搁在柜面上，绳结死扣。"
    $ vn3_focus("zhaojun", "angry")  # asset-inject:focus
    zhaojun "人都在。"
    "掌垫压在包角上，两息，才松开。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "我先说清楚，捕衙的东西，今晚不进这屋。"
    "霍山从柜台后直起身，爪上还沾着坛口的封泥。"
    $ vn3_focus("huojun", "angry")  # asset-inject:focus
    huojun "东西不进，人呢。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "人我留在外头巷口。"
    $ vn3_focus("huojun", "sad")  # asset-inject:focus
    huojun "巷口挡不住事。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "挡不住，也得挡。"
    "宋青横了一步到柜台前，尾巴竖成一根棍。"
    $ vn3_focus("songqing", "sad")  # asset-inject:focus
    songqing "师父，我留下。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "坐下。"
    "宋青坐下，短刀出半鞘，又自己按回去。"
    "看门伙计从堂外进来，掩上门，门轴上过油没响。"
    "他把油壶搁在门边，又看了一眼后门的方向。"
    "苏三数了一遍屋里的人，报数还是台上腔。"
    $ vn3_focus("sujingyan", "sad")  # asset-inject:focus
    sujingyan "沈爷一位，霍爷一位，徒弟一位，捕头一位，老客一位，门上一位，连苏某七个。"
    "角落那张桌，老周面前一碟咸豆，酒碗底还剩一口。"
    "他不抬头，筷子头在袖口上抹了一道。"
    fv_spk_002 "七个人，一桌坐不下。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "坐不下就不坐，各自归位。"
    "赵钧抬爪，指了指柜台里的账房门。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "账房留人，酒窖留人，门上留人。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "沈爷定，我落闩。"
    "沈锋把葫芦擦完，收进袖口，先给老客那只空碗提了壶。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "喝。"
    "老客低头喝，没接第二句。"
    "碗空了，沈锋才收壶，壶把转向自己，壶嘴对着门。"
    "霍山把抹布搭上柜台，走过来站定。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我守酒窖。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "那只虎，窖里的坛子我搬了一半。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "搬了就搬了，窖里冷。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你留堂里。"
    "宋青的耳朵压下去半寸，没再开口。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "那苏某呢。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "你会算。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "会算的不算账，算人心。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "算人心，留堂里。"
    "苏三折扇又开又合，尾尖在凳沿拍了一下。"
    "赵钧把油布包拢进怀里，绳结又勒了一道。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "都定了，走谁留谁还差一道题。"
    "他坐下，膝盖响一声。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "沈爷，人来了，守门的。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "卷子的事，交不交。"
    "大堂静下来，砖缝上的光暗了半截。"
    "宋青的手按在刀柄上，尾巴扫过凳腿。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "交。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "交了，留下的理由就少一条。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "老位子，本来就是留给等人的。"
    "沈锋把斗笠往前推半寸，压住桌角。"
    "看门伙计看了赵钧一眼，退回门框边站定。"
    "赵钧起身，走到后门，落三道闩，最后一道反扣。"
    "落完，他退回门框里，摸了一下腰牌。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "门落了。"
    "宋青把短刀按回鞘里，从衣襟里摸出木牌，绳绕了两道又塞回去。"
    "老客把碟底最后一颗咸豆捻起来，碟没朝天。"
    fv_spk_002 "捕头，这道题，我十年前听过一回。"
    "赵钧没答，掌垫压在腰牌上，两息，松开。"
    "油灯的火苗矮下去半寸，大堂里只剩碗底那一点湿痕。"
    "沈锋提壶，给宋青那只碗倒满，自己那只空着。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "留堂里的，把条凳搬回来。"
    "宋青起身，把码到墙边的条凳一张张搬回原位。"
    "凳脚落地的声音，一声比一声轻。"
    "赵钧把油布包搁上柜台角，看着门。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "等人来齐，再说这道题。"
    "门闩在扣里，没响。"
    "看门伙计走到后门，把门拉开半扇，又掩上。"
    fv_spk_001 "落闩。"
    "三道闩接连推进扣里，闩尾缠的麻绳被压在底下，没出响动。"
    "最后一道落完，他退回门框边，站定，耳贴后。"
    "赵钧把柜台角的油布包挪到身后半尺，膝盖响了一声，坐下。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "堂里还剩几桌。"
    "看门伙计扫一圈，报数。"
    fv_spk_001 "四桌。老客一桌，散客三桌。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "散客先出，走后门，一个一个走。"
    fv_spk_001 "记谁走了。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "我记。报一个，我写一个。"
    "赵钧从怀里摸出一页折好的纸，蘸了碗底残酒，笔是炭条。"
    "沈锋把壶嘴转回对着门，壶把朝自己，提起来又放下。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "子夜前走完。走不完的，留堂听审。"
    "看门伙计望一眼说书台。台上半边亮着，另半边的灯早灭了。"
    fv_spk_001 "有人问后门开不开。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "开。问第二次的，留下来。"
    "角落那张桌，老客把咸豆碟往桌心推了半寸，没动筷子。"
    fv_spk_002 "沈锋，散客里有一桌，坐了没喝。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯。"
    fv_spk_002 "杯子是满的，从进门到现在。"
    "沈锋拿袖口擦了一下酒葫芦，一下，又一下。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "徒弟。"
    "宋青从柜台后转出来，尾巴竖成一根棍。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "不喝的那桌，看几口。看碗，不看脸。"
    "宋青抱起一摞空碗，慢慢往那三桌收桌。"
    "收完，他退回柜台边，压低声。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，两桌在喝酒。一桌，碗底是干的，没人动过。"
    "沈锋提壶，给老客那只碗添了半碗，没劝。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "老客，你那桌靠后门。一会儿门开，你最后一个动。"
    "老客筷子头在袖口上抹了一下。"
    fv_spk_002 "我十年没挪过座，今晚也不挪。"
    "赵钧的炭条在纸上顿住，抬头看门框边。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "门闩的麻绳，谁缠的。"
    fv_spk_001 "我。防响。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "好。子夜之前，绳不解，闩不落第二回。"
    "看门伙计解下闩尾麻绳一截，绕在近旁那张桌腿上，打了个死结。"
    "说书台上那半边灯，火苗又矮了半寸。"
    "宋青把收来的碗摞好，一只一只数过，十二只。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，干碗那桌，两个人。进门时没看柜台。"
    "沈锋的斗笠往前推了半寸，压住桌角。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "记我账上。等他们先开口。"
    "赵钧在纸上写下第一行，笔压得重，纸背透出痕。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "干碗那桌，二人，未饮。"
    "他折好纸，勒了一道，抬头看油灯。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "子夜，还有两刻。"
    "门外巷子里，有脚步过去了，又回来，停在门板外一步远的地方。"
    "看门伙计贴着门框，没动，耳转了半圈。"
    fv_spk_001 "沈爷。一个。"
    "沈锋把壶放平，壶嘴仍对着门。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "让他站。站到子夜。"
    "门板外那脚步，再没挪过。"
    "台上半边灯的火苗，矮到只剩一粒豆大。"
    "老客捻起一颗咸豆，没吃，搁回碟沿。"
    "赵钧掌垫压着腰牌，没松开。"
    "宋青站在柜台后，短刀出半鞘，又自己按了回去。"
    "门外的脚步声，一下，一下，隔着门板数得清。"
    "看门伙计扯紧桌上那截麻绳，退回门框边站定。"
    "油灯的火苗停在那里，没灭，也没亮起来。"
    "沈锋起身，把腰刀从桌上拿起来，刀尖朝内，挂回腰侧。"
    "他走三步，停在柜台与说书台之间的空当上。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "宋青。"
    "宋青从柜台后钻出来，尾巴先出来，人才站定。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "你守门边。刀不出鞘。"
    "宋青握住腰侧短刀的刀柄，指节压得发白，尾巴竖成一根棍。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "门外那个，站多久？"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "站到我说话为止。"
    "宋青退到门洞边上，横身贴着墙，短刀握在手里，没出鞘。"
    "看门伙计挪到后门跟前，手搭在闩上，没落，也没抬。"
    fv_spk_001 "沈爷。后门，我守。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯。"
    "看门伙计落第一道门闩，退半步，耳贴门缝听了两息。"
    "苏三还站在说书台下，折扇合着，攥在爪里。"
    "他抬眼看台上那半边亮，又看了一眼门洞边的宋青。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "沈爷，苏某这台面，还开不开。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "开一半。灯留半边。"
    "苏三把折扇插回腰后，伸手把说书台上的醒木往里挪了半掌。"
    "他掌心在台沿按了一下，指腹蹭过一道旧刻痕。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "半边亮，也好。"
    "他说完没下台，就站在台角阴影里，尾巴尖搭在台沿不动。"
    "角落那张桌，老客把咸豆碟往自己怀里收了半寸。"
    "他拿筷子头在袖口上抹了两下，碟里挑一颗豆，慢慢嚼。"
    fv_spk_002 "沈锋。门外那个，一个人。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "你认得脚步。"
    "老客嚼完那颗豆，低头捻起下一颗，没接第二句。"
    "沈锋回到自己的老位子，坐了，把酒葫芦从腰上解下来。"
    "他拿袖口蹭着葫芦来回擦，手上蹭到发涩，这才停住。"
    "桌角油灯的火苗直着，照见他半边肩。"
    "赵钧坐在对面，掌垫还压着腰牌，这回松开了。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "沈爷，我那包东西，今晚不动。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "不动。搁你怀里。"
    "赵钧把油布包往怀里拢了拢，绳结又扣紧一圈。"
    "他坐下时膝盖响了一声，手撑着桌沿，没再挪。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "门外那位，站到子夜，腿会麻。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "麻了他自己会挪。"
    "宋青在门洞边接了话，声音压得低。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，他要是一直站，站到天亮呢。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "那他就站到天亮。"
    "宋青把短刀换到左手，又换回右手，尾巴扫了一下门框。"
    "看门伙计在后门边落了第二道闩，手上没停，耳一直贴着门缝。"
    fv_spk_001 "徒弟。后头巷子，空的。"
    "宋青嗯了一声，人没回头，眼睛还盯着前门门板。"
    "柜台后头，沈锋伸手把账台上的灯芯拨了半分。"
    "火苗稳了，照出台面一道旧酒渍，他指腹压了压，收回。"
    "门外那脚步，在子夜前，一下都没少。"
    "苏三从台角阴影里开口，扇子还在腰后，没抽出来。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "沈爷，子夜之前，这堂里的话，苏某替你数着。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "数着就行。别接。"
    "老客把碟里最后一颗豆搁在碟沿，端起酒碗，喝了一口。"
    "碗沿擦着桌面搁下，堂里就这一声响。"
    "沈锋把擦好的葫芦搁在桌角，葫芦口朝里，葫芦底对着门。"
    "宋青握短刀的手，指缝里渗出一点汗，在刀柄上亮了一下。"
    "台上半边灯亮着，柜台后一盏，门洞边一盏，三处火苗都不高。"
    "看门伙计守在后门，手搭在闩上，贴住门框站着。"
    "宋青把短刀握紧在门边，没出鞘。"
    "后巷那头传来板车轱辘声，一声近过一声，停在门外半丈。"
    "车辕落地，木头磕在石板上，闷闷一下。"
    fv_spk_001 "来车一辆，人三个，巷口还站着一个。"
    "看门伙计报完，手没离闩，人退回门框边。"
    "门被敲了三下，不轻不重，指节敲的。"
    "看门伙计拉开半扇门，又掩上一半，人堵在缝里。"
    thug "铁掌柜的货，落在这堂里了。"
    fv_spk_001 "货没落这儿。"
    thug "落没落，我们自己进去看。"
    "看门伙计不回话，肩膀往门缝一抵，把那半扇又关回去。"
    "闩在里头落了第一道。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "门别开。人我记下了。"
    "赵钧从门边挪到堂中，膝弯响了一声，掌垫压在刀柄上，两息才松开。"
    "他摸出腰牌，在灯下翻了一面，又揣回怀里。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "沈爷，外头那车，装的是空坛。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "空坛也堵门。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "堵门是官差的活。你的活是坐着。"
    "沈锋没应声，提起壶，给自己碗边续了半碗，壶把转回自己这侧，壶嘴照旧对着门。"
    "宋青横身挡到柜台前，尾巴绷直，短刀又出了半鞘。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，人要闯，我先挡。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "挡什么。门闩比你快。"
    "宋青把刀按回鞘里，人没退，半侧着身子站定。"
    call vn10_cg_mount_cg18  # CG 挂载: cg18
    "角落那张桌上，老客用筷子头蘸了酒，在桌面上画了一道，又画一道。"
    "两道痕斜着交在桌角，画完他没抹。"
    fv_spk_002 "捕头，巷口那个，站的位置不对。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "哪儿不对。"
    fv_spk_002 "不冲门，冲后门。"
    "赵钧的掌垫又落回刀柄，这回压了三息。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "门上那位，听见了。"
    "后门边没回声，油壶搁在脚边，闩上第二道落下去，木头咬得很实。"
    "苏三把折扇从腰后抽出来，没开，攥在爪里。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "沈爷，台上这盏灯，要不要苏某上去看着。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "灯不劳你。你数你的话。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "话还有半炷香数完。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "数完就下台。别添。"
    "门外的板车又动了，轱辘压着石板，从正门磨到巷子拐角，停在后巷口。"
    "看门伙计凑到门缝，看了两息，退回来。"
    fv_spk_001 "车停后巷。人下车了，两个，往这边走。"
    "赵钧把油布包往怀里拢了拢，绳结死扣又勒了一把。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "官物在这儿，谁进这条线，我记谁一笔。"
    "沈锋把桌上那半碗酒端起来，喝了，碗底磕回桌面。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "记你的。坛子我来数。"
    "宋青从衣襟里摸出木牌，绳绕了两道攥在爪心，人又往柜台前挪了半步。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，坛在酒窖，我下去守着。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "守着可以。刀别离手，门别落死。"
    "宋青应了一声，往酒窖口走，脚步踩得很轻，尾巴还是直的。"
    "后巷方向，脚步声近了，两副，踩得不齐。"
    "后门被拍了两下，掌拍的，比前门重。"
    thug "开闩。验个货就走。"
    "看门伙计提起脚边油壶塞进怀里，另一只手搭上第三道闩。"
    fv_spk_001 "这儿没有货。"
    thug "没有就开门看看。"
    "门板后没声了，掌拍停了。"
    "半息之后，闩头那边传来撬的东西，铁尖顶住木头，一点一点吃进去。"
    "看门伙计把闩麻绳解下来一截，缠在自己这边的桌腿上，缠了两道，打了个死结。"
    "沈锋的斗笠往前推了半寸，帽檐压到桌角，人还坐着，腰刀在桌上，刀尖朝内。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "捕头，撬门这个，算官物线内吗。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "算。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "那我坐着。"
    "赵钧起身，膝盖响了一声，锁链在腕上绕紧，往酒窖口走了两步，又停住。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "徒弟下去守坛，我这儿守门。"
    "酒窖口那扇小门开了，宋青下去一半，又探出头来。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，下面灯还剩一盏。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "一盏够。别点第二盏。"
    "宋青缩回去，窖口小门合上，木销落进销孔。"
    "后门那头，铁尖把木头吃出一道白茬，木屑落在看门伙计脚边。"
    "他把耳朵贴上门板，听了两息。"
    fv_spk_001 "两个人。一个撬，一个扶梯子。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "梯子有几口。"
    fv_spk_001 "一口。长的。"
    "赵钧摸了腰牌，这回捏在爪里没揣回去。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "沈爷，人要翻墙，我出手。你那把刀，别碰。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "碰不碰，看先动手的是谁。"
    "沈锋提壶，给角落那桌续了一碗，酒线拉得不长不短，一滴没洒在桌面上。"
    "老客端碗，用筷子头把桌上那两道酒痕抹了，抹完低头捻豆。"
    fv_spk_002 "捕头，翻墙进来的，一般不走门。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "所以门闩留着，墙我去看。"
    "赵钧拎着锁链出后巷口那侧，掌垫压了压肩上的旧箭伤，人出了堂门。"
    "堂里剩三盏灯，火苗都压得低。"
    "苏三把折扇在爪里合紧，扇骨的茬口对着灯，映出一线白。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "沈爷，还有小半炷香。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "香烧完，人还没翻进来，就都散了。"
    "后巷方向传来一声闷响，木头断口的声音，不是门，是墙头那排瓦。"
    "看门伙计落到底第三道闩，退回门框边站定。"
    "沈锋把腰刀往桌里推了一寸，刀尖还是朝内，壶嘴还是对着门。"
    "酒窖小门里，宋青把窖口的木销又按了一道。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，下面稳。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "稳就别出声。"
    "墙头那排瓦又响了一下，接着是半截瓦落地，碎在巷子里。"
    "堂里没人说话，老客把碟子转了半圈，豆照旧数得清。"
    "沈锋端起葫芦，用袖口又擦了一遍，擦完搁回桌角，葫芦口朝里。"
    "后巷那头，锁链哗啦响了一声，很重，随即断了。"
    "断的不是链，是翻墙那人落在瓦堆上的动静，接着就没了声。"
    "沈锋的耳朵先动了一下，头没抬。"
    "翻墙那人顺着瓦堆滑到巷底，落地一声闷响，然后没了动静。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，跳下去了。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "数你的人，别数瓦。"
    "看门伙计贴到后门边，一只爪按在门闩上，没拉开。"
    fv_spk_001 "后巷有脚步，一个人，往黑水陂去了。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "去就去。"
    "看门伙计退回门框边，把麻绳从闩尾解下来一截，缠在桌腿上。"
    "宋青从窖口爬上来，木销攥在爪里，绳子在手腕上绕了两道。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，那人踩的瓦是第三排，从东头起算。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "记下就行。"
    "宋青把木销塞回衣襟，绳头压平，短刀在腰侧晃了一下。"
    "角落那张桌，老客蘸了酒，在桌面上画了半道痕，又用袖口抹了。"
    fv_spk_002 "往水路跑的，穿蓑衣。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "记下了。"
    fv_spk_002 "捕头的人昨夜在陂口守到三更，没守着。"
    "老客说完低头捻豆，不再接第二句。"
    "沈锋提壶给自己倒了半碗，碗底压着桌上一枚铜钱，钱是白的。"
    "门口传来三下敲击，不急，间隔一样。"
    "看门伙计拉开半扇门，又掩上半扇，只露一条缝。"
    fv_spk_001 "捕头。"
    "赵钧侧身进来，油布包抱在怀里，绳结是死扣，肩上落着巷子里的灰。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "沈爷。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "坐。"
    "赵钧坐下时膝盖响了一声，把油布包搁在桌上，没解绳。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "墙头那人，我的人看清了半边。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "半边就够了。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "蓑衣底下是短打，脚上没鞋。"
    "宋青的尾巴竖起来，又自己压下去，耳朵还是支着。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "没鞋？"
    $ vn3_focus("zhaojun", "confident")  # asset-inject:focus
    zhaojun "到了地方你自然看得见。"
    "赵钧的掌垫压在刀柄上，两息，松开，改摸腰牌。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "官物，今晚借你这堂里一用。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "壶里还有。"
    "沈锋把壶推过去，壶把转向自己，壶嘴照旧对着门。"
    "赵钧倒了半碗，没喝，碗沿搁在油布包边上。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "卷子缺一页，归档前得补。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "补谁的。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "该搁的地方搁着，我今晚来不是为这个。"
    "沈锋的爪指在桌面上敲了一下，停住，改去擦空葫芦。"
    "袖口擦过葫芦三遍，擦完搁回桌角，葫芦口还是朝里。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "三更之后，陂口那条水路会有人过。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "几个。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "两个，一个接应。"
    "看门伙计在后门边把最后一道闩重新按了一遍，门轴没响。"
    fv_spk_001 "门外没人。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "人在水上，不在路上。"
    "宋青的爪又落到刀柄上，握紧，没出鞘。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，去陂口吗。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "吃你的饭。"
    "宋青收回爪，端起柜台上的烫酒壶，走得慢，一滴没洒。"
    "老客把咸豆碟朝赵钧那边推了半寸。"
    fv_spk_002 "捕头，十年前陂口的桥板换过一回。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "换的哪半边。"
    fv_spk_002 "靠东的半边，夜里踩上去是空的。"
    "老客答完低头捻豆，碟子里还剩小半。"
    "赵钧的爪在油布包的绳结上按了按，死扣没动。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "沈爷，借你的窖放到天亮。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "东西呢。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "官物，人在上头看着。"
    "沈锋朝酒窖小门抬了一下下巴，宋青下去把木销又按了一道。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "下面稳。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "知道了。"
    "赵钧解油布包的死扣，解到一半停住，抬头看了一眼门的方向。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "锁链响过之后，巷里还少了一个人。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "看门的说了，往陂口。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "不是同一个。"
    "堂里的灯芯结了个花，看门伙计过去剔了，光稳下来。"
    "沈锋把桌上那枚白铜钱拈起来，翻了一面，压回壶底下。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "两个，谁先到。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "踩瓦的先到，落水的后到。"
    "宋青从窖口探出半个头，耳朵支着。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，下面那坛去年的，动不动。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "不动。"
    "宋青缩回去了，木销落回槽里，一声轻响。"
    "老客伏在桌上换了个姿势，鼾声换了调，豆碟还留在桌角。"
    "赵钧把解到一半的绳结重新扣回死扣，油布包没开。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "卷子的事，天亮再说。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "天亮我在。"
    "看门伙计拉开半扇门，探头瞄了眼巷子，又掩上。"
    fv_spk_001 "巷里空的。"
    "沈锋端起碗，把半碗酒喝了，碗底朝天搁下，压住那枚白铜钱。"
    "壶里晃了一下，他提壶，给赵钧那只没动的碗续上了。"
    "壶嘴照旧对着门。"
    jump vn10_ch18

# ---------- Ch18 ----------
label vn10_ch18:
    $ vn3_bgm("emotional")
    scene bg vn10_da_tang_xi_jiao_san_zuo  # asset-inject:bg
    # CG: CG19《旧伤》：按住旧伤，疤从肩到肋，不按仇只按活人的案（沈锋、霍山）
    "霍山进门，没缺的那只耳朵先朝柜台扫了一圈。"
    call vn10_cg_mount_cg19  # CG 挂载: cg19
    "他把九斤重刀解下来，横放在桌面上，刀尖对着自己胸口。"
    "沈锋坐在西角老位子，袖口擦着酒葫芦，没抬头。"
    $ vn3_focus("shenfeng", "angry")  # asset-inject:focus
    shenfeng "坐。"
    $ vn3_focus("huojun", "sad")  # asset-inject:focus
    huojun "沈锋，我兄长的案子，我查到青隘了。"
    "沈锋把葫芦放下，提壶给对面倒了半碗，壶嘴照旧对着门。"
    $ vn3_focus("shenfeng", "sad")  # asset-inject:focus
    shenfeng "先喝。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我不喝闷酒。"
    "霍山的拇指按上领口那枚旧铜扣，按了一下，又按一下。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "十年前霜降后第三日，我兄长死在黑水陂。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你那年在哪儿。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "青隘。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "有人看见你出城。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯。"
    "霍山笑了一声，笑到一半咳住，咳完把碗墩在桌上。"
    "指头在碗沿敲了两下，停住。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你出城第三日，过所上有你的名字。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "过所也记着我回城。"
    "霍山金眼盯着他，眉骨那道刀疤动了动。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长死前留了半句话，托人捎给我。"
    "霍山的拇指把铜扣从领口里抠出来，捏在掌心。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "他说，旧部的事，托给……"
    "话停在半截，他摊开另一只手掌看了看，又收拢。"
    "沈锋擦葫芦的手停了，葫芦还捏在袖口里。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "托给谁。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我问你。"
    "酒馆里只剩灶下柴响，角落那只独眼酒客把碗挪了挪。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "霜降后第三日，你年年坐这个位子。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "坐了十年。"
    "霍山的手落在重刀柄上，刀身离桌面半寸，又放回去。"
    "铜扣从他指缝滑出去，磕在刀身上，滚落到地上。"
    "宋青端着烫酒壶从柜台边过来，脚步慢，一滴没洒。"
    "他弯腰去捡，短刀在腰侧晃了晃，先把铜扣拾进掌心。"
    "宋青的尾巴竖成一根棍，耳朵朝前。"
    $ vn3_focus("songqing", "angry")  # asset-inject:focus
    songqing "霍爷，扣子。"
    "霍山接过铜扣，按回领口里，指头压平了布面。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "多谢。"
    $ vn3_focus("songqing", "sad")  # asset-inject:focus
    songqing "师父，酒来烫好了。"
    "宋青把酒壶放在两人中间，没退，横着站在桌边。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "这崽子，端壶倒是稳。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "徒弟。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "徒弟。"
    "霍山重复了一遍，眼睛从壶上抬到沈锋脸上。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "上回我来，他抱着你那把腰刀，死不撒手。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "抱刀的姿势，我兄长当年一模一样。"
    "宋青的手摸上腰侧短刀，刀出半鞘，又自己按了回去。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父的刀，我替他收的。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "好。"
    "霍山把重刀往自己这边拖了拖，刀尖还是对着胸口。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "沈锋，我问最后一遍。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长死那夜，你是不是在场。"
    "沈锋把葫芦搁在桌上，斗笠往前推了半寸，压住桌角。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "在场。"
    "霍山的手按上刀柄，指节一根根收紧。"
    "他反而笑了，笑完咳了两声，肩膀塌下去一寸。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "好。"
    "他把重刀整个推离自己，刀尖转了个向，朝着门。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长咽气前，捎给我的就三个字。"
    "霍山的拇指隔着布按住那枚铜扣。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "他说，别报仇。"
    "沈锋没动，壶把朝自己，壶嘴朝门。"
    "宋青的耳朵贴下去，尾巴垂了半截。"
    "灶下柴又响了一声，火星落在灰里。"
    "那枚铜扣在领口里，隔着布鼓起一个小小的角。"
    "霍山把铜扣从领口里掏出来，捏在指间，举到灯下。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "他留给我的，就这一枚扣。"
    "铜扣边缘磨得发亮，穿绳的孔豁了半边，绳结打得粗。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你收容他那年，扣上的绳还是新换的。"
    "沈锋的拇指在壶把上停了停，没接话。"
    "宋青端着收碗的手停在门边，指节扣着碗沿。"
    "霍山把铜扣放回掌心，五指慢慢合拢，又摊开看了看。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我问过三处关口的过所吏。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "朔州、雁门、黑水陂，册子上都查到我兄长的名。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "往后就断了，人死在青隘地界。"
    "他把铜扣塞回衣襟里，隔着布按了两下，按到不再鼓起来。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "沈锋，我问你一句，你别急着答。"
    "沈锋的爪搭在桌沿，缺一根爪的那只右爪。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "问。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长死那日，你在哪。"
    "宋青的尾巴猛地竖起来，横身一步挡在桌前。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父答什么你都信，那只虎，你先把手从刀上拿开。"
    "霍山的手根本没碰刀，重刀横在桌那头，刀尖朝门。"
    "宋青盯着那柄刀，短刀在腰侧滑出半鞘，又自己按了回去。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "小子，你的刀替你说话，倒是快。"
    "宋青的耳朵压平了，脚下没退。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "我没了父辈那年还是个半大卒子，是师父把我从边城乱营里带出来的。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "你要问账，先问清楚，别拿师父当凶手掂量。"
    "霍山没笑，金眼落在宋青的右眉旧伤上，看了很久。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "这道伤，也是那场仗里来的。"
    "宋青抬手摸了摸眉骨，摸到疤，手停在那里。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "那年霜降后第三日，我在黑水陂下游收网。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "你兄长来找我的，不是我找他。"
    "沈锋拿起酒壶，给霍山那只空碗倒了半碗，酒线没断。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "他进门之前，先在长街上来回走了三趟。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "第三趟才进来，坐的就是你这个位子。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "他说有人拿他旧年的货账压他，要借我一样东西。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "借什么。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "借我的名。"
    "霍山的指头在桌面上敲了两下，停在第二下上。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你借了没有。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "没等我说借不借，他后半夜就出城了。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "天亮前，有人在后巷找到他。"
    "灶下的柴塌了一截，火星溅上灶口又灭了。"
    "宋青的尾巴慢慢垂下去，扫过门框，收住了。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "凶器。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "一根铁棍，钉刺倒扳，扔在巷子口的排水沟里。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "官府收走验过，收在案卷里，号房我带你去。"
    "霍山从怀里摸出一个布包，一层一层解开，最里面是半页发黄的纸。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长的过所残页，朔州关入册那半张。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "重刀九斤，册上有号，刀身上有三道新磕痕。"
    "他把残页推到桌心，纸角卷着，戳记磨剩半个。"
    "沈锋先看戳记，再看纸角，爪尖在纸边上停住没碰。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "你进门前，先解刀横桌，刀尖朝自己。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "江湖规矩你比我熟，你是来问账，还是来寻人。"
    "霍山沉默了很久，左耳缺角的缺口对着灯，右耳慢慢转了一圈。"
    "门缝里漏进风，灯苗歪了一下，又直起来。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我寻了十年。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "头些年我想拿刀，后些年我想拿话。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "今夜进了这道门，刀在桌上，话在嘴里，两样我都带来了。"
    "他抬手把重刀拉回自己面前，刀鞘上三道新磕痕正对着灯。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "这刀我天天擦，就这三道痕，擦不掉。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "痕是雁门关外的界石上磕的，十年前。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你怎么知道。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "十年前我在界石那头，看见一个人扛刀过陂。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "我没叫住他，他也没回头。"
    "霍山的手按在刀鞘上，指节一根根泛白，忽然又松开了。"
    "他摊开那只掌垫厚实的爪看了看，收拢，收成拳头抵在桌沿。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你没叫住他。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯。"
    "宋青看着桌上那半页残页，喉咙动了动，声音压得很低。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，我从前那支队伍，后来还有人寻过来么。"
    "沈锋的袖口在酒葫芦上擦了一下，葫芦是空的。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "查到一半。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "剩下那一半，压在这十年我没动过的旧账里。"
    "霍山的目光从沈锋脸上移到宋青脸上，又移回去，右耳抖了一下。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "这小子尾巴一竖，倒有几分行伍气。"
    "宋青的尾巴僵住了，随即垂得比先前更低。"
    "霍山把重刀拎起，归鞘入腰，一声闷响。"
    "他起身，椅腿在青砖上刮出一道短痕。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "今夜不问完，我不出这道门。"
    "他把那只空碗往桌心推了推，碗底压在残页的纸角上。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "倒满。"
    "沈锋提起壶，壶嘴对着门，先给自己空了的那只碗续了半碗。"
    "宋青攥着的短刀柄松了，木牌在他衣襟下随呼吸动了一下。"
    "灶下的火矮下去，灯苗贴着灯芯摇。"
    "霍山重新坐下，碗里的酒晃了一圈，停稳了。"
    "霍山拇指按了按领口的铜扣，铜扣磨得发亮。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "沈锋，这扣子你认得。"
    "沈锋的目光落在铜扣上，停了两息，才抬起来。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "朔州军械库的制扣。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长的。他咽气前把这个塞进我掌心，话只说了一半。"
    "霍山把铜扣解下来，放在桌面上，指头推到灯下。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "他说，账在青隘。后半句没出口，人就凉了。"
    "宋青站在沈锋身侧，尾巴贴着腿，一动不敢动。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我找了他旧案上每一个活口。十个，只剩你一个。"
    "沈锋拿袖口擦了一下酒葫芦，擦完放下，没接话。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你先说，那一夜你在哪。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "在。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "刀出没出鞘。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "出了。"
    "霍山笑了，笑到一半咳了一声，咳完把碗端起来喝干。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "好。痛快。"
    "他把空碗墩回桌上，指头在碗沿敲了两下，停住。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "再答我一问。他死后这些年，你收容这小子。"
    "宋青的头猛地抬起来，耳朵竖直。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你收他的时候，是不是拿他跟我兄长比过。"
    "灯苗晃了一下，屋里静得能听见灶灰落下的声音。"
    "沈锋把壶把转向自己，壶嘴仍对着门。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "认出来了。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "凭什么认。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "左耳后这道旧疤，是旧队记的伤，跟谁都不像。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "那道疤是旧队记的伤，不是血脉。他跟我兄长，没有血亲。"
    "宋青的手摸向衣襟，摸到那块木牌，绳结头硬，硌着掌心。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "牌背那半个刻痕，是谁刻的。"
    "沈锋没答，提壶给霍山的空碗倒了酒，倒满，不劝。"
    "霍山盯着那只满碗，金眼里火光缩成两点。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你早认了，藏了十年。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "仇人门下，藏个旧部晚辈。沈锋，你安的什么心。"
    "宋青横身挪了半步，挡在沈锋前头，尾巴竖成一根棍。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "霍爷。"
    $ vn3_focus("huojun", "angry")  # asset-inject:focus
    huojun "滚开。没问你。"
    "宋青不动，短刀出半鞘，又自己按了回去。"
    "沈锋抬手，把宋青的肩膀按回原位，力道不重。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "他不知道。到今晚之前，他不知道。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你现在认了。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "你逼的。"
    "霍山又笑了，这次笑出声，笑完摊开右掌看了看，再收拢。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长临死那句没说完的话，我在朔州关的册子里翻着了。"
    "他伸手把腰间重刀连鞘横放到桌面上，刀尖对着自己胸口。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "过所入册那页，保人签的是你的名。"
    "沈锋的视线落在刀鞘上，又移回铜扣。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "保人是我。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "那你就是他进青隘的引路人。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "引他进来，死在青隘。沈锋，这两个字你怎麽接。"
    "沈锋把斗笠往前推了半寸，压住桌角，碗里的酒没动。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "我接。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "一句我接就完了。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "刀出鞘那一夜，我护不住他，是我的账。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "保人那笔名，是他自己求的，也是我的账。"
    "宋青的尾巴垂下来，扫过柜台边沿，停住。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "护不住。好字眼。"
    "霍山的爪子按上刀鞘，铜鞘口的划痕在灯下泛白。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我再问最后一遍。那一夜的刀，砍的是谁。"
    "沈锋放下酒葫芦，袖口又擦了一下，擦的是空葫芦。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "不是你兄长。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "那是谁。"
    "灶下的火塌了一截，屋里暗了一层。"
    "沈锋抬眼，蓝灰的眼睛对着霍山的金眼。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "这名字现在不能出口。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "为何。"
    "沈锋把那只满碗推回霍山面前，碗底压住铜扣旁边的桌面。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "出了这个名字，这屋里第三个人活不到月底。"
    "宋青攥紧了衣襟里的木牌，绳子绕了两道，勒进掌心。"
    "霍山盯着那只碗，碗里的酒面平着，映出半点灯苗。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你护的是他，还是护这小子。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "都有。"
    "霍山的手从刀鞘上挪开，摊开掌看了看，又收拢。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "行。名字你先揣着。"
    "他把铜扣捡起来，塞回领口，拇指按了一下。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "但刀横在这儿，天亮前不许收。"
    "沈锋点头，提壶给自己续了半碗，壶嘴依旧对着门。"
    "宋青的短刀归了鞘，木牌贴着心口，随呼吸起伏。"
    "霍山端起那碗满酒，喝了一口，碗放回原处，没再推。"
    "灯芯结了一朵灯花，屋里暗下去又亮起来。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "月底见真章。"
    "霍山的金眼转向他，转得很慢。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "月底之前，你先叫我一声霍爷。"
    "宋青的耳朵抖了一下，嘴张了张，没出声。"
    "沈锋把壶放下，壶底磕在桌面上，一声轻响。"
    "灯花剪过之后，屋里亮了一层，霍山的手还搭在刀鞘上没挪开。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "沈锋，我问你一句，你照实答。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "问。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "那年霜降后第三日，你坐的是不是这张桌子。"
    "沈锋的爪子停在酒葫芦上，袖口压住葫芦底，没立刻擦。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "是。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你兄长没来，你等到了几更。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "三更。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "三更之后呢。"
    "沈锋把葫芦举起来，对着灯看了一下葫芦口，才慢慢放下。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "三更之后，街上过了两拨马。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "马蹄声往哪个方向去的。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "北门。"
    "霍山的拇指从领口铜扣上移开，落在桌沿，指节顶着一道旧木纹。"
    "宋青端着空盘子站在柜台边，尾巴扫过柜台帮，扫到半截收住。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，北门那晚是谁当值。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "记不清了。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "记不清，还是没打算说。"
    "沈锋抬眼看他，蓝灰眼里没什么东西翻动。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "霍山，刀横在桌上，话我也横在这儿。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "当值的册子，故纸房里应该还压着一本。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "压了几年。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "十年。"
    "霍山笑了一下，笑得短，接着咳了两声，咳完把腰挺直。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "好，十年压得住的东西，今晚就翻出来。"
    "宋青把盘子搁回柜台，人先一步到了账房门口，手搭上门框又回头看。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，灯我来点。"
    "沈锋把桌上的碗拢到一处，壶提起来掂了掂，壶把转向自己这边。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "宋青。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "哎。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "掌柜的睡前交代过，故纸房的锁，钥匙挂在柜台后头第二枚钉子上。"
    "宋青的耳朵竖起来，转身绕到柜台后，爪子够到那枚铜钥匙，绳上还缠着灰。"
    "霍山站起来，重刀横提在爪里，刀尖朝下，九斤的分量把桌面压得响了一声。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "册子要真缺了页，我就去问现在当值的。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "先看册子，再问人。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你倒是稳。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "稳了十年。"
    "宋青把钥匙递过来，霍山没接，偏头示意他自己拿着。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "那我开路。"
    "宋青走在头里，掌心包着钥匙，绳子绕两道缠在腕上，脚步放轻，尾巴压低。"
    "霍山跟在中间，每过一根梁柱都先停半步，没缺的耳朵朝两侧扫一遍再迈腿。"
    "沈锋走在最后，路过柜台时顺手把壶塞按紧，壶嘴那侧朝里摆正。"
    "账房的门轴涩，宋青用肩顶了两下才顶开，门里的陈灰味涌出来。"
    "灯点起来，火苗矮，照出满架的册子，纸角都卷着黄边。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，十年前的册子在哪一架。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "最里架，从下往上数第三摞。"
    "宋青钻进架子里，尾巴扫过一摞旧账，灰尘落下来，他咳了一声，退半步再伸手。"
    "他抱出三本册子摞在桌上，最底下那本封皮发黑，麻绳捆得死紧。"
    "霍山把重刀靠在桌腿边，伸手去解绳结，解到一半停住，摊开掌看了看，再收拢。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你来解。"
    "宋青看了沈锋一眼，沈锋没动，他便伸出爪子把绳结挑开，绳子摊在桌面上。"
    "册子翻开，头几页是过所存根，一张一张纸角齐整。"
    "翻到霜降那一页，宋青的爪指停住了。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父。"
    "那页纸上，戳记盖在正中，纸角缺了一小块，切口是新的茬，颜色比纸面浅。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "缺了多少。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "一角。就缺一行。"
    "霍山俯身凑近灯，金眼贴着那道切口扫过去，又扫回来。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "后一页呢，翻。"
    "宋青把后一页翻起，戳记在，名姓在，字迹压得深。"
    "霍山直起身，笑了，笑完咳了两声，爪子按在桌面上，五指一根一根收紧。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "谁翻过这本册子。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "切口没毛，刀割的。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "那这缺的一行，写的是谁的名字。"
    "灯花又结起来，屋里暗了一瞬，霍山的手从桌面抬起，摸向领口的铜扣。"
    "三人回到大堂，霍山把册子合上，压在自己重刀的刀柄底下。"
    "沈锋从柜台后取出纸笔，把笔递到霍山面前，笔杆横着。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "缺的那一行，你兄长过所上的名姓，你写。"
    "霍山接笔，蘸墨，笔尖在纸上悬了一下，落下去，一笔一笔写得极慢。"
    "写完，他把纸推到桌心，墨迹未干，第一笔收锋处洇开一小团。"
    "宋青凑过去看，尾巴慢慢竖起来，竖成一根直棍，僵在半空没动。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，这个姓，账房见过。"
    "沈锋的爪子停在半空，转去够那只酒葫芦，袖口一下一下擦着葫芦身。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "哪儿见过，说。"
    "宋青的爪子摸向腰侧短刀，握住刀柄，指头收紧，没出鞘。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "后院酒窖的坛子上，封泥底下压着一张旧签，签上就有这个姓。"
    "霍山的碗墩在桌上，指头敲了两下，停在第二下上。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "酒窖在哪儿。"
    "沈锋把擦好的葫芦收进袖口，起身，朝柜台后那扇矮门抬了抬下巴。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "跟我来。"
    "矮门后一道窄阶往下，火把挂在墙钩上，照出半窖的酒坛。"
    "霍山跟在后头，重刀横抱在臂弯，脚步落在阶上没有一点声。"
    "宋青走最后，爪子一直没离开刀柄。"
    "沈锋在最里一排坛子前停住，弯腰把顶上那张压着封泥的旧签揭下来。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "自己看。"
    "霍山接过旧签，凑到火把下，拇指先按了按纸角的戳记。"
    "签面上的墨淡了，那个姓还认得出来。"
    "霍山笑了，笑到一半咳了一声。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "这坛，埋了多少年。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "十年。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "封泥没动过。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "没动过。"
    "霍山把旧签折了一折，塞进领口，指头在铜扣上按了按。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你早知道我会来。"
    "沈锋没答，提壶往那只坛边的空碗里倒了一碗酒，壶嘴对着门的方向。"
    "宋青的尾巴扫过一只坛角，他缩了一下，把尾巴按住了。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，这坛也是那姓的。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "记下了。"
    "霍山低头看那碗酒，看了很久，端起来一口喝干，碗墩回桌上。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "开坛。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "坛里是酒，不是账。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长的东西，压在你窖里十年。"
    "沈锋把壶放回桌面，壶把转向自己。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "酒是替他埋的。账，账房另有一本。"
    "霍山的手摊开，掌上两道旧茧，他看了看，收拢成拳。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "账房在哪儿。"
    "沈锋朝楼梯口抬了抬下巴，先一步上了台阶。"
    "宋青让到一边，横身先挡了半步，又自己退开。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "霍爷，账房的灯，掌柜的掌着。"
    "霍山把重刀换到右手提着，跟上去，收刀入鞘一声在窄阶里响了一回。"
    "账房里一盏油灯，铁掌柜拨着算盘，头没抬。"
    "霍山进门先扫了一圈墙角的木柜，柜门上一把铜锁。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "账呢。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "钥匙在沈爷那儿。"
    "沈锋从怀里摸出一把小铜钥匙，放在柜顶，没递到人手里。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "开之前，有句话。"
    "霍山的手停在锁上，回头看他。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "这本账，头一页就是那姓。尾页，是你兄长的名字。"
    "霍山把锁开了，柜门吱一声，里面的册子落了一层灰。"
    "宋青凑在门口，爪子攥着门框，尾巴垂下来没敢动。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "第一页，给我。"
    "沈锋抽出册子，翻开头一页，推过去，指头压在那行字上没松。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "看完这页，再问。"
    "霍山一手按住册页，另一手把火把座挪近了半尺。"
    "油灯的光晃了一下，落在他眉骨那道疤上。"
    "他一个字一个字往下读，读到一半，喉咙里滚出一声笑。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "一壶春外柜，这一笔，是谁押的。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "我。"
    "宋青的爪子在门框上收紧，木屑掉了一点下来。"
    "霍山合上册子，指头在封皮上敲了两下，停在第二下。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "押了什么。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "十年陈的酒债。一张过所，一份地契。"
    "霍山站起身，椅子腿在地上刮出一道声。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "过所是谁的。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "你兄长的。"
    "账房里没人说话，油灯芯子爆了一下。"
    "霍山的爪子摊开又收拢，最后按在领口铜扣上。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "地契呢。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "在册子第三页夹着。你自己翻。"
    "霍山翻开第三页，一张折旧的纸滑出来落在桌上。"
    "他没去捡，先看了那纸角上的戳记，看了很久。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "青隘的地。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "青隘的地。"
    "宋青从门框上松开爪子，往前挪了半步。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，这地……"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "月底见真章。"
    "宋青把话咽回去，尾巴竖了竖，又压平。"
    "霍山把地契捏在爪里，折回原样，压在册子底下。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "册子我带走。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "册子留下。"
    "霍山的金眼盯着他，盯了三口油的工夫。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "凭什么。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "凭你兄长押在我手里的东西，还没结清。"
    "霍山笑了，这回笑完了才咳，咳完把爪子从册子上挪开。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "要多少。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "你先看尾页。"
    "沈锋翻到册子最末一页，推过去，自己退了半步，靠住柜台。"
    "霍山低头去读，读到落款，爪子在页角上停住不动。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "这名字，不是我的。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "是门下弟子的。"
    "宋青猛地抬头，尾巴一下竖成一根直棍。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父。"
    "沈锋没看他，抬手把油灯的芯子挑亮了一线。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "债转到他名下，账才算有头。"
    "霍山直起身，一步一步走到宋青面前，低头看他。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你叫什么。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "宋青。"
    "霍山的爪子抬起来，停在半空，又收回去了。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "这姓，你师父给你的，还是旧队留下的。"
    "宋青看沈锋，沈锋在看灯芯。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父说，是旧队留下的。"
    "霍山的喉咙里滚了一声，转身把桌上那碗凉酒端起来，一口喝干。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "酒债多少。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "尾页最后一行。"
    "霍山再看那行，数字不长，他把册子合上，双手压在册面上。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "这个数，今晚结。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "铁掌柜，取柜上的银子。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "柜上的银子，够一半。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "剩下一半呢。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "刀，或者活。"
    "霍山把重刀解下来，横放在册子旁边，刀尖朝自己胸口。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "刀在这儿。活，我也接。"
    "沈锋看了看刀，又看了看他，从袖口摸出酒葫芦擦了一下。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "活在后院，天亮开始。"
    "霍山点了一下头，把刀重新挂回腰后，铜扣按正。"
    "宋青还站在门口，爪子攥着衣襟里那块木牌，绳结硌着掌心。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，银子记我账上。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "你账上已经有数了。"
    "宋青的耳朵塌了一下，尾巴扫过门槛，帮着把门带上了半扇。"
    "霍山出门前，回头看了一眼柜上那排酒坛。"
    jump vn10_ch19

# ---------- Ch19 ----------
label vn10_ch19:
    $ vn3_bgm("tension")
    scene bg vn10_da_tang_xi_jiao_san_zuo  # asset-inject:bg
    # CG: CG20《一盏灯》：灯下并坐对听闻，木牌对铜扣是并行线索（铁掌柜、苏三）
    "灯芯挑过两遍，西角的桌子还空着。"
    call vn10_cg_mount_cg20  # CG 挂载: cg20
    $ vn3_focus("songqing", "angry")  # asset-inject:focus
    songqing "站住，客满。"
    $ vn3_focus("huojun", "angry")  # asset-inject:focus
    huojun "满？堂子里就你一个。"
    $ vn3_focus("songqing", "sad")  # asset-inject:focus
    songqing "你也识得刀上规矩？"
    $ vn3_focus("huojun", "sad")  # asset-inject:focus
    huojun "识得。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "沈锋坐在哪个位子。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "先说，你寻他做什么。"
    songqing "月底见真章，你等得到？"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "这刀法，谁教的。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "我师父。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "沈锋。"
    songqing "你到底是谁。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "等他回来，我自己说。"
    $ vn3_focus("shenfeng", "angry")  # asset-inject:focus
    shenfeng "嗯。"
    $ vn3_focus("shenfeng", "sad")  # asset-inject:focus
    shenfeng "徒弟，去烫酒。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，我去烫酒。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "烫酒。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "认得这半个字么。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "这牌，是你的？"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "断的那半，在他那儿。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "喝酒。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "沈锋，你就拿这句话堵我十年。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "先喝酒，月底见真章。"
    "虎端起碗，酒没动，碗底在桌面上转了半圈。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "这牌子，我认得那半截断口。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长的东西，十年前跟着人一块儿没了。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "牌子是我师父给我的，我入行那年就带在身上。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "入行。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "那年朔州关外，一场寒雨冻垮了半个商队。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长护着车，人没回来，车上的东西也没回来。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "乱营散的第二年，我在柳沟收容了个年轻卒子。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "捡着。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "那卒子身上的东西，你也一并收着了？"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，他说的兄长，是谁。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "喝酒。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "我不喝。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "这是什么字。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长的姓。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "我姓宋。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你原先姓什么，你问过他吗。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "牌子是死的，人是活的。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "你进了门就姓宋，这是你自己挣的。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "木牌是旧队编号牌，跟霍家没有血亲。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "挣的什么，师父。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "月底见真章。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "拿着。东西是你的，姓也是你的。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我今夜只问一件事。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "柳沟，是乱营里捡的，还是扶回来的。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "抱回来的。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "他当时还有气。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "有。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "有气，为什么没人报官。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "报官的文书，十年前就递过了。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "递到哪儿。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "递到没了回音的地方。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，递文书的人，后来去哪儿了。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "他现在坐在你对面喝酒。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "沈锋，你欠我的不是一碗酒。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "今夜算不清，我住车马店。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "明早我再来，你把十年前递出去的文书，一份一份摆桌上。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "喝完这碗再走。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "酒是好的。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "宋青，牌子收好，绳子磨了就换，别打新结。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "为什么。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "旧结头硬，认得出是谁打的。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "人都走了。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "走了，刀收进鞘里才走的。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "他说什么。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "说牌子收好，绳子磨了就换，别打新结。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "记下了。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，他认得这个结。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "擦完桌，过来。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "牌子拿出来。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "当年捡你的时候，牌子就在你怀里。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "背面呢。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "背面我没刻过字。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "这不是你刻的。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "不是我。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "那是谁。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "十年前的事了，问的人不止你一个。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "我不问十年前，我问这块牌子。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "今晚那位霍爷，你记他什么。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "眉骨上有疤，左边耳朵缺一角。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "他看牌子的那一下，我看见了。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "他翻牌子的手停了一下，就一下。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，他认得这个刻痕。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "月底见真章。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "我不等月底。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "他明天还来不来。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "来不来是他的事。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "那我去长街守着。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "牌子收好。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "夜里堂子我看着，你去把后门闩了。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "他要是明天来，我端酒。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "我先看他落座用哪只手。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "看着门口。"
    "墨迹干得慢，宋青用指背虚悬着试了试，没敢碰。"
    "他把账册合上一半，又翻开，把那行重新看了一遍。"
    "字没收好，尾巴尖在腿后晃了一下。"
    "西角那边，师父起身了。"
    "旧青袍的影子从窗纸这头扫到柜台这头。"
    "他横身挡在账册前头，两只爪子按着册页。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "账册给我。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，今晚那桌的酒钱，我记我账上。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "不急。"
    "师父拿过账册，翻到那页，指腹压在墨上。"
    "指头停了一停，又把册子合上，压在柜台角。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "别添字。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "可是霍爷那刀，我不能不记。"
    "尾巴竖成一根棍，他把话咬住了。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "别添字。"
    "他攥住腰侧刀柄，没松，也没拔。"
    "掌心出汗，木柄凉了一层。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "记我账上，行吗。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "月底见真章。"
    "师父从柜台后绕出来，去后门落了第二道闩。"
    "宋青站着，把木牌从衣襟里掏出来，绳绕两道，又塞回去。"
    "牌背那个硬结头硌着指头，他按了两下。"
    "西角桌上的重刀还横着，刀尖朝桌里。"
    "虎不知什么时候立在后门檐下，没进堂。"
    "先用没缺的那只耳朵扫了一圈堂子，才踏进来。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你那账册，我看见了。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "记我账上，跟你没关系。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "钱是谁的。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "月底见真章。"
    "虎哼了一声，拇指按了按领口铜扣。"
    "重刀横在桌上，他伸手去握刀柄。"
    "宋青横身挡到桌前，短刀出半鞘。"
    "刀自己又按了回去。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "小辈，我不动它。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我收刀，天亮出城。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父没说让你走。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "没说让你拦。"
    "虎收刀入鞘，一声。"
    "然后他摊开掌看了一眼，又收拢。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你叫什么。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "宋青。"
    "尾巴没藏住，直挺挺翘着。"
    "虎金眼落在那个尾巴上，停了一息。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "姓谁给的。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父。"
    "虎没再问，重刀横回桌面，刀尖朝自己胸口。"
    "他坐回西角，碗墩在桌上，指头敲两下，停住。"
    "宋青绕回柜台，烫了一壶酒。"
    "端过去，走得慢，一滴没洒。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你倒酒，手稳。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "练的。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "谁教的。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父。"
    "虎笑了一下，没咳。"
    "宋青退回柜台后，把账册重新翻开，笔尖悬着。"
    "他又把那三个小字描了一遍。"
    "墨已经干透。"
    "后门闩槽里，师父那道闩落得很实。"
    "他把灯芯又压低了半分。"
    "柜台角上，账册那一页压着师父的空葫芦。"
    "他伸手把葫芦挪开，账册原样摊着。"
    "一笔一画收得很紧。"
    "尾巴尖扫了一下柜台帮。"
    "他把笔搁回笔山，笔尖朝里。"
    "西角那边，虎的碗空了。"
    "宋青提壶过去，壶嘴对着门。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "再满一次。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "月底见真章，这壶记我账上。"
    "虎没答，金眼压在酒面上。"
    "他添满，退回来，绳结头按进衣襟。"
    "灯又矮了半分，堂里只剩两个人的影子。"
    "他把短刀连鞘横在柜台里侧，刀柄冲着自己的手。"
    "西角，虎把碗墩了墩，指头敲两下，停住。"
    "他数了数柜台上的空碗，三个。"
    "账册那行墨色沉下去，和别的字一样了。"
    "他站在柜台后，尾巴放平，没再动。"
    "灯芯剩最后一截亮。"
    "他伸手把账册合上，压回柜台角，正好压住账册边角翘起的那一处。"
    "门轴响了半声，风先进来，灯苗歪了一下。"
    "灰狼的斗笠还没摘，肩上落着一层路上的土。"
    "宋青的尾巴先竖起来，人已经横到柜台前。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，回来了。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "随他去。"
    "狼进门先扫了一圈堂子，视线在西角停了一停。"
    "那只虎还坐着，重刀横在桌面上，刀尖朝自己胸口。"
    "虎抬眼，没缺的那只耳朵动了一下。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "沈锋。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "老位子。"
    "狼走到西角，摘下斗笠，扣在桌角。"
    "他拉开条凳坐下，先看桌上的碗，三个空的。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "喝了不少。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你徒弟的手艺。"
    "宋青站在柜台后，手按在短刀柄上，没出鞘。"
    "狼抬手，宋青的手就松开了。"
    "沈锋提壶，给自己倒了一碗，没让。"
    "虎盯着那碗酒，指头在桌面上敲了一下。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "十年了，你还是这个规矩。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "碗空了才提壶。"
    "虎笑了一声，笑到一半咳了一下。"
    "他抬手按领口的铜扣，按了一下就放下。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你左眉那道疤，还是旧样子。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "你耳角也齐着。"
    "堂里静了片刻，灯芯爆了个小花。"
    "宋青端着抹布擦柜台，擦到账册那角，慢了下来。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，吃饭吗，厨房还温着。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "先放着。"
    "狼喝完那碗，把碗放回桌面。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "霍山，说事。"
    "虎的掌垫在桌沿压了压，爪尖收着。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长的案子，有人递过话来。"
    "狼拿袖口擦酒葫芦，一下，又一下。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "谁。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "城外车马店的独眼。"
    "木牌断的那半，在他身上。"
    "擦葫芦的手停了。"
    "宋青的耳朵朝这边转过来，尾巴扫了一下柜台帮。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "那只虎说的是车马店那个独眼？"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "徒弟，先去把门闩上。"
    "宋青看了一眼西角，又看了一眼师父。"
    "他放下抹布，走到门边，木闩推进槽里，很轻。"
    "狼重新提壶，往虎的碗里添了半碗。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "喝。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "再满一次。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "碗空了再说。"
    "虎没再要，金眼落在狼的腰刀上。"
    "腰刀连鞘搁在桌沿，刀尖朝内。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你带着它，就是想说旧事能翻。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "带刀，是夜路多。"
    "虎笑出声，这回没咳。"
    "他摊开右掌看了看，又收拢。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "独眼说的日子，霜降后第七夜。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "地点。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "黑水陂。"
    "灯芯又矮了，宋青摸黑添了一截新的。"
    "他退回来，手还攥着刀柄，没松。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，那地方水边风硬。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "知道了。"
    "虎站起来，重刀提在手里，收刀入鞘一声。"
    "他往柜台走了两步，停在宋青面前。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "小兄弟，方才那壶，谢了。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "月底见真章，账上记着呢。"
    "虎推门，门闩响了一下才开。"
    "风灌进来，灯苗贴着灯座缩成一粒。"
    "狼坐在原处没动，斗笠还扣在桌角。"
    "宋青闩回门，转身时尾巴垂着。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，独眼这人，我见过一回。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "哪一回。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "上个月送酒去车马店，他多看了我两眼。"
    "狼把斗笠从桌角拿起来，掂了掂。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "看了你什么。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "看我的脸，又看腰上的刀。"
    "狼把斗笠扣回头上，檐压到眉骨。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "月底之前，别去车马店。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "那月底见真章，我怎么见。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "跟着我。"
    "宋青的尾巴又竖起来，竖成一根棍。"
    "狼站起来，腰刀提回手里，往账房走。"
    "走到一半，他停了停。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "厨房的饭，温着。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "是，我这就去端。"
    "狼掀了账房的帘子进去，帘子落下，晃了两下。"
    "宋青去厨房端饭，托盘上两碗一壶。"
    "他端到账房帘外，先敲了敲帘边的木框。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "放下。"
    "他把托盘搁在帘边的小凳上，退了两步。"
    "托盘的热气从帘子底下漫出来一线。"
    "他回到柜台后，把短刀连鞘收进柜台里侧的暗格。"
    "暗格合上，他伸手按了按，按平了。"
    "他把灯芯拨亮半分，取了新账册摊开。"
    "笔尖蘸墨，先记今日的酒钱。"
    "虎喝的那三碗，他在账上记了一行，末尾注上挂账二字。"
    "写完他吹了吹墨，合上账册。"
    "帘子里传来一声纸响，又静了。"
    "他把灯罩转了半圈，光落在柜台角上。"
    "柜台角上，旧木牌从衣襟里滑出半截。"
    "他把滑出半截的木牌塞回衣襟，绳结在襟里按实。"
    "门外的风刮过长街，卷起一片干叶子。"
    "他把耳朵贴向门那边，听了一阵，没有脚步声。"
    "他拿了抹布，把虎坐过的条凳擦了一遍。"
    "凳面上还留着一层薄汗气，他擦了两遍。"
    "擦完他把条凳归回原位，凳脚对齐桌脚。"
    "他退到柜台后站定，尾巴放平。"
    "灯芯又矮了一截。"
    "他看了一眼账房的帘子，帘底的热气还漫着。"
    "他从柜台底下摸出半块干饼，掰了一口。"
    "嚼着饼，他又把账册翻开，看那行挂账。"
    "看完合上，压回柜台角，压住翘起的边。"
    "他伸手把灯捻到只剩一豆亮。"
    "堂里黑下来，只有柜台角那一豆光。"
    "他坐在柜台后的高凳上，手搭在暗格的位置。"
    "帘子那边，狼的动静停了，只有茶碗磕了一下桌面。"
    "他把最后一口饼咽下去，拍了拍手上的渣。"
    "渣落在地上，他弯腰捡起来，捏在掌心。"
    "帘子里传来一声低低的咳，不是虎，是狼。"
    "他站起来，走到帘外，站定。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，要水吗。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "不用。"
    "帘子没掀开，话从里面出来。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "那虎走了，今晚还来吗。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "不来。"
    "宋青退回柜台后，把短刀从暗格里又取出来。"
    "他连鞘横在膝上，坐在高凳上守着。"
    "门外的风小了，长街上有更夫敲了两下梆子。"
    "他辨过更声，已是二更天。"
    "他把手按在刀柄上，眼睛盯着门缝。"
    "门缝外一片黑，没有影子过。"
    "他把灯芯又拨亮了半分。"
    "拨完，手收回膝上，搭着刀鞘。"
    "柜台角那本账册压得平平的，边角不翘了。"
    "他盯着那豆灯，一眨不眨。"
    "梆子声远了，更夫往东去了。"
    "他耳朵跟着转了半圈，转回来。"
    "帘子里，狼翻过一页纸。"
    "宋青坐直了些，尾巴绕过高凳腿，盘住了。"
    "他把短刀往膝上挪了半寸，刀柄冲着右手。"
    "夜还长，他盯着门缝，坐住了。"
    "灯豆晃了一下，稳住了。"
    "他伸手把暗格重新按了一遍，合缝。"
    "门缝外的黑，没有变。"
    "他坐回去，手搭刀柄，等着天亮前的动静。"
    "后半夜，门缝外的黑淡了一层。"
    "宋青数更数到第三遍，数岔了一次，又从头数。"
    "帘子里翻纸的声音停了，换成壶底磕桌角的一声。"
    "他耳朵立起来，随即又落下去。"
    "师父喝酒不说话，喝了三盅了。"
    "他摸了摸衣襟里的木牌，绳结还是硬的，没被压软。"
    "后巷那边有脚步声，踩在碎瓦上，停了停，又走。"
    "他站起来，横到柜台前，手按在刀柄上。"
    "脚步声没近，是巡夜的梆子，慢半拍。"
    "他松了手，指头在刀柄上留下汗印子。"
    "他抹了一把柜台，把汗印子抹进灰里。"
    "后院的狗叫了两声，不急，是过路的生人味。"
    "他绕过帘子去看师父。"
    "狼坐在灯下，葫芦口塞着，账册翻到一半，压着壶。"
    "他站定，先开口。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，后巷有人走，梆子慢了半拍。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "不忙。"
    "他等下一句，没等到。"
    "他等不到回话，又开口。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "要去看一眼吗？"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "看门。"
    "他应了一声，退回柜台。"
    "退到一半又回头。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "那只虎今晚要来后门吗？"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "他要来，会敲门。"
    "他把这话在舌尖滚了滚，到底没再往下问。"
    "他回到高凳上坐下，尾巴先落，人才落。"
    "灯豆又矮了，他不敢拨，怕拨灭了。"
    "他从灶边挪了个小火盆过来，炭是昨夜的，红了一角。"
    "他往火盆里添了半块炭，火星子炸了一声。"
    "他盯着火星子灭下去。"
    "门缝里的黑，边上有点灰了。"
    "柜台的暗格他又按了一遍，这次没按到底，只摸了摸缝。"
    "缝是平的，没人动过。"
    "他把账册角上压的镇纸摆正了半寸。"
    "后门的木闩他昨晚亲手落的，现在再看一眼，闩头卡在槽里，没松。"
    "他数自己的呼吸，数到三十，耳朵朝后门转了一圈。"
    "后门没有声音。"
    "帘子里，师父又倒了一盅，酒线细，落碗没声。"
    "他学着师父的坐法，把肩收下来。"
    "收不住，尾巴还是竖着。"
    "他把尾巴从凳腿上解下来，绕回自己脚边。"
    "天边最黑的那阵子过去了，门缝里灰得多了。"
    "街上有一副挑子过去，扁担吱呀两声。"
    "他站起来，活动了一下腿，腿有点木。"
    "他起身去寻师父。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，快天亮了。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "灶上还有粥。"
    "他应了一声，往灶间走。"
    "灶膛里的火是封着的，他捅开一角，加了柴。"
    "粥锅盖着木盖，他掀开闻了一下，米味还在。"
    "他搅了两圈，把盖子放回去，盖沿对齐。"
    "回柜台的路上，他踩到一片碎瓦，捡起来，扔进火盆边上的筐。"
    "门缝里，灰白一层一层漫进来。"
    "他把门闩拉开的半寸又推回去，等师父发话再开。"
    "他回到高凳，端起昨晚那碗凉茶，喝了一口。"
    "碗放回去的时候，碗底和柜台磕了一声。"
    "他按住碗，等那一声响散掉。"
    "帘子里，狼合上了账册，压回镇纸底下。"
    "他坐直，耳朵朝前，等门外的动静。"
    "街上有人扫地没扫净，扫的是灰，帚声沙沙地远去。"
    "他把手从刀柄上松开，又搭回去。"
    "天亮前，后巷安静得能听见自己咽唾沫。"
    "他咽了一口，坐住了。"
    "天光从门缝里换了颜色，灰转成白。"
    "宋青把凉茶碗推开半掌，从高凳上下来。"
    "柜台底下，短刀的鞘尾碰了他一下腰。"
    "他伸手摸了摸木牌，绳结头还硬着。"
    "帘子后头，狼推开了账房的门。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "开门。"
    "宋青应了一声，先拔闩，再退半步让开门口。"
    "冷气进来，带着灰和露水的味。"
    "虎已经在院里站着，重刀背在背后，斗篷上落了层夜霜。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "沈锋，昨夜没人来。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "等着。"
    "狼掀帘出来，斗笠夹在臂弯，手里拎着酒葫芦。"
    "他拿袖口擦了一下葫芦嘴，递过去。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "垫垫胃。"
    "霍山接了，仰头喝了一口，咽了一下。"
    "他把葫芦还回去，拇指按了按领口的铜扣。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "昨夜我兄长的旧账，你翻到哪一年。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "先喝酒。"
    "狼转身进柜台，取了两只粗碗，碗口朝下扣着摆好。"
    "宋青跟进去，从架上搬下一坛，泥封拍开。"
    "酒气涌出来，混着冷气往门口散。"
    "他舀酒的手顿了一下，尾巴扫到坛边。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，几碗。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "三碗。"
    "宋青舀满两碗，第三碗舀到七分停手。"
    "他把三只碗端到靠门的桌，走得慢，一滴没洒。"
    "霍山解下重刀，横放在桌上，刀尖朝自己胸口。"
    "虎坐下，椅子腿在地上磨出一声。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "九斤的刀，摆了十来天，没派上用场。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "派不上，最好。"
    "狼提壶倒酒，倒满霍山那碗，再倒自己那碗，宋青那碗留在坛里。"
    "壶把转向自己，壶嘴对着门。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "霜降后第七日，城里有人收旧铜扣的消息。"
    "狼端碗的手停了停，碗沿挨着吻部，没喝。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "谁收。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "一壶春外柜。"
    "宋青的耳朵竖起来，尾巴直成一根棍。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "那外柜，去年深秋就关了门，掌柜的没续契。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "关门，不收摊。"
    "霍山把碗墩在桌上，指头敲了两下，停住。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "昨夜没人来店里，白天就未必。"
    "狼喝了一口，把碗放回桌面，碗底没出声。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "徒弟。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "在。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "后门闩着，井绳收进来。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "月底见真章，师父，我再去故纸房问一趟。"
    "狼看了他一眼，把斗笠往桌角推了半寸。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "吃完去。"
    "宋青应了一声，先去收后门的井绳。"
    "绳上结着霜，他绕了两道，挂回墙钉。"
    "院里霍山的手按在刀鞘上，没收。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "沈锋，我这趟的账，记你桌上。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "先记账，后算账。"
    "狼又擦了一遍空葫芦。"
    "宋青回到桌边，端起自己那碗，喝了一口。"
    "碗放下的时候，他的手没离开碗沿。"
    "门外的灰白里，长街传来第一声卸门板的响。"
    "霍山抬头，没缺的那只耳朵朝那边扫了一下。"
    "他摊开右掌看了看，收拢，握回刀柄。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "开饭前，我出去走一趟。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "再说。"
    "宋青喝尽碗底残酒，手探向腰侧那把短刀。"
    "刀出半鞘，他自己按了回去。"
    "他把木牌从衣襟里掏出来看了一眼，又塞回去，绳绕两道。"
    "霍山把重刀收归背后，入鞘一声。"
    "虎起身，斗篷扫过桌角，碗里的酒晃了一下，没洒出来。"
    "他推开后门，白光进来，落在门槛上。"
    "宋青攥着刀柄，跟到门边站住。"
    jump vn10_ch20

# ---------- Ch20 ----------
label vn10_ch20:
    $ vn3_bgm("suspense")
    scene bg vn10_zhang_fang  # asset-inject:bg
    # CG: CG21《对峙街口》：两卷并到同一页，气氛压到明面（沈锋、霍山、赵钧）
    "账房里点着一盏油灯，灯芯结了花，赵钧用爪尖掐了一下才亮起来。"
    $ vn3_focus("zhaojun", "angry")  # asset-inject:focus
    zhaojun "坐。"
    "沈锋摘下斗笠挂上门后木钉，在条凳靠门那头坐下。"
    "赵钧把油布包从怀里拢出来，搁在桌上，绳结是死扣，爪甲抠了两下没抠开。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "我解。你别动。"
    "他从腰后抽出一柄小骨刀，挑进扣眼里，绳结一寸一寸松开。"
    "油布展开，里头是三样东西并成一卷，外头勒着三道麻绳。"
    $ flag_三证交卷 = True
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "头一样，引路。"
    "他把最上面一张纸抽出来，推到灯下。纸角磨圆了，戳记是捕衙的朱印，半边晕了。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "黑水陂当夜，有人从北闸引的水路，签押在这儿，你认认。"
    "沈锋凑近，先看戳记，再看纸角，爪尖按住签押那一行。"
    $ vn3_focus("shenfeng", "angry")  # asset-inject:focus
    shenfeng "嗯。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "第二样，递话。"
    "第二张纸短些，字挤在下半页，上头是饭铺的赊账单子，背面抄了一行话。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "递话的人在这家吃过七顿，账没结。背面这句，是从他袖袋里搜出来的。"
    "沈锋翻过来看背面，那行字被水汽洇过，末尾一个字只剩半边。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "这半边是什么。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "我不认得。归了档就是原样，我不描。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "第三样，死当。"
    "最后一张是当票的底根，一壶春外柜的戳，死当栏里画了押。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "死当栏按规矩没人画押，这一张画了，末笔带钩。"
    "沈锋盯着那个钩看了两息，用爪尖在桌面上照着描了半笔。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "月报上也有这个钩。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "对。月报和这张底根，是同一只手。"
    "他把三张纸并齐，重新卷上，勒了第一道麻绳。"
    "灯花又结了一颗，他没管，接着从油布夹层里抽出三张存根。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "夜航过所，三宗，都是霜降前后的。存根上桩号齐全。"
    "沈锋接过去，一张一张数桩号，数完把三张按次序排开。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "三宗都避了官渡。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "官渡当夜没人换班，这也是我记下的一条。"
    "存根旁边还压着一页水路简图，墨线从北闸划到黑水陂，图角有一团洇墨，把第三处桩位盖了。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "这图是我自己画的，洇墨不是我画的，收到时就这样。"
    "沈锋把图转了个方向，又转回来，指节在洇墨边上敲了一下。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "桩位盖了，正好是换桩那一段。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "你说到点子上了，这话我记下。"
    "他勒了第二道麻绳，最后抽出一张旧状底，纸黄了，抬头写的还是前朝的年号。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "旧亲兵的状底，当年递上去没批，底子留在我这儿十年。"
    "沈锋看完抬头，没往下翻，把状底推回灯下。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "十年没批。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "归了档的东西不批，是规矩。规矩外头的事，我今天在这儿做。"
    "他勒了第三道麻绳，把案卷折好，油布重新包上。"
    "这时敲门响了两下，不重，间隔匀。"
    "赵钧摸了一下腰牌才去开门，门外站着独眼旧同袍，肩上还挂着夜露。"
    "那独眼人先瞥了眼身后巷口，进屋冲沈锋抱拳，只抬到胸口。"
    scout "沈锋。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "来了。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "口供在这儿取，画押也在这儿。坐。"
    "那独眼人挑了对门的凳子坐下，落座前先退半步试了试凳脚。"
    "赵钧铺开一张新纸，蘸墨，笔尖悬着。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "从头说，桩子根数报给我，年月日报给我，报完我再问你。"
    scout "黑水陂当夜，前营的桩子是二十四根。"
    "那独眼人端起赵钧递来的粗碗，端平喝一口，碗底搁回桌上没有响。"
    scout "战后我沿水路走过一遍，剩下的桩子是九根，新茬五根，旧桩烂了十根。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "新茬五根，什么时候打的。"
    scout "霜降前七日。我看得见茬口，看不见打桩的人。"
    "赵钧笔下把这句原样落了，念了一遍给他听。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "看不见就是不看见，我照写。"
    scout "还有一条。北闸的水不是漏的，是有人提了闸板，提了两块，第三块没动。"
    "赵钧笔下停了一停，掌垫压上刀柄，压了两息才松开。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "两块。这句我要再念一遍给你听。"
    "他念了，独眼旧同袍点头，说一个字，对。"
    "沈锋一直没插话，这会儿拿袖口擦了一下酒葫芦，擦完又搁回桌上。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "画押吧。"
    "赵钧把纸转过去，墨盆推到独眼旧同袍手边。"
    "独眼旧同袍蘸了墨，拇指按进纸尾，按得很实，抬起来的时候指肚上留了一整团。"
    "赵钧吹了吹押印，把纸并进案卷，重新折好，从抽屉里取出一本旧册子翻到末页。"
    "末页添了一行小字，他写得很慢，写完把册子偏过来给两人看了半页。"
    "页脚注着一行：补，寅时三刻，赵。"
    $ vn3_focus("zhaojun", "confident")  # asset-inject:focus
    zhaojun "补录在册，画押在卷，这事到了地方你自然看得见。"
    "他把册子合上，油布包重新裹紧，死扣绕了三圈，膝盖响了一声，从凳子上站起来。"
    "油灯吹熄之前，赵钧把腰牌翻过来搁在案卷上头，牌面朝上。"
    "门闩落下，账房里只剩桌上那半碗没喝完的水。"
    "长街上灯一盏一盏次第亮起，赵钧背着油布包走在前面，脚步不快。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "车马店在街尾，走路两刻。"
    "沈锋提着葫芦跟在后头半步，斗笠压着眉，街面过摊子时他把袍角拢了拢。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯。"
    "行到车马店门口，檐下一盏旧灯笼晃，店内几张桌子只剩靠门一张坐着人。"
    "独眼旧同袍坐在桌边，碗端平了才喝，另一只空着的手搭在桌沿。"
    "见两人进门，他放下碗，先退了半步让出里侧的座，再抱拳到胸口。"
    scout "沈锋。捕头。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "坐。"
    "赵钧把油布包搁在桌上，解开死扣，绳子绕回手腕两圈。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "官物，拆一页记一页，你看着点门。"
    scout "门我看了，就一条街口，没人蹲。"
    "沈锋没坐，站到门边，把葫芦从腰上摘下来搁在窗台上。"
    "赵钧从包里取出案卷摊平，又取出一页新裁的口供纸，压在卷子上头。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "黑水陂的水情，你照旧说，桩子从东往西数。"
    scout "东头桩十一根，根根见新茬，第七第八根削得急，皮都没刮。"
    "他独眼盯着纸面，报完根数才抬眼看赵钧。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "再往下说。"
    scout "西头桥心那根，是我撤的那夜断了，断口斜的，不是水冲的。"
    "赵钧提笔，一句一句往纸上落，写到桥心那根停了一息。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "断口斜，这一句我录上，你认。"
    scout "认。"
    "沈锋在门边转过身，走到桌前，把卷子推过去的纸角抹平。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "第八支没躲过的，也写上。"
    scout "那是旧伤，不是案情。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "写上。"
    "独眼旧同袍看看沈锋，又看看赵钧，末了低头看纸。"
    scout "写吧，箭雨里我躲过七支，到底有一支没躲开，落款这名字我签。"
    "赵钧笔走得很慢，录完把纸调转过来，笔杆递过去。"
    "那人握碗的手不抖，握笔也稳，一笔一划写下名字，末笔带了个钩。"
    "末笔带个钩，收在名字右下角。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "画押。"
    "那人按了指印，油灯下指肚的红印子清清楚楚，压在名字旁边。"
    scout "捕头，这卷子我画了押，往后谁查起来，算我一份。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "归了档，谁查都算。"
    "赵钧把口供纸对齐卷子末页，拆开旧订线，两页并作一处重新订紧。"
    call vn10_cg_mount_cg21  # CG 挂载: cg21
    "订好折三折，勒上三道，塞回油布包最里层，死扣绕回三圈。"
    "包角磨圆的地方他多按了一下，才把油布包往怀里拢。"
    $ vn3_focus("zhaojun", "confident")  # asset-inject:focus
    zhaojun "到了地方你自然看得见。今晚别出店，门留条缝。"
    scout "留缝，我睡门边。"
    "那人重新抱拳，只抬到胸口，端起碗把剩下的酒喝净。"
    "沈锋从窗台上拿回葫芦，拿袖口擦了一下葫芦嘴，没提喝的事。"
    "后院里霍山蹲在坛堆边上，听见脚步抬了头。"
    $ vn3_focus("huojun", "angry")  # asset-inject:focus
    huojun "卷子齐了？"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "齐了。末页、存根、口供，都进包了。"
    $ vn3_focus("huojun", "serious")  # asset-inject:focus
    huojun "够分量去官面对质？"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "补录在册，画押在卷，够。"
    "他摸了一下腰牌，又把手放回油布包上，绳结没松。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "对街那独眼的，稳妥？"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "他签的名我看了，末笔带钩，改不了。"
    "沈锋靠在院门口，斗笠往上推了半寸，看着坛堆没出声。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "眼线呢。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "街口没人蹲，车马店门留缝，今晚我换班巡到寅时。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯。"
    "霍山站起身，拍了拍掌垫上的坛灰，往院里那口窖口看了一眼。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "那口窖，明晚就等一个信儿。"
    "赵钧没接这话，只把油布包的绳子在腕上又绕了一圈。"
    "灯笼风里晃，把三个影子投在坛堆上，一会儿长一会儿短。"
    "霍山提着灯笼往堂屋走，赵钧跟在后面，膝盖响了一声。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "进来坐，灶上还温着水。"
    "赵钧把油布包搁在桌上，绳结朝里，自己坐在能看见门的那一侧。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "东西我带了，两条链子也带了。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "链子锁谁。"
    $ vn3_focus("zhaojun", "confident")  # asset-inject:focus
    zhaojun "到了地方你自然看得见。"
    "霍山没再问，往灶膛里添了根柴，火光照亮他掌垫上的坛灰印子。"
    "沈锋在院门口站了一会儿，进来时把斗笠挂在门边的木钉上。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "链子搁堂柱边，别靠门。"
    "赵钧起身，把两条锁链搬到堂柱边靠好，铁环相碰，闷响两下。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "捕衙的东西，用完我要点数收回。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "记下了。"
    "霍山端来三碗温水，碗放在桌上，自己那碗转了半圈才端起来。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "后院那口窖，白天我没动过盖。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "盖上的灰我看过了，齐的。"
    "沈锋端起碗，喝了一口，把碗放回原位，碗沿对着门。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "对街那位，寅时前别让他出门。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "车马店留了人盯，门缝一开我就知道。"
    "灯笼挂回檐下，风一过，檐影在桌面晃了一下又停住。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "要是窖里没人，这条链子岂不是白背一夜。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "背一夜不亏，背空了我认。"
    "沈锋把腰刀解下来，横搁在膝上，刀尖朝门。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "人不来，东西也会来。"
    "赵钧摸了一下腰牌，又把手放回桌沿，掌垫压在木头上一息才收回。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "官物出手有数目，两条链，一把锁，我记了底。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "记底好，回头归了档，两清。"
    "赵钧抬眼看了他一下，没接话，往碗里添了点水。"
    "后院那口窖口的盖压着半块砖，砖上灰没动过。"
    "沈锋拿起桌上油布包掂了掂，又放回原处，绳结朝里没变。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "里头是卷子。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "说书的要看，得等画押落了。"
    "远处长街传来一声梆子，隔了两息，又是一声。"
    "霍山起身吹了吹灯芯，屋里暗下半截，只剩檐下灯笼一线光。"
    "三人都没再说话，各人守着各人那碗水。"
    "对街车马店的门缝里透出一点昏光，光后有影子过了一趟，又退回去。"
    "赵钧坐直了些，手搭在桌沿，没去看门。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "常趟的，伙计查夜。"
    "影子退回门缝后，那一线昏光重新稳住了。"
    "檐下灯笼晃了两晃，烛油顺着边沿淌下来一滴，凝在铁盘里。"
    "沈锋把膝上的腰刀横正，刀鞘贴着桌腿。"
    "霍山收拾了三只空碗，摞在一起，轻手轻脚端进灶间。"
    "赵钧从怀里摸出一张折好的纸，展开看了一眼，又折回去勒了三道。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "卷子页脚我注了个补字，今晚过后还得多一页。"
    $ vn3_focus("shenfeng", "confident")  # asset-inject:focus
    shenfeng "补哪一页，寅时后自然知道。"
    "两人都没再开口，屋里只剩灶膛里柴火偶尔的一声轻响。"
    "赵钧把油布包挪到自己左手边，右手空出来，垂在桌沿。"
    "后院砖堆的影子被灯笼拉长，一直铺到窖口那半块砖前。"
    "街尾传来头遍鸡叫，声音很短，被风掐断了尾。"
    "霍山从灶间出来，站到窗边，往对街看。"
    "外柜后门开了半扇，门轴响了一声，停了两息，又合上了。"
    "门缝里没透灯，合上之后，那扇门跟一堵墙一样黑。"
    "赵钧摸了腰牌，掌垫压在刀柄上，两息才松开。"
    "两条锁链靠在堂柱边，铁环垂在最下一截环，没再响。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "我记下了，寅时三刻，门开半扇又合上。"
    "账房里点着一盏油灯，灯芯结了个花，火苗矮下去半截。"
    "赵钧把油布包搁在桌上，绳结死扣，他没解，先掀开一角看了看。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "东西齐了，就差一个画押。"
    "独眼旧同袍在门边站着，先看了一眼后窗，再看了一眼退路，才在条凳上坐下。"
    "他坐下之前冲赵钧抱了抱拳，只抬到胸口。"
    scout "捕头，我口供昨晚口述过了，差签字画押。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "差画押，卷子就归不了档。"
    "赵钧从油布包里抽出案卷，折好，用麻绳勒了三道，摊在灯下。"
    "纸页发黄，页脚有一行小注，写着一个补字。"
    "沈锋进来，斗笠推了半寸，坐下时条凳没响。"
    "他把腰刀解下来，搁在桌角，刀尖朝内。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "画押的事，他自己拿主意。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "我不过来，卷子空着这一页。"
    "油灯的花挑开了，火苗立起来，照出案卷边角一圈旧水印。"
    "独眼旧同袍盯着那张纸，独眼皮下的旧疤在灯下绷成一条线。"
    scout "沈锋，我押了十年，押的是没画押就不算数。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "看着门口。"
    "沈锋拿袖口擦了擦酒葫芦，擦了两下，搁在桌上，葫芦口对着灯。"
    scout "黑水陂那晚，水里的桩子是四十七根，我数过两遍。"
    scout "天亮后再去数，只剩三十九根，新茬八个，都是齐水面砍的。"
    "赵钧抽出一张空页纸，铺在案卷旁边，提笔蘸了墨。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "桩子四十七根，天亮三十九根，新茬八处，我记上。"
    scout "八处新茬，处处的口子都朝下游斜。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "口子朝下游斜。"
    "笔尖贴着纸面行走，字迹一笔笔落下，墨色在纸边上洇开一点。"
    "独眼旧同袍把碗端平了才喝，喝完把碗扣在条凳上，碗底朝上。"
    scout "我画押。"
    "他把碗底翻开，压住纸角，右手两指蘸了碗底残酒，又伸出左手接赵钧递来的笔。"
    "笔杆在他指节里转了半圈，他按住，落笔。"
    "名字写得不快，一横一竖都到了头。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "画押了。"
    "赵钧把那张纸凑到灯前看了一遍，又对着窗纸透进来的天光看了一遍。"
    "他折好纸，塞进案卷末页，麻绳重新勒了三道，塞回油布包，绳结扣死。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "官物归了档，往后谁想抽这一页，得从我这儿过。"
    "沈锋提壶，给独眼旧同袍续了半碗，不劝，壶放回桌上，壶嘴对着门。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "桩子砍了八根，砍桩的人手上得有船。"
    scout "有船，吃水浅，桨声我追到下游芦荡就断了。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "芦荡到外柜水路，半炷香。"
    "灯芯又结了个花，没人去挑。"
    "独眼旧同袍把碗里的酒喝平，碗端得稳，手不抖。"
    scout "捕头，我口供入卷了，往后传我，对街车马店，柜上留了名。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "记下了。"
    "赵钧摸了一下腰牌，又把油布包往怀里拢了拢。"
    "窗外第二遍鸡叫，比头一遍长，叫到一半停了。"
    "沈锋把桌角的腰刀提起来，挂回腰上，扣扣了，没说话。"
    "独眼旧同袍起身，冲两人抱拳，先走到门边，掀开门帘一角看了一眼街面。"
    "街面上没人，外柜后门那半扇还是黑的。"
    "他出门，脚步往对街去，走了七步就听不见了。"
    "赵钧在案卷上按了按，确认绳结没松，抬头看沈锋。"
    $ vn3_focus("zhaojun", "confident")  # asset-inject:focus
    zhaojun "卷子到了地方你自然看得见。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "老位子，我等着。"
    "灯油见了底，火苗缩成豆大，屋里只剩两道影子贴在墙上。"
    "沈锋吹熄了灯，屋里只剩窗纸透进来的一点灰白。"
    "他把酒葫芦拿袖口擦了一遍，塞回腰后，推门出去。"
    "长街上露水未干，青石缝里洇出深色的一道一道。"
    "一壶春外柜的门板上了三块，缺的那块缝里黑着。"
    "赵钧落后半步，油布包拢在怀里，绳结贴着肋下。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "先去车马店。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "不急。"
    "对街车马店的檐灯还亮着，灯芯剪过，火苗稳。"
    "独眼旧同袍坐在檐下条凳上，碗里酒没动，端平了才搁回桌。"
    "他先看了一眼街两头，再冲两人抱拳，只抬到胸口。"
    scout "沈锋。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "一夜没睡？"
    scout "睡了两个时辰。水路的事，趁还记得，说全。"
    "他从怀里摸出一卷油纸，摊开，纸上炭笔画着水线。"
    scout "黑水陂到陂尾，旧桩二十四根。"
    scout "我走的时候数过，沉了七根，剩十七。"
    scout "上个月路过，新茬有五处，桩头都是新砍的。"
    "赵钧把油布包搁在桌上，解绳扣，解了两下才开。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "新茬在陂哪一段。"
    scout "中段，离塌口三十步内。"
    "赵钧抽出案卷，翻到末页，折好，勒了三道。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "桩子根数你画押，我归档。"
    scout "画押行，得添一句。"
    scout "新茬不是我砍的，也没看见人砍。我只写我看见的。"
    "赵钧摸了一下腰牌，又放下。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "写。"
    "他把案卷推过去，又挡了半边街面，让独眼只给他一人看页。"
    "独眼接过笔，蘸墨，手不抖，一笔一笔落了名。"
    "落完，他把笔搁回砚上，退了半步。"
    scout "画押了，案子我不管。往后谁问，我只说这一张纸上的。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "官物，够了。"
    "他收卷入油布包，绳结扣死，往怀里拢。"
    "沈锋一直没坐，站在檐灯照不到的那半边，斗笠压着眉。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "新茬五处，陂里如今还有人进出。"
    scout "桩头砍口是利斧，两天内的。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "两天。"
    "沈锋拿袖口擦了一下空葫芦，又塞回腰后。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "车马店里还住着别人没有。"
    scout "两间房空着，掌柜的认得我，没多问。"
    "檐灯的火苗晃了一下，街上过来一副挑担的，脚步由远到近。"
    "独眼的独眼先转向担子，看那人走过，才转回来。"
    scout "捕头，天亮前陂口能到吗。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "看水。"
    scout "水我熟。涨到第三级台，得绕东堤。"
    "赵钧膝盖响了一声，在条凳上坐下半边，油布包搁在膝上。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "你头前走，我跟到陂口。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "我走水边。"
    "独眼抱拳，起身先看了一眼街尾，再迈步。"
    "赵钧没跟着立刻走，把案卷隔着油布又按了一遍。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "沈爷，卷子里的名字，到了地方再对。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "对几个。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "该搁的地方，一个不少。"
    "东边天上灰白往白里退，外柜缺的那块门板缝里透出一点灯影。"
    "沈锋先走，脚步贴着檐下阴影，走十步并成五步的响。"
    "赵钧起身，膝盖又响一声，提了提油布包，跟上去。"
    "檐灯没吹，火苗在两人身后晃了两下，稳住。"
    jump vn10_ch21

# ---------- Ch21 ----------
label vn10_ch21:
    $ vn3_bgm("tension")
    scene bg vn10_da_tang_xi_jiao_san_zuo  # asset-inject:bg
    # CG: CG22《换刀》：并肩，刃口对刃口，背靠背（沈锋、霍山）
    "酉时的梆子从街口敲到第三下，沈锋把酒葫芦擦完最后一遍，收进袖口。"
    $ vn3_focus("shenfeng", "angry")  # asset-inject:focus
    shenfeng "到点了。"
    "霍山的重刀还横在桌上，刀尖对着自己胸口，他没去动它。"
    $ vn3_focus("huojun", "angry")  # asset-inject:focus
    huojun "门外七个人，廊下两个，后巷还有脚步。"
    $ vn3_focus("shenfeng", "sad")  # asset-inject:focus
    shenfeng "后巷走不通。"
    "宋青把柜台里那半壶残酒提出来，搁在账桌边上，自己退到门闩旁。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "沈爷，闩要不要落。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "不落，让他推。"
    "门板被推开的声很沉，油灯的火苗歪了一下又立直。"
    "铁掌柜先进来，围裙角搭在手上，右眼的疤在灯下颜色深。"
    $ vn3_focus("qiantong", "angry")  # asset-inject:focus
    qiantong "沈爷，时候到了，柜上要清账。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "清吧。"
    $ vn3_focus("qiantong", "sad")  # asset-inject:focus
    qiantong "外客一位，久坐十年，今夜销号。"
    "廊下铁棍点地两下，先试了试地面，打手们鱼贯进来，站成两排。"
    "领头的虎把门闩位置扫了一眼，棍尾压在脚边，没看霍山的刀。"
    thug "沈爷，借一步。"
    $ vn3_focus("huojun", "sad")  # asset-inject:focus
    huojun "他一步也不挪。"
    "铁掌柜的手在围裙口袋上按了两回，没掏东西，只把笑放深了两分。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "霍爷，这是柜上的事，外人掺进去，账就难算了。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长的账，就在这本里。"
    "街面上忽然响起锁链拖地的声音，一声一顿，靠过来。"
    "赵钧站在门口，油布包拢在怀里，绳结扣得死紧，捕快服下摆沾着泥。"
    $ vn3_focus("zhaojun", "angry")  # asset-inject:focus
    zhaojun "柜上清账，捕衙到了，先让我看一本。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "捕头说笑了，柜上的账，不归捕衙看。"
    "赵钧没接话，摸出腰牌，拍在账桌桌面上，木面震得油灯架晃了晃。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "青隘捕衙，赵钧，黑水陂旧案，今夜归档。"
    "铁掌柜的算盘珠子被他拨了一颗，又停住，围裙角在手上绕了一圈。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "赵钧，十年前那张牌，您搁下的地方我记着。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "搁下的东西，今夜我拿回来了。"
    "廊下打手们的棍梢齐齐压低，握法换过，铁头斜指门口的锁链。"
    thug "官面的，这是柜上的地界。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "地界归掌柜的，人归捕衙。"
    "宋青的手搭上门闩，从里面落了闩，门在打手们身后合死。"
    "后账房那边有人撬窗，木板裂了一根，沈锋的耳朵朝那边偏了半寸。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "里面也到了。"
    "霍山把重刀从桌上提起来归手，刀背朝外，往前棚走了两步。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "里外一起收，掌柜的，你站中间。"
    "铁掌柜退到账桌后，账本从桌角往怀里挪了半寸，另一只手掀开火盆的盖。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "几位，账烧了就清了，谁都省事。"
    "他把账本往火盆里一送，纸角先卷起来，火舌舔上封皮。"
    "宋青从门边蹿出去，半条木凳踹翻，人在火盆前跪倒，两只手直接插进火里。"
    "账本被拽出来时只剩大半，火星子溅上他的手背，他拿围裙带子把书缠住。"
    "沈锋的刀出了半鞘，刀背磕开当先一棍，铁棍弹上房梁，灰落了一层。"
    call vn10_cg_mount_cg22  # CG 挂载: cg22
    "霍山的重刀横扫，两个打手退到廊柱后，半步不再进。"
    "赵钧抖开锁链，缠住一个想往厨房跑的，链条收紧，人跪在地上。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "归档的，一个也不许少。"
    "铁掌柜的手按在围裙口袋上，这回掏出来的不是账，是一把反握的菜刀。"
    "赵钧的掌垫压上刀柄，压了两息才松开，油布包换到左手。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "掌柜的，柜上记着吧，今夜这一笔，捕衙也要记。"
    "宋青从火盆边上爬起来，把烧焦的账本递过去，末页缺了半角，戳记还认得出。"
    "赵钧翻开末页，就着灯看了半晌，从怀里摸出笔，在页脚注了一个字。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "补。"
    "他把那页折好，勒了三道，拆下线，和过所存根一起塞进油布包，绳结扣死。"
    "前棚那边先响了一棍，门闩被扫下来的声音传进账房。"
    "霍山没缺的那只耳朵先转过去，人跟着站起身。"
    "沈锋推门出去，长廊下站着六个虎纹短打，铁棍一根挨一根立在脚边。"
    "为首那根铁棍梢点了点地，点了两下。"
    "油灯架不知什么时候被推到了前棚檐下，光把廊下的影子拉长。"
    "赵钧站到廊子正中，把腰牌从怀里摸出来，拍在灯架底座上。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "捕衙的。都看清楚了。"
    "棍梢停在半空，六个打手的脚没有动，握棍的手换了换。"
    "为首的打手把棍尾压回脚边。"
    thug "掌柜的吩咐过，卯时到点，馆子归柜上。"
    $ vn3_focus("zhaojun", "confident")  # asset-inject:focus
    zhaojun "卯时还有两个时辰。到了地方你自然看得见。"
    "打手不接话，退了半步，等。"
    "铁掌柜从柜台后走出来，一边走一边提围裙角擦手。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷说笑了，捕衙的东西搁在灯架上，算哪门的公事。"
    "赵钧把腰牌收回怀里，油布包往怀里拢了拢，绳结扣死。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "腰牌在这儿摆着，这馆子里的东西，一件一件，官面照单收。"
    "铁掌柜的笑放深了两分，一只手在围裙口袋上按了两回。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "柜上记着。那捕头今夜是留在这里，还是回衙门点卯。"
    "赵钧没答，搬了条凳在前棚坐下，膝盖响了一声。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "我坐到卯时。"
    "沈锋回到老位子，提壶给自己倒了一碗，壶嘴照旧对着门。"
    "角落酒客把碗挪了挪，人往墙根缩了半寸，没走。"
    "廊下的打手挨着柱子坐了一溜，棍不离手，铁棍尾压在各自脚边。"
    "霍山把九斤刀横回桌面，刀尖朝自己胸口，坐下没喝。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "卯时到点，人从哪儿进来。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "前门灯亮着。后门没人看。"
    "沈锋拿袖口擦了擦空葫芦，擦了两下。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "后门能撑多久，卯时前得算出来。"
    "赵钧在前棚接了话，没回头。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "官面只管到卯时。卯时一到，该搁的地方，一样不搁在这儿。"
    "宋青蹲在火盆边，把烧剩的账本残页一张一张捡出来，压在灯座底下。"
    "铁掌柜退回柜台后，算盘珠子拨了两下，手停在框沿上。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "柜上添一笔，外客一，久坐。"
    "打手里有一个抬头看了一眼后门的方向，又低下头去。"
    "沈锋顺着那一眼扫过去，后门那条过道黑着，门板缝里没有光。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "霍山，后门的门轴三天前上过油。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "上油的门，推起来不出声。"
    "霍山的拇指按了按领口铜扣，松开。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我去撑。你算时间。"
    "沈锋把壶把转回自己手边，碗空了，没再倒。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "卯时前半炷香，你从后头回来。撑不过，就吹灯。"
    "廊下为首的打手站起来，棍梢在柱子上点了点。"
    thug "掌柜的，卯时的规矩，兄弟们先占前门。"
    "铁掌柜拨完最后一颗算盘珠。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "记下了。看门的，把前门板落了。"
    "看门伙计应了一声，往门口去，门板落下，插销插进槽里。"
    "赵钧坐着没动，把油布包搁在膝上，两只掌垫压着包角。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "灯别吹。官物照单收，收完天也亮了。"
    "铁掌柜把账本往怀里挪了半寸，笑不动了。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "捕头坐得住，柜上陪。"
    "沈锋抬眼看了看窗棂外的天色，黑得看不出更次。"
    "霍山起身拎起九斤刀，没缺的耳朵扫了一遍堂子，往后门过道走。"
    "沈锋竖起三根指头，冲他背影比了一下，收拢。"
    "霍山没回头，人没进了过道黑影里。"
    "沈锋重新给自己倒了一碗，这回倒到七分，碗底没搁，先喝了。"
    "赵钧从前棚抬起眼，隔着灯架看了沈锋一眼，又低头去看膝上的油布包。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "后门那头，捕衙也算一脚。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "捕头算几脚，卯时见。"
    "沈锋说完，把碗墩在桌上，指头在碗沿敲了两下，停住。"
    "前门板落定，堂子里的灯油往下走了半指。"
    "沈锋看了一眼灯油，又看了一眼过道口。"
    "卯时前的第一炷香，烧过了小半。"
    "霍山到后门，先伸手推了推门轴，门板没响。"
    "他把九斤刀连鞘横插进门闩槽，刀背抵死，人退后半步看了看。"
    "门板缝里透进一线街风，吹得他缺了角的左耳动了动。"
    "他从怀里摸出那枚旧铜扣，捏在爪垫里按了一下，塞回去。"
    "过道尽头有脚步声，不急，一双，踩得稳。"
    "霍山没拔刀，把肩膀贴上门边那根柱子。"
    "脚步声停在过道口，半晌，退了回去。"
    "霍山重新站到门闩前，用肩膀顶了顶刀背，顶实了。"
    "他低头看了看檐下更漏的水痕，水还差两指没滴完。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "半炷香，够。"
    "他把斗篷下摆掖紧，堵住那一线街风。"
    "门轴不出声，刀背吃住了劲，更漏接着往下滴。"
    "他靠着柱子，两只手拢在袖里，眼睛盯着过道口那一点黑。"
    "水痕又落了一指，过道口的黑没有动过。"
    "霍山伸手抹了一把檐上的水，抹下来的是凉的。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "还剩半指。"
    "他直起身，把九斤刀从门闩槽里提出来半寸，又按回去。"
    "街风从门缝里灌进来，吹得灯芯晃了一下，油星溅在门槛上。"
    "霍山抬爪护住灯，火苗稳住了。"
    "他掂了掂肩上的分量，往门闩那头又顶了一回。"
    "更漏落完最后一指，檐水断了线。"
    "霍山拔出刀，收进鞘里，收刀一声。"
    "他往堂子里走，走得不快，脚步落在青砖上一步一步是实的。"
    "堂子里，赵钧还坐在前棚，油布包压在膝上没挪过地方。"
    "沈锋的碗又空了一回，壶嘴照旧对着门。"
    "前门板缝里透进来的，已经有一线灰白。"
    "铁掌柜从柜台后抬起头，往天窗看了一眼，又低头拨了一颗珠子。"
    "廊下的打手一个一个站起来，铁棍在脚边归了队。"
    "赵钧把油布包往怀里拢了半寸，绳结上的死扣又紧了一回。"
    "他站起身，膝盖响了一声。"
    "廊下脚步声乱起来，靴底蹭着青砖往门口聚。"
    "沈锋拿袖口擦了擦酒葫芦，壶把转了半圈，壶嘴仍旧对着门。"
    "霍山用没缺的耳朵先扫了一圈堂子，重刀横在桌上，刀尖朝着自己胸口。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "来了几个。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "三个。"
    "霍山拇指按了按领口的铜扣，按了两回。"
    "门外马蹄声贴着长街碾过来，蹄铁磕在石板上，一声比一声近。"
    "廊下那盏灯笼被马蹄踩了下去。"
    "竹骨断了一根，纱面塌在马蹄印里。"
    "灯油泼出来，在地上烧开一小片，火苗舔着门槛边的青砖缝。"
    "油味混着烧布的味道灌进门缝。"
    "沈锋的鼻尖动了一下。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "灯油泼得急，人是赶来的。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "赶来的也是来动手的。"
    "赵钧摸了摸腰牌，摸完手放在油布包上没再动。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "官面的东西在这儿，谁进门谁担干系。"
    "没人接这句话。"
    "门板被拍了两下，拍得很重，第三下直接踹在闩上。"
    "门闩没断，门板裂了一条缝，风从缝里挤进来，地上那片火歪了歪。"
    "沈锋起身，把斗笠往前推了半寸。"
    "他走到火边，抬脚把门槛上那半截灯笼骨踢到一边。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "地上有火，进门小心脚下。"
    "门外静了一息。"
    "然后门被整个撞开。"
    "撞门的人先扫了一眼门闩的位置，再扫了一眼柜台后的家伙什。"
    "进门的是个虎，虎纹短打，腰束得紧，臂上旧伤叠着旧伤。"
    "他手里一根铁棍，进门先扫门闩，棍梢在门框上敲了一下。"
    "他站定，棍尾压在脚边，棍梢点了两下地，试了试青砖的实沉。"
    "身后又跟进两个人，一高一矮，都拿着家伙，站进门两边没再往前。"
    "火在地上烧着，打手站在火边那一步，没踩过去，也没退。"
    "沈锋的碗还搁在桌上，壶嘴对着门。"
    thug "沈爷，掌柜的让我来问一声。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "问什么。"
    thug "问爷们这一夜，还坐多久。"
    "沈锋没答，拿袖口又擦了一遍酒葫芦。"
    "打手等了三息，棍梢换了握法，家伙头压低了半寸。"
    thug "掌柜的说，坐得越久，棍越沉。"
    "铁掌柜从柜台后出来，围裙角在爪上擦了一回。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷说笑了，柜上是问个时辰，不是催客。"
    "他一只手在围裙口袋上按了两回。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "打手的工钱柜上记着，动手的账，也归柜上记。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "那就都记上。"
    "霍山把碗墩在桌上，指头敲了两下，停住。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "棍先放下，再说话。"
    "打手手里棍没松。"
    "他往左挪了半步，把身后那个矮个的视线让出来。"
    "地上那片火快烧干了，油底子发黑，烟贴着门槛往堂子里爬。"
    "赵钧站着没动，掌垫压在刀柄上，压了两息才松开。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "门是柜上的，火是你们泼的，账我都看得见。"
    "打手的棍梢抬起来，虚虚点向沈锋的后心方向，又收回去。"
    "沈锋连头都没回。"
    thug "沈爷，我棍上没长眼。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯。"
    "沈锋提壶给自己续了半碗，没劝任何人。"
    "打手前倾的站姿又压低了一分。"
    "棍尾在脚边碾了半圈，碾过一粒碎坛渣。"
    "霍山的爪搭上了桌上的刀鞘。"
    "赵钧的膝盖又响了一声，人往门框那侧挪了半步，把油布包挡在身前。"
    "霍山的拇指按在领口铜扣上，按了两下，没解开。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "掌柜的，你手底下这根棍，是酒馆的规矩还是柜上的账。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷说笑了，看门的拿棍子守门，天经地义。"
    "铁掌柜提围裙角擦了擦手，一只手在围裙口袋上按了两回。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "霍爷要是坐不住，柜上给霍爷留个包间，酒照旧。"
    "霍山把重刀从鞘里抽出半寸，又推了回去。"
    "刀出鞘半寸，堂里那点说话声就矮下去了。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长的名字，你们柜上记在哪一页。"
    "铁掌柜没接这句，转身拨了两颗算盘珠子。"
    "珠子响得又急又乱，他自己也停住了手。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "铁掌柜，官物在此，谁的棍都先搁下。"
    thug "官面的，我听掌柜的。"
    "赵钧摸了摸腰牌，腰牌在掌心里翻了个面。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "棍搁地上，人退到柜台那边去。"
    "打手看了铁掌柜一眼。"
    "铁掌柜把算盘往账本上一扣。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "听着，别冲撞了捕衙的东西。"
    "打手的握法换了，家伙头压低，棍身斜靠到柜台边上。"
    "人退了半步，站姿松了些，耳朵却还朝着西角那张桌。"
    "沈锋把碗底的酒喝净，拿袖口一下一下擦酒葫芦。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "捕头，油布包里那半页，我还没看过。"
    "赵钧把油布包往怀里拢了拢，绳结扣得死紧。"
    $ vn3_focus("zhaojun", "confident")  # asset-inject:focus
    zhaojun "到了地方你自然看得见。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯。"
    "沈锋把葫芦塞好，斗笠往前推了半寸，压住桌角。"
    "霍山的重刀重新横放回桌面，刀尖朝着自己胸口。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "沈锋，你十年前坐这个位子，看的也是这张柜台。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "老位子。"
    "霍山摊开掌看了看，又收拢成拳。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "十年了，我把刀都磨短了三指。"
    "铁掌柜把账本往怀里挪了半寸，笑放深了两分。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "二位爷，堂子里碎了一个坛子，柜上记着，回头一并算。"
    "打手从柜台边直起身，棍梢朝地面点了两下，试了试地的实沉。"
    thug "掌柜的，后门的门闩我方才扫过一眼，没闩死。"
    "铁掌柜的手在围裙口袋上又按了一回，这回按住了没松。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "柜上没叫你说话。"
    "打手退后半步，棍尾压回脚边，不再出声。"
    "赵钧的视线从那根棍挪到铁掌柜按口袋的手上，又落回油布包。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "铁掌柜，你口袋里揣的是什么。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "柜上的钥匙，捕衙也要过问。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "钥匙归了档我再还你。"
    "铁掌柜把口袋口的布按平，布面下有个方方正正的硬角。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷说笑了，钥匙出了掌柜的手，酒馆今夜谁开门。"
    "赵钧没再问，坐下时膝盖又响了一声。"
    "他把油布包搁在膝上，两只宽掌压住包角。"
    "霍山用没缺的那只耳朵朝后门方向扫了一圈，收回来。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "门没闩死，人也没散。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "记下了。"
    "沈锋把空碗倒扣在桌上，碗底还沾着一圈酒渍。"
    "打手站在柜台边，头一回把棍提离了地面，扛上了肩。"
    thug "掌柜的，工钱是这个月柜上支，还是后门那边结。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "闭嘴。"
    "赵钧的掌垫在油布包上按紧，指节把包角捏出了印子。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "这句话，回头到了捕衙，你再答一遍。"
    "打手把棍从肩上取下来，棍尾压在脚边的地上，点了两下。"
    thug "官面的要带走我，先问掌柜的结没结账。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "账在柜上，人在捕衙，两本账。"
    "铁掌柜拨了一下算盘，珠子响了一声就停了。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷说笑了，柜上没这笔账。"
    "他提围裙角擦了擦手，另一只手在口袋上按了两回。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "看门的吃柜上的饭，吃几年，柜上记着。"
    "打手的握法换了，家伙头压低，前倾了半步。"
    "沈锋的斗笠往前推了半寸，压住桌角。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "棍放下。"
    "打手没放，棍梢朝沈锋的手腕虚点了一下。"
    "霍山把碗墩回桌上，指头在碗沿敲了两下，收住。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我九斤的刀还没上桌，你那根棍先急了。"
    "打手退了半步，棍尾还在脚边压着。"
    thug "掌柜的吩咐哪一层，我答哪一层。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "站到门边去。"
    "打手挪到门边，进场时先扫了一眼门闩的位置，靠住了门框。"
    "赵钧把案卷从油布包里抽出来，折好，勒了三道绳。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "官物不沾酒，也不沾柜上的地。"
    "他站起来，膝盖响了一声，侧身挡了半边街面。"
    "他把卷子翻开半页，纸角朝外，戳记冲着沈锋。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "沈爷看半页，够了就点头。"
    "沈锋看戳记，再看纸角，页脚有个小注，写着补字。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "补的这页，谁的手。"
    $ vn3_focus("zhaojun", "confident")  # asset-inject:focus
    zhaojun "到了地方你自然看得见。"
    "沈锋点头，把腰刀连鞘往桌里挪了半寸。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "看着门口。"
    "霍山的拇指按了按领口铜扣，铜扣还在，他把手收拢。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "捕头，卷子里有没有朔州关的册子页。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "有抄的，原件归了档。"
    "铁掌柜把账本往怀里挪了半寸，算盘往柜台里侧推了推。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "霍爷要抄，柜上出纸笔，一文不收。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我要的是原件，不是你柜上的客气。"
    "铁掌柜笑不动了，笑放深了两分，客气回来。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "柜上十年，账面干净，捕衙查过两回。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "查过两回，第三回是我。"
    "赵钧把卷子收回油布包，绳结死扣，包往怀里拢了拢。"
    "街上有脚步声散开，两个鞋底擦地的响，往长街两头去了。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "看门的走了一个，还剩门边那个。"
    "打手在门框边没动，棍尾换了只脚压着。"
    thug "我等掌柜的开口。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "等什么，去后门看着。"
    "打手看了沈锋一眼，又看了赵钧的宽背一眼。"
    "他拎起棍退出门边，脚步压得很轻，听不出这身量。"
    "霍山用没缺的耳朵追着那脚步声，追到后巷方向才收回来。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "往酒窖那边绕的。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "让他绕。"
    "铁掌柜两只手都按在围裙口袋上，按了两回才拿开。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷，老位子的酒钱，今夜柜上不记了。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "记上。"
    "他从袖里摸出钱，压在壶底下，数了三枚。"
    "赵钧站在桌边，油布包的绳结又紧了一遍。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "霍爷，沈爷，卷子过夜，人跟我走一趟。"
    "霍山把重刀提起来，收刀入鞘，一声。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长的案子跟了十年，不差这一夜，差的是你卷子里那页补的。"
    "赵钧摸了摸腰牌，腰牌在，他把手放下。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "那页补的，我重录了十年，今晚就摊给你们看。"
    "沈锋把酒葫芦拿袖口擦了一下，塞回腰后。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "走。"
    "铁掌柜立在柜台后，账本抱在怀里，看着三个人往门口去。"
    "门外的长街只剩风声，灯影在地上晃。"
    "赵钧先跨出门槛，油布包勒着三道绳，贴在肋下。"
    "霍山跟出去，重刀横在肘弯，刀尖朝自己胸口。"
    "沈锋最后走，到门口停了半息，回头看了一眼柜台。"
    "铁掌柜把算盘珠子逐颗拨回原位，手在框沿上收住。"
    jump vn10_ch22

# ---------- Ch22 ----------
label vn10_ch22:
    $ vn3_bgm("suspense")
    scene bg vn10_da_tang_xi_jiao_san_zuo  # asset-inject:bg
    # CG: CG23《真相一页》：卷宗口供合上，递信人是柜上旧人（赵钧、苏三）
    "后门板闩被人从外拍了两下，又拍两下。"
    "沈锋把酒葫芦搁回桌上，葫芦底压着没数完的铜钱。"
    "霍山先一步起身，重刀还横在桌面，刀尖朝着自己胸口。"
    $ vn3_focus("huojun", "sad")  # asset-inject:focus
    huojun "来了几个。"
    $ vn3_focus("shenfeng", "angry")  # asset-inject:focus
    shenfeng "嗯。"
    "沈锋侧耳听了半息，右爪按上腰刀柄。"
    "门外脚步声不齐，四副，最重的那个拖步。"
    "霍山用没缺的左耳又扫了一遍堂子，金眼落在后门方向。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "沈锋，站法你说，还是我说。"
    $ vn3_focus("shenfeng", "sad")  # asset-inject:focus
    shenfeng "你重，你前。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "十年来头一回，你肯让我站前。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "省你嘴。"
    "宋青从柜台后绕出来，短刀出到半鞘，又自己按了回去。"
    $ vn3_focus("songqing", "angry")  # asset-inject:focus
    songqing "师父，我先挡门。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "退后。"
    "宋青尾巴竖成一根棍，站着没动。"
    $ vn3_focus("songqing", "sad")  # asset-inject:focus
    songqing "那你拿什么。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "腰刀够了。"
    "霍山拇指按了一下领口铜扣，伸手把重刀拎起来。"
    "九斤的刀离桌，桌腿轻响了一声。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "宋青，你师父那把刀，你替他递稳。"
    "宋青走过去，双手捧起桌上的旧腰刀，连鞘递到沈锋爪里。"
    "沈锋接刀，拇指抹过鞘口那道旧豁，挂回腰侧。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "徒弟。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "在。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "你的短刀呢。"
    "宋青把短刀整个抽出来，看了半息，又插回鞘。"
    "他转身抱起柜台边一条长凳，凳脚磕在地上。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "我拿这个。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "凳子打人，比刀沉。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "月底见真章。"
    "长凳腿上有一道新磕的白痕，木头茬还翘着。"
    "宋青抱凳的手挪了挪，指腹蹭过那道痕。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "昨天搬坛磕的，不碍事。"
    "沈锋没接话，斗笠往前推了半寸，压住桌角。"
    "霍山走到沈锋左前半步，重刀斜提，刀背朝外。"
    "沈锋跟上，站进他右后方，两个人肩挨肩卡住一道。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "就这么站。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "你挡大的，我看缝。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "十年前你不说这句。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "十年前你没这身肉。"
    "霍山笑了一声，咳了半下，把重刀往下沉了沉。"
    "门板又被拍了一记，这回是掌根，闷的。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，后门还是前头。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "后门。前头留给掌柜的关门。"
    "宋青把条凳横过来抱在身前，凳腿朝外，站到两人斜后。"
    "凳面上还搁着半块擦桌的布，他抖下去，布落在地上。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "小子，别抖布，抖你自己那口气。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "我口气稳。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "尾巴没稳。"
    "宋青的尾巴僵了僵，慢慢压下去半寸。"
    "沈锋抽出腰刀半寸又推回，听门外的脚步挪到了门缝正中。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "四个。拖步那个在右。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "右归我。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯。"
    "霍山左手摊开掌看了看，五指收拢，握回刀柄。"
    "宋青抱凳往前挪了半步，凳腿在青砖上又磕出一记轻响。"
    "沈锋旧腰刀出鞘一寸，刃口在灯下没反光，是磨旧的。"
    "门闩外的手，开始往上抬。"
    "沈锋和霍山同时沉了半寸重心，肩还是挨着肩。"
    "门闩咯的一声，往上抬了半指。"
    "沈锋把刀推回鞘里，只留一寸在外。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "先别拔。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "门外四个，拔了也是四个。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "门板厚。"
    "门闩又被抬了一下，这回停住，没落回去。"
    "门外有人换了口气，拖步那个挪到右边窗根底下。"
    "窗纸外透进一条人影，压得很低。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，窗没闩。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "别过去。"
    "宋青抱着条凳退回半步，凳腿又在砖上磕了一下。"
    "他把凳子放下，短刀出半鞘，自己又按回去。"
    "霍山的重刀横在桌面，刀尖对着自己胸口，他没去动它。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "沈锋。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你那把刀，磨成这样了。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "够用。"
    "门外的人开始推门，门板压着闩，吱出一道长音。"
    "沈锋抬起左爪，按在门闩上，往下压了压。"
    "闩落回槽里，门板外的推力停了一息。"
    thug "里头的，外柜的账，出来认了，人不为难人。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "嗓子不错。"
    "宋青的尾巴又竖起来，直成一根棍。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，是白天巷子里那个铁棍。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "几个。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "声音像，不敢认。"
    "窗根底下那条影子动了动，贴着窗缝往里瞧。"
    "霍山一步过去，掌垫拍在窗纸正中。"
    "纸面凹进去一块，外头的影子缩回去，撞翻了窗根的水缸盖。"
    "木头盖子滚了两圈，停在砖缝里。"
    thug "动手吧。"
    "门闩被撞得跳起来，落下，又跳起来。"
    "第二下，闩跳得更高，门框上头的灰簌簌往下掉。"
    "霍山把重刀从桌上提起来，九斤的刀在他爪里没出声。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我数三下。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "数什么。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "数他们还剩几下。"
    "第三下撞门，闩没断，闩槽脱了半边。"
    "门板歪进来一道缝，缝里塞进来半根铁棍的尖。"
    "沈锋的腰刀出鞘，往前送，铁棍当的一声掉在门槛外。"
    "外头有人骂了半句，嗓子哑下去。"
    "宋青把条凳横过来，挡在沈锋左前，自己半蹲在后头。"
    "霍山反手把关着的窗一掌推开，人先出去半步，又退回来，占住窗框。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "窗是我先开的。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "门归我。"
    "门板被整个人撞开，撞进来一个持棍的，肩膀先进，头没进来。"
    "沈锋刀背拍在他肩窝上，那人半边身子矮下去，棍拖在地上。"
    "宋青的凳腿抡出去，磕在那人后膝，人跪进门槛里。"
    "外头剩下两个，脚步散了，一个往右，一个往门缝里探头。"
    "霍山从窗框跨出去，落在后巷里，落地没响。"
    "巷子里一声闷响，再一声，拖步那个的影子贴墙滑下去。"
    "门缝探头那个看见霍山站在巷口，转身要跑。"
    "宋青的短刀这回出了全鞘，横身挡在门口。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "站住。"
    "那人站住了，棍横在身前，棍尖在抖。"
    "霍山从巷口走回来，重刀拖在地上，九斤的刀尖划着青砖。"
    "他走到那人跟前，停了一步远，刀尖抬起，指向那人握棍的手。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "棍放下。"
    "棍落地的声音比门闩还响。"
    "那人退了两步，撞在墙根，耳朵贴着墙往下溜。"
    "沈锋把门槛里跪着的那个用刀背点了点，让他自己往外爬。"
    "两个都爬出去了，巷子里只剩缸盖和铁棍。"
    "沈锋收刀入鞘，回头看霍山。"
    "霍山把重刀横过来，刀尖朝着巷口的方向，跟沈锋的刀鞘同一个朝向。"
    "他盯着那个方向看了两息，拇指按了按领口的铜扣。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "四个，倒得干净。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "拖步那个没死。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我留了手。"
    "宋青把条凳搬回桌边，凳腿上磕出两道新口子，他用拇指蹭了蹭。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，铁棍还在门槛外。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "拿进来，压壶底下。"
    "宋青把铁棍拖进来，棍身上的锈蹭了他一袖子灰。"
    "他把棍子横放在桌角，壶底压住棍头。"
    "霍山的耳朵扫了一圈门和窗，没缺的那只先转了半圈。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "巷口没人了。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "记下了。"
    if flag_伤线归刀:
        "刀已回腰，沈锋站位稳，护着门闩；旧伤这条线归在刀上，不泄力。"
    else:
        "刀未归腰，沈锋旧伤牵在臂上，挡门时半边身子发沉。"
    "沈锋把腰刀搁回桌面，刀尖朝内，还是那个老放法。"
    "霍山的重刀也搁回去，刀尖对着自己胸口。"
    "两把刀在桌上，一左一右，都没指向对方。"
    "宋青把门闩扶回槽里，用手掌压了压，闩不动了。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "霍爷，方才巷子里那两下，我听见了。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "听见什么。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "没喊人，就闷响。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "闷响省事。"
    "沈锋从怀里摸出酒葫芦，拿袖口一下一下擦葫芦嘴。"
    "他提壶给霍山倒了一碗，碗空着，他没劝。"
    "壶把转向自己，壶嘴对着门。"
    "霍山端碗，指头在碗沿敲了两下，停住，喝了。"
    "门闩在槽里，铁棍在壶底，巷子黑着。"
    "宋青的短刀又出了半鞘，他盯着门闩看，尾巴竖成一根棍。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，我拿这把守侧门。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "递出来。"
    "宋青愣了一下，横身挡在沈锋桌前。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，你手上没刀。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "我眼睛还在。递出来。"
    "宋青把短刀从腰侧抽出来，连鞘一起横着递过去。"
    "刀柄上缠的布条磨得发白，绳结头是硬的。"
    "沈锋接了，先看鞘口，再看刀柄缠布，然后连鞘压在自己手边桌面上，刀尖朝内。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，那你使什么。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "条凳。"
    "宋青转身去墙角拖条凳，凳腿在地砖上刮出一道长响。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "慢着。"
    "霍山把碗墩回桌上，金眼扫过那条凳。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "凳子腿短了一截。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "上个月磕的，还结实。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "结实就行。"
    "宋青抱着条凳走向侧门，走得慢，凳腿离地半寸。"
    "他把凳横在门板与桌角之间，自己半蹲在凳后，一只手按凳面，一只手空着。"
    "沈锋的尾巴没动，吻部朝门闩那边偏了偏。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "门闩撑不了多久。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "那我顶在门闩后头，来人先撞凳子腿。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "看着门口。"
    "苏三从说书台那边过来，折扇在爪里开着，扇面冲下。"
    $ vn3_focus("sujingyan", "angry")  # asset-inject:focus
    sujingyan "沈爷，霍爷，苏某这台上还有一盏灯亮着。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "留着。"
    $ vn3_focus("sujingyan", "sad")  # asset-inject:focus
    sujingyan "灯亮着，外头看得见台上有人。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "看得见才好。"
    "苏三的扇子合上了，尾尖拍子乱了半息。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "那苏某退到台边，替二位报个数。"
    "他退到说书台边，把折扇插回腰后，醒木拿到爪里掂了掂。"
    "醒木底面朝上，他没敲。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "侧门一个，正门一个，后巷那头还没数。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "后巷我看过，闷响那两个躺着。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "躺着的不算数，站着的才算。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "这话在理。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "苏某从台下人口里学来的规矩，报数报活的。"
    "霍山笑了，笑到一半咳了一声，拇指按在领口铜扣上。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "狐先生，你这行当，嘴比刀快。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "苏某这行当，嘴快是为了不用刀。"
    "沈锋没插话，拿袖口又擦了一遍酒葫芦嘴，擦完把葫芦搁在壶旁边。"
    "宋青在侧门后头探出半个头。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，苏先生，要不我还是过来守正门。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "守你的门。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "侧门这半天没动静。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "没动静就对了。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "……哦。"
    "宋青缩回去，两只手都按在凳面上，尾巴从凳腿边收回来。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "沈爷，苏某报数了。侧门，一个，姓宋，手持条凳。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "苏先生，我这就一个人。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "所以说条凳算一个。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "算两个，凳子腿短，结实。"
    "宋青的尾巴从凳边翘起来，又被他自己压下去。"
    "苏三退到台沿，爪里醒木掂了两下，侧身把台上一盏灯芯挑亮半分。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "正门两个，沈爷，霍爷，苏某算半个，醒木一把。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "半个怎么算。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "苏某不会刀，醒木砸得过灯，砸不过人。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "砸得过灯就够用。"
    "门外长街上有人走过，脚步声两下，停了，又两下，远了。"
    "宋青在凳后头绷直了背，耳朵朝门板压过去。"
    "脚步声没回来。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，走了。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "走的不算。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "那什么算。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "撞门的算。"
    "沈锋把连鞘短刀往自己手边挪了一寸，刀尖还是朝内。"
    "苏三的爪停在醒木上，没敲。"
    "侧门的门板外头，风把什么薄东西刮得贴上门缝，又掉了。"
    "宋青半蹲着，一只手按凳面，凳腿底下压着半片枯叶。"
    "壶嘴对着门，碗空着，醒木没响。"
    "门缝外那片薄东西又贴上来一回，贴了半息，掉了。"
    "沈锋抬爪，霍山的手掌先压在门闩上。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我去看。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "等它贴第三回。"
    "屋里的灯芯爆了一下，苏三伸手把灯罩扶正。"
    "宋青的短刀出了半鞘，又自己按回去，绳子头缠在腕上两道。"
    "门外薄东西第三次贴上门缝。"
    "霍山把重刀从桌面提起来，刀背朝外，拉开一条门缝。"
    "一张折了两折的纸条飘进来，落在门槛上。"
    "霍山用刀尖挑起来，没用手碰。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "没署名。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "先看纸角。"
    "沈锋接过纸条，凑到灯下，先翻纸角，再看墨色。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "账房用的竹纸，墨是新磨的。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "写的什么。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "一个丑字，两笔。"
    "宋青凑过去看，尾巴竖成一根棍。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "丑字是什么意思。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "说咱们丑。"
    "霍山痛的时候反而笑了一下，随即咳了半声，用领口铜扣那侧的肩挡了挡。"
    "沈锋把纸条折回原样，压在壶底下。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "压着。谁来问，翻出来给他看。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "为何不留着当证据。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "留着它就只此一张。"
    "苏三把折扇合上，放在醒木旁边，扇骨对齐。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "列位，苏某那本话本，上月收了定钱。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "谁给的。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "经手的是一壶春外柜的一个伙计，没露脸，是柜上的旧人。"
    call vn10_cg_mount_cg23  # CG 挂载: cg23
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "定钱多少。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "二十钱，用红纸包的，纸还在袖里。"
    "他从袖中摸出那方红纸，摊在桌角，包角叠了四折。"
    "霍山的拇指在红纸边捻了一下，抬眼。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "这纸是官柜包封用的，市面上买不着。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "苏某也才想明白这一层。"
    "宋青把木牌从衣襟里按了按，绳子绕两道，没说话。"
    "沈锋提起壶，给霍山那碗倒满，壶嘴转回对着门。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "喝。"
    "霍山端碗喝了，碗墩回桌上，指头敲两下停住。"
    $ vn3_focus("huojun", "angry")  # asset-inject:focus
    huojun "沈锋。丑字两笔，不是骂人。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "不急。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "是记数。他们头一回递话用了几笔。"
    "沈锋翻过压在壶底的纸条，对着灯又看了一遍纸角。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "戳记没了。头一回有半个火漆印。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "换了手。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "换了手。"
    "宋青横身挪到侧门前，耳朵贴着门板。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "巷子里有车轱辘声，两副。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "几更天。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "刚过二更。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "车不进后巷。叫开门的才算。"
    "霍山把重刀横放回桌面，刀尖朝自己胸口，坐回去。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "那我把刀摆正，等着。"
    "苏三把醒木往自己手边收了半寸，折扇的裂骨茬口对着灯照了照。"
    "灯花又爆了一回，宋青把凳面底下那半片枯叶捻出来，捏碎了。"
    "壶嘴对着门，两碗酒，一碗空着，纸条压在壶底。"
    "门外车轱辘声停了。"
    "门板外有人叩门，叩了一阵停下，隔了片刻又叩。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，敲门的。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "几副脚步。"
    "宋青把耳朵贴回门板，尾巴竖成一根棍。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "两副，一副在车边没动。"
    "沈锋拿袖口擦了擦酒葫芦，把葫芦搁在碗旁边。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "开门。"
    "宋青拔了门闩，横身先站进门框，才让开半边。"
    "进来的是个成年雄性獾，持铁棍，肩上落着巷子里的灰，棍头拖在门槛上磕了一下。"
    thug "一壶春外柜送话，柜上要那半页账。"
    "霍山的碗墩在桌上，指头敲了两下停住。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "账在我这。人站在门里，话留下，人可以走。"
    thug "柜上还问一句，霍爷过所上写的是过路，还是住下。"
    "沈锋提壶，往那只空碗里倒酒，倒到七分停手。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "喝完再回话。"
    "那獾看看碗，没接，铁棍换了只手拄地。"
    thug "霍爷，柜上等不了三更。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我等的也不是三更。"
    "宋青的短刀出半鞘，自己又按了回去，手没离开柄。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "门外的车没走，辕马在倒退。"
    "沈锋把壶嘴又拨正，对着门，壶把转向自己。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "棍放下再说话。"
    "那獾把铁棍靠到门边，摊开两只掌看了看，收拢。"
    thug "话带到。柜上只问一件事，铜扣认不认得。"
    "霍山拇指按上领口铜扣，按住没动。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "认得。那是我兄长的东西。"
    thug "柜上说，认得就好办，半页账换一个下落。"
    "灯花爆了一声，苏三的折扇在爪里合上了。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "列位听真，这话本编到这一折，苏某还没拿到尾款。"
    thug "说书的闭嘴。"
    "宋青抢上半步，横在说书台前，尾巴扫过台沿。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "他是我师父的朋友，有话冲我说。"
    "那獾没看他，眼睛落在壶底压着的那张纸上。"
    thug "沈爷，柜上说了，纸不必还，抄一份也成。"
    "沈锋把纸条从壶底抽出来，看戳记，再看纸角，折了两折收回袖里。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "抄不成。戳是柜上的戳，纸角缺的正是要害。"
    thug "那只能请霍爷移步，车就停在巷口。"
    "霍山笑了一声，咳了半下，把碗里的酒一口喝干。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "九斤的刀，你那车坐不下。"
    thug "柜上备了两副车。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "话带到了，棍拿走。"
    "沈锋把两只碗摞起来，空的那只压在钱上，钱推到桌角。"
    thug "沈爷这是逐客。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "是结账。酒钱在碗底下，多的是跑腿钱。"
    "那獾抓起门边的铁棍，棍头在门槛上又磕了一下，退出门去。"
    "门闩落回槽里，宋青的手还按在闩上没松。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "车轱辘响了，往巷口去了。"
    "霍山把重刀重新解下来横放桌面，刀尖还是朝自己胸口。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "三更之前还会来一回。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯。这回换敲门的。"
    "苏三把折扇的裂骨茬口又对灯照了照，收进袖中，醒木放回手边。"
    "壶里的酒浅了半截，沈锋提壶掂了掂，把最后一点倒进自己那只碗。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "宋青，后门上双闩。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "记下了，月底见真章。"
    "人退出去后，沈锋才把压了一晚的话说给霍山。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "当年卖路给北门溃兵、雇人下手的，是柜上铁掌柜钱通；递信的是柜上旧人。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你呢。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "我是过所保人，明知路险没拦住，藏卷十年；这是我的旧错，不替他分。"
    "宋青绕到柜台后取了备用油灯，经过桌边时把师父空了的葫芦摆正，葫芦口朝里。"
    "巷子里彻底没了车声，只剩灯花一声接一声地爆。"
    jump vn10_ch23

# ---------- Ch23 ----------
label vn10_ch23:
    $ vn3_bgm("night")
    scene bg vn10_da_tang_xi_jiao_san_zuo  # asset-inject:bg
    # CG: CG24《醉话》：灯灭半间对坐，酒碗翻倒，坐了一夜（沈锋、霍山）
    "堂上灯还剩六盏，油捻子烧到半截。"
    "虎纹短打先进门，铁棍梢点了两下地。"
    thug "沈爷，掌柜的叫我送句话。"
    "沈锋站在柜台边，刀背朝下，没抬手。"
    "铁掌柜跟在后头进来，袍角沾了门外的浮土。"
    $ vn3_focus("qiantong", "angry")  # asset-inject:focus
    qiantong "字据今夜得改个写法，沈爷给个方便。"
    "角落那张桌的筷子停在碟沿，咸豆没动。"
    "宋青从说书台侧绕下来，站到柜台与桌椅之间。"
    "看门伙计把门拉开半扇，又掩上，人退回门框边。"
    $ vn3_focus("sujingyan", "angry")  # asset-inject:focus
    sujingyan "列位，今晚这折说不到头了。"
    "折扇在狐爪里开了一半，又合上。"
    "尾尖在袍摆下拍了两下，乱了半息。"
    "霍山从账房门里出来，肩上还搭着半卷账页。"
    $ vn3_focus("huojun", "angry")  # asset-inject:focus
    huojun "柜上没有新字据。"
    $ vn3_focus("qiantong", "sad")  # asset-inject:focus
    qiantong "那就换个写法，血按的也算数。"
    "持棍的让了半步，棍尾压在脚边。"
    "他身后又进来三个，短打腰束，两人拎着短棍。"
    "沈锋把刀横到柜面上，刀鞘不摘。"
    $ vn3_focus("shenfeng", "angry")  # asset-inject:focus
    shenfeng "铁掌柜，堂上还有客人。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "客人喝完就该走了。"
    "角落酒客低头捻了一粒咸豆，没接话。"
    "苏三在说书台上，醒木搁在案角。"
    "他离台两步，走到最近那盏灯的灯架边。"
    "折扇彻底合上，插进腰后。"
    "醒木提起来，对灯座砸下去。"
    "灯罩落地，油泼在青砖上，火苗缩成一豆，灭了。"
    "半间堂口暗下来，剩三盏灯的光。"
    "虎纹打手先出棍，棍梢点向沈锋手腕。"
    "沈锋刀鞘上架，反手一磕，棍头撞上柜台角。"
    "宋青抄起桌上一只空碗砸过去，碗没碎，人贴上去。"
    "霍山把账页甩在柜上，抄起条凳横在身前。"
    "角落酒客端着酒碗起身，绕到自己桌后，搬起一只囫囵酒坛。"
    "他一只手数着门边人数，一只手把坛口对准门侧。"
    "看门伙计解下缠闩的麻绳，一截缠上桌腿，勒紧打结。"
    fv_spk_001 "门落了。"
    "门闩落进槽里，门轴上过油，没响。"
    "虎纹打手换握法，家伙头压低，棍尾扫向脚踝。"
    "沈锋退半步，鞘尾点地，人矮下去躲过那一扫。"
    "第二根短棍从侧面来，霍山条凳横挡，凳腿断了根。"
    "苏三把醒木再举，这回砸向第二盏灯。"
    "醒木裂成两半，半块飞出去，灯灭了第二盏。"
    "剩下那半块攥在他爪里，木茬沾了灯油。"
    $ vn3_focus("sujingyan", "sad")  # asset-inject:focus
    sujingyan "列位，灯油钱记苏某账上。"
    "他腰后抽出折扇，扇面张开挡了一下扫来的棍。"
    "扇骨裂开，两根骨茬翘着，扇面撕了半边。"
    "他把裂扇攥在爪里，扇骨茬口对准剩下那盏灯的方向。"
    "一只酒坛从角落桌后滚出来，砸在门侧砖上，坛片飞溅。"
    "咸豆碟翻了，豆子滚进砖缝。"
    "角落酒客弯腰，把最大的两片坛底捡回桌脚边。"
    "看门伙计用背抵住门板，肩头压进门洞，把要挤进来的那条人顶了回去。"
    "虎纹打手退半步，等第二棍的空当。"
    "沈锋没等他，鞘尾横扫他后腰，人撞上柜台。"
    "酒气混着灯油味漫开，堂里只剩两盏灯。"
    "角落酒客低头，把桌上那道蘸酒画痕抹了。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "四个咱们的，站定。"
    "他数人还是台上腔，尾音落在那盏灯的灯架上。"
    "裂扇攥在爪里，扇骨茬口沾了灯油，亮了一下。"
    "虎纹打手从柜台边爬起来，棍尾在砖地上点了两下。"
    "棍梢压低，人往灯架那侧挪了半步。"
    "沈锋跟进去，刀还鞘，走的是左侧。"
    thug "沈爷，第二棍了。"
    "他让了半步，棍却先走。"
    "棍梢虚点霍山后心，点是空的。"
    "霍山侧身去挡，肩上空了。"
    "真劲横扫过来，砸在沈锋后腰。"
    "沈锋退了两步，撞上桌角，桌上的碗滚下去。"
    "腰上那处是旧的，这棍落得准。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "霍爷，别追点空的。"
    "折扇没开，扇骨茬口抵在爪心。"
    "霍山没答话，掌垫压住桌沿，把整张桌子掀翻过去。"
    "桌子砸在打手腿侧，打手退，棍没退。"
    "棍尾扫翻一只凳，凳腿断在灯架下。"
    "灯架晃了晃，一盏灯歪着，油沿灯口渗出来。"
    "角落酒客蹲到桌脚后，把咸豆袋从腰上解下来攥着。"
    fv_spk_002 "沈锋，灯歪了。"
    "他就说这一句，又低头捻豆。"
    "看门伙计把门闩卸到第二道，退回门框边。"
    fv_spk_001 "门落了。"
    "他解下缠闩麻绳一截，缠在桌腿上，绳头咬断。"
    "前棚那头有人撞翻了酒架，坛子一排排往门槛下滚。"
    "酒漫过门槛缝，一直流到灯架底下那片砖。"
    "沈锋扶着桌角直起身，手按在后腰。"
    $ vn3_focus("shenfeng", "sad")  # asset-inject:focus
    shenfeng "油。看油。"
    thug "沈爷腰上那一棍，还接得住么。"
    "打手换了个握法，家伙头压得更低。"
    "霍山绕到灯架那侧，一掌拍灭那盏歪灯。"
    "灯灭下去，油还在渗，混着酒，漫到门槛外。"
    "前棚黑了一半，堂里只剩一盏。"
    "打手借黑往门侧退，棍梢点霍山手腕，点空了半寸。"
    "霍山爪背擦过棍身，抓了个滑。"
    "混战挤进门洞，三条人影叠进来，谁也分不清是谁的。"
    "看门伙计用肩把其中一条顶出去，另一条贴着门框滑进来。"
    "沈锋横肘砸过去，那人撞上柜角，柜上算盘散了一格。"
    "角落酒客把咸豆袋塞进袖口，两只筷子抹了抹袖。"
    fv_spk_002 "前棚的酒，漫出来了。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "漫到哪儿了。"
    fv_spk_002 "灯底下。"
    "苏三把折扇合上，往灯架那侧看了一眼。"
    "尾尖拍子乱了半息，又停住。"
    "他退到柜台后，把账本往案角收了收。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "沈爷，前棚那盏灯还亮着没。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "亮着。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "让人去踩了它。"
    "打手立在门洞边，棍尾压在脚边，没动。"
    "他听见了这句话，也没接。"
    "霍山把断凳腿捡起来，握在爪里，挡在灯架前。"
    $ vn3_focus("huojun", "sad")  # asset-inject:focus
    huojun "棍再扫过来，先砸腿。"
    thug "掌柜的只吩咐我打两棍。"
    "第二棍已经打完了，他还站着，没退出门洞。"
    "前棚那头又滚下来一只坛，坛口磕在门槛上，酒添了半截流。"
    "灯油和酒在砖缝里连成一片，离灯架只剩两步。"
    "看门伙计把第三道闩解了一半，手停在闩上。"
    fv_spk_001 "沈爷，闩还落不落。"
    "沈锋按着后腰，目光落在门槛那片湿砖上。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "先别落。"
    "他抽出刀来，刀背朝外，往门洞那侧走了一步。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "油还没点着，人先别堵门。"
    "打手往旁边挪了半步，把门洞让出来一线。"
    "让出来的是个空当，棍却横在他身后，没放下。"
    "角落酒客往桌脚后又缩了缩，袖口护住那袋咸豆。"
    fv_spk_001 "老客，豆子给我留几颗。"
    "那是看门伙计的声音，人还抵着门框。"
    fv_spk_002 "豆子有数。"
    "前棚的灯在黑里晃了一下，又稳住了。"
    "苏三从柜台后探身，抓起案上的水瓢。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "霍爷，泼门槛。"
    "水泼出去，湿砖上油酒分层，油浮着，往灯架那侧又推了半寸。"
    "霍山的断凳腿砸在灯架脚上，灯座晃了一下，没倒。"
    "打手的棍梢贴着门框划过去，木屑落了三根。"
    thug "沈爷，这第三棍，我没领吩咐。"
    "他退了半步，退到门槛那片湿砖边上，停住。"
    "沈锋的刀背横在门洞前，没劈下去。"
    "前棚那盏灯，忽然矮了一截。"
    "灯芯爆了点火星，油顺着灯座往下淌。"
    thug "沈爷，话我带到了。"
    "他把棍尾压在脚边，湿砖上映出半截棍影。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "带到了就回去。"
    "打手没动，棍梢点了点门槛下的湿砖。"
    "苏三的手还在柜台沿上，指腹压着那册话本的书角。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "霍爷，灯座往左偏了半寸。"
    "霍山把断凳腿横过来，垫进灯架脚下。"
    "灯座稳了，火苗直起来，照出门洞里那片油亮的砖。"
    "角落桌边，老周用筷子头蘸了酒，在桌面上划了一道。"
    "划完又抹平，咸豆碟挪回原位。"
    thug "沈爷，掌柜的只说围，没说几时散。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "那你站着围。"
    "打手的握法换了，家伙头压低，前倾的站姿又矮了半寸。"
    "沈锋的刀尖离他胸口三尺，没进也没退。"
    "后门那侧，看门伙计把脸贴在门缝上听了听。"
    fv_spk_001 "沈爷，巷子里没人。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "门闩照旧。"
    "他退回门框边，手搭在闩尾的麻绳上。"
    "打手的棍梢忽然抬起来，虚点了一下沈锋的手腕。"
    "沈锋的刀背往下一磕，磕在棍身中段。"
    "铁声撞在梁上，前棚的灯又晃了一下。"
    "打手借力退了半步，脚跟正踩在门槛的湿砖上。"
    "他滑了半寸，棍尾拄地撑住。"
    thug "沈爷，这砖是你们泼的。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "是你们自己踩的。"
    "霍山从灯架边绕出来，断凳腿拄在手里，绕到侧面三步远。"
    "打手的眼扫了他一下，又回到沈锋的刀上。"
    "说书台上，苏三把话本压在膝下，醒了醒木。"
    "醒木没拍台板，先攥在爪心里。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "列位，苏某这本，今日说到半截。"
    "打手没理他，棍梢贴地扫过来，奔霍山的脚踝。"
    "霍山的凳腿往下一砸，砸在棍身上。"
    "棍头弹起来，扫翻了灯架边的一只空坛。"
    "坛子撞上台板边沿，碎了，酒气混着醋味涌上来。"
    "坛片溅到灯座底下，一片立着，映住灯火。"
    "打手的棍没停，收回来横在胸前。"
    "苏三从台上站起来，醒木举过肩。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "列位稍安。"
    "醒木砸下去，砸灭的是灯架那盏矮灯。"
    "灯罩落地，火没了，灯油在地上摊开一小片。"
    "折扇不知几时半开在他另一只爪里。"
    "灯罩砸地的震劲顺台板传上来，扇骨从中茬裂开，成两半。"
    "他低头看了看，扇子没扔，攥在爪里。"
    "半棚的光只剩一盏灯，照着他手里那道茬口。"
    "打手的棍梢点了两下地，试了试砖。"
    thug "沈爷，灯又少一盏。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "少的是我们的灯。"
    "苏三的尾尖在袍子后摆下拍了两下，乱半息，停住。"
    "他把两半折扇对着剩下的那盏灯，看了看骨茬。"
    "茬口发白，裂得齐。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "霍爷，苏某这扇，比话本先散场。"
    "霍山没回话，凳腿拄地，站在灯和门洞中间。"
    "打手往前挪了半步，靴底碾过一片坛片。"
    "碎片在砖上响了一声，他停住。"
    "沈锋的刀背还横在原处，刃口那面映着灯，照见他自己的肩。"
    "看门伙计在门边把闩又压了压，闩没响。"
    "老周在角落里把咸豆碟转了半圈，没捻豆。"
    "灯笼烛从灯架上头晃下来，摔在门槛内侧，滚了半圈。"
    "烛没灭，火苗贴着砖上的灯油，亮得更矮了。"
    "打手盯着那点火，棍尾压回脚边。"
    thug "沈爷，火要过砖缝了。"
    "苏三的醒木还攥在爪里，木面上沾了一点灯油。"
    "他把两半折扇拢在一起，扇骨茬口对着那盏灯。"
    "霍山的脚往前跨了半步，踩住灯笼烛前的那道砖缝。"
    "火苗顺着灯油爬到砖缝边上，被霍山的靴底挡住。"
    "他用鞋跟碾了两下，火灭了，砖上留一片黑印。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "油别洒地上，滑。"
    "打手把棍收回来半寸，棍梢换到左手。"
    thug "沈爷，掌柜的只让我讨个说法。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "说法在柜上，工钱他自己付。"
    "打手往前让了半步，棍尾在砖上点了两下试地。"
    "沈锋没退，刀背仍旧横在两人中间。"
    "看门伙计从门框边挪到柜台角，手搭上那截解下来的麻绳。"
    "老周把咸豆碟往桌心里推了半寸，捻起一颗豆。"
    "苏三的扇子还攥着，骨茬口对着灯架那面。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "列位，方才这段，书里叫……"
    "醒木在爪里停住，没落到台板上。"
    "他合上扇子，话慢了半拍。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "苏某记岔了，这本还没写完。"
    "打手的棍抬起来，虚点了一下沈锋的后心。"
    "霍山的手按上案沿，案上的碗没动。"
    thug "沈爷，让我过去。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "从正门走，闩我伙计给你开。"
    "打手看了一眼门边，门闩还落着，绳缠在桌腿上。"
    "他把棍换成双手握，家伙头压低。"
    "沈锋的刀背沉了一寸，肩往前送。"
    "第一棍扫来，奔的是霍山的脚踝。"
    "霍山撤脚，碗柜里两只碗碰了一下，没碎。"
    "沈锋的刀背磕在棍腰上，铁棍荡开，撞了台柱一声。"
    "苏三把醒木塞进袍襟，退到台板后头。"
    "老周的筷子头在袖口上抹了抹，继续捻豆。"
    "打手收棍，退了半步，棍尾又压回脚边。"
    thug "沈爷，好刀。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "刀不卖。"
    "打手从腰里摸出半袋干粮，掂了掂，没动。"
    "看门伙计把麻绳从桌腿上解下来，绕在腕上。"
    fv_spk_001 "沈爷，门落三道。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "落。"
    "伙计退回门边，把门闩一道道压进扣槽。"
    "打手盯着那两道闩，棍梢换了位置。"
    thug "掌柜的说，今夜得有个交代。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "交代一钱银，柜上挂账。"
    "打手没接话，往前送了半步，第二棍起的是横劲，奔后腰。"
    "沈锋拧身，刀背平推，棍头擦着台沿扫过去。"
    "台角一盏灯晃了晃，罩里的烛火歪成一线。"
    "霍山从侧面抓住棍尾，虎爪垫着掌垫，往下压。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "棍放下，兄弟。"
    "打手的手没松，胳膊上的旧伤绷紧了。"
    "沈锋的刀背贴上棍身，往里送了半寸。"
    "铁棍在两人爪里响了一声，弯出一个弧。"
    "打手松了手，退到门边，空着爪看自己腕子。"
    thug "沈爷，棍废了。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "回去让掌柜的照价赔。"
    "打手弯腰拾棍，弯棍夹在腋下，走向正门。"
    "伙计落好第三道闩，回身卸下两道让路，闩摞到柜台角上。"
    "门开半扇，打手侧身出去，门轴没响。"
    "门掩上，伙计重新落闩，闩尾的麻绳拖在地上。"
    "老周往桌上添了半碗酒，碟里的豆还剩小半。"
    fv_spk_002 "沈锋，门外的鞋印有三副。"
    "沈锋收刀入鞘，走到那张角落桌前。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "第三副朝哪去。"
    "老周蘸酒在桌面划了一道痕，指尖停在后门方向。"
    "苏三从台板后直起身，把折角抚平了一回。"
    "碎扇还在他爪里，骨茬口沾了台板缝里的油。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "沈爷，方才那棍，书里得记一笔。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "记棍弯的账，不记我的名。"
    "苏三抚平第二回，扇骨茬口对着柜台角的灯。"
    "霍山把弯棍立到柜台角，挨着那三道闩。"
    "灯罩里的烛火直回来，照见闩尾没拆的麻绳头。"
    "沈锋蹲下身，指腹按在那道酒水划痕的末端。"
    "划痕到桌沿就断了，后门的门槛上有半枚新泥印。"
    fv_spk_001 "泥印是出门后踩的，闩落了。"
    "沈锋抬手，门轴上过油，拉开半扇没响。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "棍弯了，人没弯，还会回来。"
    "后巷方向传来棍梢点地的两下响，隔着一堵墙。"
    "持棍的虎站在巷口，棍尾压在脚边，肩上挂着半袋干粮。"
    thug "沈爷，棍钱今晚结。"
    "沈锋退回堂内半步，刀鞘横在身前，没拔。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "棍是我弯的，钱找霍山。"
    "霍山从柜台后出来，弯棍拎在手里，棍头朝下。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "账房有账，掌柜的支的工钱。"
    "虎的握法换了，家伙头压低，前倾半步。"
    "角落桌那边，老周把咸豆碟往桌心推了半寸。"
    "筷子头在袖口上抹了一道，没抬头。"
    fv_spk_002 "巷子窄，棍抡不开。"
    "虎的耳朵朝那张桌转了半下，没搭腔。"
    "苏三从台板后绕出来，碎扇攥在爪里，骨茬口朝下。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "列位方才都听着，这一场算巷子里打的。"
    "虎的棍梢点了点门槛，试了一下地的虚实。"
    thug "官面的来了，我只答掌柜那一层。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "捕头在城西巡夜，你赶得上。"
    "虎退了半步，等，棍尾在地上拖出一道浅痕。"
    "沈锋把刀鞘收后，左手空出来，掌垫按在柜台沿。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "门槛不高，进来。"
    "虎横扫一记，奔后腰，沈锋侧身，鞘背磕在棍身中段。"
    "闷响撞在门框上，虎借势收棍，退回门槛外。"
    "苏三的尾尖拍了一下台板，乱半息，又停住。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "沈爷，这一记叫什么。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "不叫什么。"
    "虎第三次上前，棍梢点手腕，虚的，真劲留着横扫脚踝。"
    "沈锋起脚踩住棍尾，往怀里一带。"
    "虎松手快，退出门槛，棍没脱。"
    "看门伙计抄起门边的药罐，搁在门槛内侧。"
    fv_spk_001 "趴着别动。"
    "虎低头看那罐，又看自己右腕，掌背上蹭破了一块毛。"
    thug "今晚的钱，我记下了。"
    "虎转身进巷，脚步声越走越碎，渐渐听不见了。"
    "沈锋掩上半扇门，看门伙计落最后一道闩，退回门框边。"
    "霍山把弯棍重新立回柜台角，挨着三道卸下的闩。"
    "老周捻起一粒咸豆，碟底还剩小半。"
    fv_spk_002 "巷口那副鞋印，是他自己走回去的。"
    "苏三把碎扇摊在柜台上，扇骨茬口一根根对着灯看。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "徒弟，研墨，这笔账今晚记。"
    "宋青从账房出来，捧着砚台，墨条在爪里转了半圈。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "棍弯几分，苏师傅。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "弯一寸，写半寸，留半寸给下一回。"
    "霍山从柜台底下抽出账本，翻到末页，爪指压住一行。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "工钱那笔，我替掌柜的记他名下。"
    "沈锋走回堂中，灯罩里的烛火又直了。"
    "门槛外那道浅痕还在，被门缝里的风慢慢吹干。"
    "打手退净，堂里灯灭了半间，剩下一盏压在桌角。"
    "桌上两只碗都斟满过，这会儿碗底各剩一层，谁也没再提壶。"
    "两人隔着一张翻倒又扶起来的桌子对坐，坐到后半夜。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "人证那半页，你昨夜让苏三收去了。"
    "霍山先开口，碗端在爪里，没喝。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "半页上写的名，你认得几个。"
    "沈锋沉默两息，到底漏了半句真话。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "外柜经手的那个，不是新伙计，是旧人。"
    "话说到这一层，他自己先停了，指尖把碗沿按住。"
    "霍山的金眼抬起来，还想问，沈锋把那半碗酒倒进自己碗里，没再接。"
    "一只碗不知谁碰翻，酒漫过桌缝，两人都坐着没动，坐了一夜。"
    call vn10_cg_mount_cg24  # CG 挂载: cg24
    "第二天天光进来，沈锋把翻倒的碗扶起来，擦了桌面。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "昨夜那句话，作不作数。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "昨夜喝了酒，酒话不作数。"
    "他嘴上不认，桌角那道裂缝还在旧案人证上，没被抹平。"
    jump vn10_ch24

# ---------- Ch24 ----------
label vn10_ch24:
    $ vn3_bgm("day")
    scene bg vn10_zhang_fang  # asset-inject:bg
    # CG: CG25《最后一坛》：馆产交割与酒账算清，此坛留给旧友（沈锋、铁掌柜）
    "账房里只剩一盏油灯，灯芯结了花，沈锋没去剪。"
    "他坐在条凳上，袖口一下一下擦着酒葫芦，擦到第三遍。"
    "门外的碎坛响了一声，是有人踩过去，没低头。"
    $ vn3_focus("qiantong", "angry")  # asset-inject:focus
    qiantong "沈爷还没歇。"
    "铁掌柜站在门侧，围裙角的暗渍在灯下泛着旧色。"
    "他的手在围裙口袋上按了两回，按完才搭在案沿。"
    $ vn3_focus("qiantong", "sad")  # asset-inject:focus
    qiantong "柜上给沈爷添个灯。"
    $ vn3_focus("shenfeng", "angry")  # asset-inject:focus
    shenfeng "不用。"
    "沈锋把葫芦搁下，壶嘴先前对着门，这会儿仍旧对着门。"
    "铁掌柜往里走了半步，笑不动了，语气反倒更客气。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷说笑了，灯暗伤眼。"
    "案上的算盘珠子被他拨了一颗，退回去，又拨一颗。"
    "账本往他怀里挪了半寸。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "今日这桌账，柜上记着。"
    $ vn3_focus("shenfeng", "sad")  # asset-inject:focus
    shenfeng "记吧。"
    "沈锋伸手去够灯台，想拨亮些看清账上的字。"
    "背心那一瞬，他先听见的是围裙口袋布料的摩擦声。"
    "然后是刀出布兜的钝响，菜刀，反握，刀背贴着小臂。"
    "他扭腰已经来不及了。"
    "门外的铁棍比菜刀快半拍，先到，横着扫他后腰。"
    "棍梢是虚的，点了一下他手腕，真劲压在棍尾，冲腰眼来。"
    "沈锋的条凳翻了，他借翻倒的势往侧下坠，腰还是吃了半记。"
    "条凳腿磕在地砖上，油灯晃了一下，灯油泼出一道。"
    "菜刀跟着补上来，直取他后心。"
    "重刀横过来，九斤的刀身连鞘挡在中间。"
    "菜刀剁在鞘上，刀刃卷了一个口，铁掌柜的手虎口震得往后缩。"
    $ vn3_focus("huojun", "angry")  # asset-inject:focus
    huojun "掌柜的，账上没这一笔。"
    "霍山横身立在沈锋前头，宽得把灯都遮了半边。"
    "铁棍收回去，棍尾压在持棍虎的脚边，他退了半步。"
    thug "霍爷，让让。"
    $ vn3_focus("huojun", "sad")  # asset-inject:focus
    huojun "不让。"
    "持棍虎握法换了一手，棍头压低，棍梢点了两下试地。"
    "铁掌柜把卷了口的菜刀换个手，提围裙角擦了擦掌心的汗。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "霍爷，这是柜上的家事。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "沈锋的家事，我管一半。"
    "沈锋撑着翻倒的条凳站起来，后腰那一记在骨头里响。"
    "他没去按腰，先把袖口的酒葫芦捡起来，塞回怀里。"
    "油泼在地砖上，顺着砖缝往铁掌柜脚边爬。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "掌柜的。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷，柜上失礼了。"
    "铁掌柜说完，菜刀却往怀里又提了半寸，刀柄贴着围裙口袋。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "十年前的账，今夜一并清。"
    call vn10_cg_mount_cg25  # CG 挂载: cg25
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "清账好。"
    "沈锋的腰刀还在桌上，刀尖朝内，隔着一张账桌。"
    "持棍虎的棍梢抬起来，对着沈锋的手腕虚点了一下。"
    thug "沈爷，家伙先放下。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯。"
    "霍山的拇指按上领口的铜扣，按住没动。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "铁掌柜，我兄长的名字，你在哪本账上。"
    "铁掌柜笑不动了，笑放深了两分。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "霍爷问的不是柜上的账。"
    "他把账本往怀里又拢了半寸，另一只手的菜刀垂下去。"
    "灯油爬到碎坛边上，火苗舔了一下灯芯，矮下去。"
    thug "掌柜的，兄弟们在外头等着回话。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "记下了，再等等。"
    "持棍虎退了半步，棍尾还是压在脚边，前倾着没走。"
    "沈锋的手离桌上腰刀还有一臂，铁掌柜的刀离他不到三步。"
    "霍山的横身没挪，九斤的刀还横在他手里，鞘口对着铁掌柜的胸口。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "沈锋，你说话。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "说什么。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "这掌柜的，杀，还是留。"
    "铁掌柜的手在围裙口袋上又按了两回，按完摊开，掌心是空的。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷，柜上等您一句话。"
    "灯芯又结了一朵花，屋里的影子全歪向门那边。"
    "碎坛的茬子在铁掌柜鞋底下咯了一声，他没低头。"
    "沈锋没答，先拿袖口擦了一下空葫芦。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "柜上的账，我认。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷爽快。"
    "持棍虎换了个握法，家伙头压低了半寸。"
    "第一棍扫出来，奔霍山后腰，虚点后心，真劲在横的那一下。"
    "霍山横刀去格，铁棍磕在刀背，震得桌角酒碗跳起来。"
    "第二棍压着第一棍的余势，直奔沈锋侧后。"
    "宋青横身扑进来，短刀连鞘架上去，整条胳膊撞在棍身上。"
    "人被砸得偏了半步，膝盖磕上柜脚，手里短刀掉了。"
    "他先够地上的刀，够着了才撑桌站起来，尾巴竖成一根棍。"
    $ vn3_focus("songqing", "angry")  # asset-inject:focus
    songqing "师父，棍法我记下了，月底见真章。"
    "沈锋的腰刀已经出了鞘。"
    "刀背横着护住霍山左肩，刀尖朝内，没往人身上去。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "退开一步。"
    $ vn3_focus("songqing", "sad")  # asset-inject:focus
    songqing "记我账上，这棍该我挡。"
    "持棍虎退半步，棍梢在地上点了两下试地。"
    "沈锋右爪翻腕，袖里飞刀走的是棍身的关节缝。"
    "飞刀钉进持棍虎的右腕外侧，铁棍当啷落在他脚边。"
    "那人没喊，攥住手腕退到门边，蹲下去看自己的爪。"
    thug "掌柜的吩咐的，我退了。"
    "他侧身挤过门槛，顺着巷口快步走了。"
    "铁掌柜站在原地没动，围裙角提起来擦了擦手。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷刀快，柜上记账。"
    "沈锋没追，刀背架在霍山肩前，往怀里一带。"
    "霍山顺着那股劲往酒坛堆后滚，背脊撞翻一只空坛。"
    "沈锋拽着他的斗篷滚过去，碎坛茬子划过两人之间。"
    "第二根铁棍从柜台后抡出来，砸空的，进了坛堆的缝。"
    "看店的那个收不住脚，被沈锋一脚踩住棍尾，仰面栽进碎坛里。"
    "铁掌柜往账房那边退了两步，手按在围裙口袋上。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "柜上的人，沈爷留个口子。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "你先放下刀。"
    "铁掌柜把菜刀搁到柜台上，反握换成平放，退到算盘边。"
    "他拨了两颗珠子，珠子响得比灯芯还脆。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "数目在后头，沈爷看一眼再说话。"
    "霍山从坛堆后撑起来，左肩垂着，用右手去按领口铜扣。"
    "按到一半，指头在扣上滑了一下，他咳了一声，咳完先笑。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "好棍，第二下要是结实的，我这半边就交代了。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "别动，左肩胛裂了，我听得见。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "裂了？我兄长当年裂过，照样提刀。"
    "沈锋蹲下去，指腹顺着他的肩胛骨按了一圈，按到第三下停住。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "错位两分，今天提不了九斤。"
    "他从怀里摸出一页验伤单，纸角有戳记，先看戳记再看纸角。"
    "验伤单压在霍山的腰牌底下，拿灯角把纸压平。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "官面的东西，明日交给赵钧。"
    "霍山摊开右掌看了看，再收拢，五指收得很慢。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你替我写上，伤不是你给的。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "单子上只有伤，没有谁给的。"
    "沈锋的右爪背裂开一道口子，血顺着掌垫的纹路往下渗。"
    "他拿腰刀鞘角挑起搭在柜上的布，缠了两道，打了个死结。"
    "第三道口子在肋下第二根，旧青袍那里洇湿了一片。"
    "他缠完布才去按那片，按了一下就收手。"
    "宋青把柜上的油灯挪近，火苗稳了，影子才立直。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，你脸上没血，血都在袍子里。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯。"
    "柜台后那个看店的爬起来，捧着半边脸不敢出声。"
    "铁掌柜把账本往怀里挪了半寸，又拨了一颗珠子。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "霍爷伤在柜上出的，柜上认这一笔。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "认多少。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "药钱、坛钱、今晚所有人的工钱，都记柜上。"
    "霍山笑了一声，半路转成咳，压下去才把话说完。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我要的不是钱，掌柜的。"
    "铁掌柜笑不动了，笑放深两分，压在脸上。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "霍爷要的，柜上今晚给不了。"
    "沈锋从柜下拎出半壶酒，泥封裂了口没碎，还剩小半。"
    "他把酒壶塞进左臂弯，壶嘴朝门，壶把转向自己。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "今晚刀不出人命，你不走捕衙也来收。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷留情，柜上记情。"
    "沈锋把缠了布的右爪往柜台一按，布上洇开一个印子。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "人命这笔，十年前你欠的，不在今晚的账上。"
    "铁掌柜的手从算盘上挪开，落在账本封皮上，按了两息才松。"
    "霍山靠着坛堆，右手把九斤的刀慢慢立起来，刀尖拄地。"
    "宋青蹲下去把碎坛里的酒泥扒到墙角，扒完回头看师父。"
    "沈锋拿袖口擦了一下空葫芦，擦完把葫芦口朝下晾在桌沿。"
    "灯芯上那朵花结到底，灭了，屋里只剩柜上一盏。"
    "验伤单还压在腰牌底下，纸角翘起一指宽。"
    "半壶酒在沈锋臂弯里晃了一下，泥封的裂缝没再扩大。"
    "持棍的虎从账房门口退进来，棍尾压着脚边，先扫了一眼门闩的位置。"
    thug "掌柜的说，今晚到此为止。"
    "沈锋的耳朵动了一下，没回头，手还按在柜台上那块洇湿的布印上。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "棍放下，再说话。"
    "虎的握法换了一道，棍头压低半寸，前脚在地上点了点。"
    "霍山的刀尖从地上抬起一寸，金眼看着那根铁棍。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "沈锋，你的地界，你说。"
    "宋青横身挪到柜台前，尾巴竖成一根棍，短刀在鞘里响了一声。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，他先动的手，门口两个都被我看着。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "退后。"
    "宋青的尾巴晃了一下，人没退，手从刀柄上松开，改攥着衣襟。"
    "虎的棍梢点了两下地面，退了半步，靠住账房的门框。"
    thug "沈爷，我拿钱办事，别为难我。"
    "沈锋拿起桌上那半壶酒，泥封裂缝朝上，搁进虎面前的空坛堆里。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "回去告诉掌柜的，酒钱记柜上，人命不记。"
    "虎盯着那坛酒看了两息，棍换到左手，转身出了账房门，脚步很快。"
    "后门的木闩响了一声，街上狗叫了两嗓子又停了。"
    "霍山把九斤的刀收回鞘里，一声，靠回坛堆。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "就这么放他走。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯。"
    "沈锋从柜台底下摸出那本账，账本往怀里挪了半寸，翻开到有毛边的一页。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "掌柜的，外客一，久坐，这一笔记了几年。"
    "铁掌柜提着围裙角擦手，另一只手在围裙口袋上按了两回。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷说笑了，柜上的账，笔笔都清。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "黑水陂那三笔，也清。"
    "铁掌柜拨过一颗算盘珠子，珠撞框底，屋里顿时静下来。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "那是十年的旧账，捕衙都归了档的。"
    "门外有膝盖落地又起来的声响，跟着是掌垫按在门槛上的钝响。"
    "赵钧站在账房门口，油布包抱在怀里，绳结是死扣，左肩比右边沉。"
    $ vn3_focus("zhaojun", "angry")  # asset-inject:focus
    zhaojun "柜上热闹，我在街上就听见了。"
    "他摸了一下腰牌，把油布包往怀里拢了拢，看了铁掌柜一眼。"
    $ vn3_focus("zhaojun", "confident")  # asset-inject:focus
    zhaojun "铁掌柜，卷子添了一页，该你画押的地方，到了地方你自然看得见。"
    "铁掌柜把账本合上，笑放深了两分，提着围裙角朝赵钧略一躬身。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "官面上的人办事，柜上配着，只是今晚柜上伤了家伙，改日。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "官物不等人。"
    "赵钧的掌垫压在腰间刀柄上，压了两息才松开，侧身让开半边门口。"
    "沈锋把账本推回柜台底下，斗笠往前推了半寸，压住桌角。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "宋青，掌灯，送客。"
    "宋青从墙角站起来，从灯台里拨出一根新芯，火苗矮矮地立住了。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，他画了押呢。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "画了押，案子才归档。"
    "铁掌柜从腰后抽出菜刀，反握着，刃口朝自己小臂，一步一步走过碎坛。"
    "他不低头，靴底碾过瓷片，走到后门口站定。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷，十年前的路，是柜上卖的，也是柜上雇的书。"
    "宋青的短刀出了半鞘，他自己按回去，绳头在衣襟里绕了两道。"
    "霍山的拇指按在领口铜扣上，金眼盯着那把反握的刀。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "话留半截，人别走。"
    "沈锋抬手，把宋青拨到自己身后，另一只手按上腰间旧刀的鞘。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "让他把话说完。"
    "铁掌柜把菜刀搁在后门槛上，刀尖朝里，人退进夜色里。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "人命这笔，柜上认。地契和旧账，都在酒窖第三排底下，沈爷自己看。"
    "后门合上，赵钧弯腰拾起门槛上那把菜刀，用袖子裹了刀柄。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "官物，归档。"
    "沈锋把灯往前挪了半尺，光落在柜台那本账的毛边口上，新茬泛白。"
    "沈锋先看账本毛边口，再翻纸角，指腹在侧口新茬上按了一下。"
    "霍山把重刀从桌面拎起，重新横放，刀尖对着自己胸口。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "酒窖第三排，他说是底下。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "先看账，再看窖。"
    "宋青站在门边，短刀出半鞘，又自己按了回去。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，要不要我守着后门。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "守柜台，灯别灭。"
    "宋青的尾巴竖了一下，人还是退到了柜台后头。"
    "沈锋把账本往自己面前拖，一页一页翻，翻到中缝停住。"
    "页脚添了一行小字，墨色发暗，写着外客一，久坐。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "掌柜的记性不坏。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "记的是哪一夜。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "霜降前第七夜。"
    "霍山的拇指按上领口铜扣，按了两息才松开。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长走的那一夜。"
    "沈锋没接话，把账本合上，账本往怀里挪了半寸又放下。"
    "他起身提灯，灯罩上的灰被袖口抹开一道。"
    "酒窖里潮气重，第三排坛子上落着薄灰，指头一抹就见底色。"
    "霍山蹲下去，掌垫贴地，沿着排脚一寸一寸摸。"
    "掌底摸到第三块青砖，砖缝嵌着新泥，颜色比旁边几块深。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "撬。"
    "沈锋抽出腰刀，刀背插进砖缝，手腕一沉，青砖翻起半边。"
    "砖下是一只油纸包，包角压着半块碎坛片，纸面无字。"
    "霍山把油纸包捧出来，掂了两掂，没急着拆。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你先看。"
    "沈锋用刀尖挑开纸角，先看里层，一张折了四折的地契。"
    "地契骑缝处有官印，印泥发乌，纸角卷边磨出了毛。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "青隘北街三间瓦房。立契人是宋。"
    "霍山的手停了，金眼落在那张契上，落了足有五息。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "念下去。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "十年前入冬前，卖与一壶春。银讫，画押俱全。"
    "押名旁边按着一个指印，指节纹路粗，按得深。"
    "楼梯口传来脚步，宋青站在最后一级，手里端着没点的灯。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，那张纸，背面是不是有字。"
    "沈锋把契纸翻过背面，背面只有一道折痕压出的旧墨线。"
    "他把地契递过去，宋青两只手接，接的时候手指发直。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "宋字起笔带钩，我认得。"
    "霍山把重刀靠在坛边，摊开左掌看了看，再收拢。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "契是真的，卖不卖由不得他。"
    "沈锋把油纸里最后一样东西抖出来，半页过所存根，骑缝号被人撕走了半截。"
    "存根上的日期，与账本那行小字，前后只差一夜。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "掌柜的把账做齐了，就差他自己来对。"
    "楼梯上又响，这回是靴底，一步一响，走得不急。"
    "赵钧站在 窖口的暗处，油布包抱在怀里，绳结是死扣。"
    $ vn3_focus("zhaojun", "confident")  # asset-inject:focus
    zhaojun "我到了地方，自然看得见。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "东西在这，你拿走，还是我拿走。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "地契归沈爷，存根归捕衙，各搁各的地方。"
    "沈锋把地契折回原样，压在腰刀鞘底下，没有入怀。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "铁掌柜人呢。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "后巷口坐着，两个看门的陪着，跑不了。"
    "霍山提起重刀，收刀入鞘，一声闷响在窖里滚了半圈。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "那现在去对账。"
    "宋青把地契上的折痕又抹了一遍，木牌从衣襟里露出来半截。"
    "沈锋提灯走在前头，灯把第三排的影子推到了墙根上。"
    "碎坛片留在原地，他出窖前用脚把它踢回了砖底下。"
    "账本那一行小字，回头要用炭笔圈一圈，柜上记着。"
    "后院的天光只剩檐口一线，井绳上还挂着半条湿布。"
    "宋青回头看了一眼窖口，把门带上了。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，巷口那两个我看过了，腰里都没硬家伙。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "记下了。"
    "霍山走在最后，斗篷下摆扫过台阶上的碎瓦。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "打手呢。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "夜里那根棍断了以后，就没人再见过他。"
    "沈锋提灯的手放低了些，灯照着的范围缩到脚前三步。"
    "巷口的青石上坐着铁掌柜，膝上摊着账本，两个看门伙计一左一右站着。"
    "见他三个过来，铁掌柜先把账本合上，往怀里挪了半寸。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷，霍爷，夜里凉，怎么不在柜上坐。"
    "两个看门的往中间并了半步，又各自退回原位。"
    "沈锋把灯搁在墙根的矮墩上，斗笠往前推了半寸。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "账本拿来。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "柜上记的流水，都是些酒钱菜钱，没沈爷想看的。"
    "霍山把重刀横过来抱在臂弯里，拇指在刀镡上敲了两下。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "外客一，久坐。这一行，念给我听听。"
    "铁掌柜笑了两分，笑纹堆到右眼旧疤那里，又平了。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "霍爷耳朵灵，这是柜上添的规矩，生客久坐，总要记一笔。"
    "沈锋蹲下去，捡起脚边半块碎坛片，在青石上磕了磕。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "一壶春的外柜，抽成几成。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷说笑了，柜上跟那外柜是账面往来，谈不上抽成。"
    "铁掌柜一只手在围裙口袋上按了两回，按完摊开手心朝上。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "两个看门的，是防夜里翻墙的，不是防沈爷的。"
    "宋青横身挪到沈锋前半步，尾巴竖成一根棍。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "掌柜的，账本交出来，月底见真章，这话是你自己说的。"
    "铁掌柜低头看了看自己膝上的裤褶，抬手掸了两下。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "看账的把账房锁了，钥匙在他身上，我这里只有一本流水。"
    "沈锋把碎坛片放回墙根，站起来，腰刀鞘底下的地契折角露了一线。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "流水也行。后门那夜的酒，记了几坛。"
    "铁掌柜拨了一下围裙口袋外的算盘珠子，珠子没响。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "三坛，柜上记着。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "抬进来的坛，回来几只空坛。"
    "铁掌柜的手在膝上停了一停，然后翻开账本，就着灯光找了半天。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "空坛两只。"
    "霍山往前跨了一步，影子把账本整个罩住。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "一只坛呢。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "碎了，伙计脚下没留神，扫进灰堆了。"
    "两个看门的互相看了一眼，靠左那个往后挪了半步。"
    "沈锋伸出右爪，五指张开，缺的那根爪对着账本的毛边。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "账本给我看一眼，看完还你。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷，柜上的规矩，账不离柜。"
    "铁掌柜把账本往怀里又挪了半寸，人坐着没动，腰背先绷紧了。"
    "宋青的短刀出了半鞘，他自己伸手按了回去。"
    "巷子另一头传来木桶滚地的声响，靠右的看门伙计扭头去看了一眼。"
    "铁掌柜趁这一眼，把算盘珠子拨回了原位。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷要看的那个数，柜上没记。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "谁记了。"
    "铁掌柜站起来，拍掉裤腿上的灰，踩过脚边的碎陶片没有低头。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "记在谁那儿，沈爷比我清楚，捕衙的存根，从来不缺页。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "存根在捕衙，账在你怀里。"
    "铁掌柜提围裙角擦了擦手，掌心在围裙口袋上按了两回。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷，柜上记酒钱，记房钱，别的不归柜上管。"
    "沈锋把桌上那半碗酒往旁边推了推，壶把转过来，壶嘴对着巷口。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "十年前的霜降，外客一，久坐。"
    "铁掌柜的笑放深了两分，鬃毛底下右眼那条疤跟着动了一下。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷记性真好，柜上的伙计换了几茬，都没您这么清楚。"
    "霍山的拇指按在领口铜扣上，没松，眼睛看着铁掌柜那只按口袋的手。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "外客叫什么。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "霍爷，柜上记账，不记名。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "酒钱谁付的。"
    "铁掌柜低头拨了一下算盘，珠子响了一声又停住。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "现钱。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "几袋。"
    "巷子静了一息，后门那边有人挪了挪脚步，铁器碰了一下门框。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "霍爷，账是死的，人是活的。"
    "宋青横了半步，挡在沈锋桌前，尾巴竖成一根棍。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "掌柜的，我师父问了三遍，你回的都不是那件事。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "小兄弟，柜上的规矩，问账给账，问人不行。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "那我问账。"
    "沈锋从袖里摸出一串钱，数了十文，压在壶底下。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "十年前霜降后第三日，那天柜上收了多少酒钱。"
    "铁掌柜看了一眼那串钱，又看了一眼沈锋，围裙口袋上又按了一回。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷这是酒钱。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "看着门口。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "旧账翻不得，翻了要纸纸对齐。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "纸对齐了。"
    "铁掌柜的手停在口袋上，算盘珠子被他捏住一颗，没拨。"
    "巷口那头木桶又滚了一下，靠左的打手把铁棍换了个握法，棍头压低。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷，捕衙的东西，您几时管上了。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "没管。我只要那一页的酒钱数。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "数在柜上。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "拿来。"
    "铁掌柜把账本从怀里挪出来半寸，又按了回去，人往门槛那边偏了半步。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "账不离柜，沈爷，柜在店里，您得进店看。"
    "宋青回头看了师父一眼，短刀又出了半鞘。"
    "霍山把桌上重刀拿起来，横着塞进鞘里，一声。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "那就进店。"
    "铁掌柜站在门槛上没动，笑还挂着，鬃毛底下汗把毛浸深了一片。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷，霍爷，店里窄，看门的兄弟多，挤。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "挤得住。"
    "沈锋提起壶，把壶嘴那点剩酒倒进自己碗，碗底磕了一下桌面。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "酒钱押这儿，人跟你走。"
    "铁掌柜看了一眼壶底下那串钱，转身先进了后门，踩过碎陶片，没回头。"
    "两个打手收了半步，棍尾拖地跟着，靠右那个回头看了一眼巷口。"
    "宋青把短刀按回鞘里，抓起条凳上的抹布擦了一下桌角，才跟上。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，壶押这儿，谁看着。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "柜上看着。"
    "霍山最后出门，出门前用没缺的那只耳朵朝巷子扫了一圈，才跨过门槛。"
    "后巷里只剩那半碗酒和壶底下十文钱，碗沿上落了一片碎陶的粉。"
    "酒窖里点着两盏油灯，铁掌柜提灯走在前头，灯罩上的灰蹭了他的爪背。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷脚下留神，第三级台阶去年换过，木色没对上。"
    "沈锋踩过那级台阶，斗笠往前推了半寸，压住檐影。"
    "霍山跟在最后，重刀横抱在臂弯，过窄处用刀鞘先探了一下墙角。"
    "铁掌柜停在窖底一排大坛前，把灯搁在木架上，一只手在围裙口袋上按了两回。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "霍爷要看的东西，柜上只管递话。原主交割，得按旧例。"
    "霍山把九斤重刀墩在地上，靠墙立稳，拇指按了按领口的铜扣。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "旧例是谁定的。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "十年前的账，柜上记着，霍爷想翻哪一页。"
    "沈锋伸手拨了一下木架上的算盘，珠子响了三声就停住。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "掌柜的，窖里放算盘，是等谁。"
    "铁掌柜把笑放深了两分，账本从怀里挪出半寸，又收回去。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷说笑了，看账的夜里清坛数，家伙什总得搁个地方。"
    "坛子上有封泥，靠里那一只的封泥角缺了一块，缺口是新茬。"
    "霍山的视线落在那道缺口上，左耳缺角的边缘抖了一下。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "这坛几时开的。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "看门的搬货碰的，柜上记了折损。"
    "宋青蹲下去，鼻子朝那道封泥凑近，尾巴竖成一根棍。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "掌柜的，封泥里头是酒味，底下一层是别的味。"
    "铁掌柜提灯往前走了半步，灯光把那道新茬照得发亮。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "霍爷，交割要过所，要名姓，官面上也得留个凭据。"
    "霍山蹲下身，掌垫按在坛肩上，封泥没有再裂。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "凭据在我兄长的牌位上。名字改过一回，你们改的那回。"
    "铁掌柜笑不动了，只把手收回围裙口袋外面，垂着。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "十年前的经手人不是柜上一个。捕衙的卷子，霍爷翻得动么。"
    "沈锋的刀鞘在腰侧磕了一下台阶沿，窖里静了一息。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "翻卷子的事交给捕头，今夜先开坛。"
    "铁掌柜提灯的手稳住了，灯芯噼了一声。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷，开坛是要柜上做主的。"
    "沈锋不接话，抬手用袖口擦了一下腰间的空酒葫芦，又把葫芦按回原处。"
    "霍山站起身，膝盖响了一声，两只手扣住封泥的边缘。"
    "宋青短刀出了半鞘，自己按回去，改抓了条凳挡在霍山侧后。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "两位爷，这是柜上的酒。砸了要照价赔的。"
    "霍山一掌拍下去，封泥整块碎裂，坛口冒出一股潮气，混着旧纸和铁锈的味道。"
    "铁掌柜往后退了半步，踩住一片碎陶，没有低头。"
    "坛口里侧塞着一卷油布，布角磨圆，绳结打死扣。"
    "霍山的手停在坛沿上方，没敢碰那只死扣。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "沈锋，这只扣，我见过一回。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "不急。"
    "铁掌柜把灯往自己这边挪了一掌宽，灯光离开坛口。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "沈爷，柜上还是那句话，东西认官家，不认私交。"
    "沈锋从怀里摸出那串十文钱，一枚一枚数，数完压在坛肩上。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "柜上记着，十文，买今夜这只坛。"
    "窖底第三级台阶上头传来木门响了一声，没再响。"
    "宋青的耳朵朝门口偏过去，尾巴压平了。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，后头有人推门。"
    "铁掌柜的爪在围裙角上擦了两下，转身朝台阶走去。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "看门的，没吩咐不许下来。"
    "霍山把坛里的油布卷整个捧了出来，抱在臂弯，退到灯照不到的坛影里。"
    "沈锋的斗笠檐压低，遮住了油灯的反光，只留半张脸在光边上。"
    "窖底只剩算盘上一颗珠子还在晃，晃了两下停住。"
    jump vn10_ch25

# ---------- Ch25 ----------
label vn10_ch25:
    $ vn3_bgm("tension")
    scene bg vn10_hou_xiang_zhai_dao  # asset-inject:bg
    # CG: CG26《雪巷出城》已改挂 E2 分头出城节拍；本章墙根伤者场景不挂 CG26。
    "窄巷出城的道口，夜露打湿青石板，两道辙印一路延伸到巷口，檐灯把湿路照出一道反光。"
    "沈锋扶着霍山走出账房，虎背裹在斗篷里，肋下那侧布料浸出一片暗色，脚步没停。"
    "血从左边肋下渗出来，湿了三层，贴在毛上发黑；人沿湿巷往外走。"
    "沈锋侧半步替他挡住巷口的风，目光先看道口，再顺着湿墙一路扫过去。"
    $ vn3_focus("shenfeng", "angry")  # asset-inject:focus
    shenfeng "肋下穿，没伤肺。"
    $ vn3_focus("huojun", "angry")  # asset-inject:focus
    huojun "我知道。"
    "霍山笑了一声，笑到一半变成咳，咳出来的东西落在他自己摊开的掌心里。"
    "他看了那掌心一眼，把指头收拢，血在爪垫的纹路里没干。"
    "两人退回馆内后室，门帘一落，巷口的夜风被隔在门外。"
    "宋青端着一盆热水进来，水面上漂着半条撕开的白布，他走得慢，盆沿一滴没洒。"
    $ vn3_focus("songqing", "angry")  # asset-inject:focus
    songqing "师父，布我撕好了，还有酒。"
    "宋青把盆放在桌腿边，尾巴竖成一根棍，压不住地来回摆。"
    "沈锋伸手去解霍山的斗篷带子，霍山的手先一步按住铜扣。"
    $ vn3_focus("huojun", "sad")  # asset-inject:focus
    huojun "先喝酒。"
    $ vn3_focus("shenfeng", "sad")  # asset-inject:focus
    shenfeng "先止血。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "肋下这个口子，缠上布也是白缠。"
    "沈锋把爪收回来，拿袖口擦了一下葫芦，擦了两下停住。"
    "他起身从柜格里摸出一只粗陶碗，墩在桌上，指头在碗沿敲了两下停住。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "酒伤气。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "气本来就在漏。"
    "霍山自己伸手够桌上的酒坛，爪尖搭在坛口，没抬起来，等沈锋倒。"
    "沈锋提壶，壶把转向自己，壶嘴对着门，倒了大半碗，碗里的酒晃出一圈边。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "喝半碗。"
    "霍山把碗端起来，一口喝到底，碗墩回桌面，木桌震了一下。"
    "宋青把白布递过去，走到一半，霍山的偏头先动了。"
    "沈锋的爪跟着布条走，布条压上肋下的时候，霍山肩膀一沉，往墙那边偏了半个头。"
    "布条贴空，从毛上滑下来，落在草垫边上。"
    $ vn3_focus("songqing", "sad")  # asset-inject:focus
    songqing "霍爷，你别动。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "缠不上。"
    "宋青又要去捡布，沈锋抬爪按住他的手腕，按了一下就松开。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "他不让。"
    "宋青的尾巴停了半息，短刀在腰侧出半鞘，他自己又按了回去。"
    "沈锋重新蹲下去，把那截滑落的布条捡起来，抖开，铺在自己膝盖上。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "那我换个问法。"
    "霍山的金眼从灯底下转过来，没缺的耳朵先朝沈锋偏了一下。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "问。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "铁掌柜那本册子，你翻到第几页了。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你问我这个。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "我数你的血。"
    "霍山笑，这回笑完整了，笑完抬爪按了一下领口那枚旧铜扣。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "翻到第三页，就是朔州关入册那一页。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "往下翻了吗。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "刀还横在桌上，我腾不出爪。"
    "重刀九斤，横在桌面上，刀尖朝着霍山自己的胸口，刀柄留在外侧。"
    "沈锋的目光在刀柄上停了一停，又回到肋下的洞口。"
    "血在草垫上洇出一个巴掌大的圆，还在往外扩边。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "布压不住，就得用火。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "灯在这儿。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "火烙上去，你昏过去，我按不住你。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长的旧账，一页没对完。"
    "宋青在旁边张了张嘴，先喊了半个字，又把话咽回去。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，我先去烧水。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "把灶里的火拨大。"
    "宋青退出去，脚步声在账房外头拐了个弯，盆沿的水泼出去一小片。"
    "沈锋把膝盖上的布条叠成四折，压在自己爪心底下。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "旧账对完了又怎样。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "对完了，我这条命才轮得到你接。"
    "灯芯爆了一下，桌面上那摊酒影跟着晃，重刀的黑纹在刀身上压出一条线。"
    "霍山摊开掌心看了看，血已经半干，他把爪收拢，搭在铜扣上没再拿开。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "你先让我把布压上。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "压不住。"
    "沈锋把布条从爪心底下抽出来，往霍山那边递了半尺，停在半空。"
    "霍山的眼睛看着那截布，没躲，也没凑，耳朵朝后压平了一瞬。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "沈锋。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你那壶酒，壶嘴还对着门。"
    "沈锋低头看了一眼壶嘴，把壶转了半圈，壶嘴对着草垫这边。"
    "他把那半尺布又往前送，布条搭上霍山的肋下，湿布贴着湿毛。"
    "霍山的手抬起来，停在布条上方一寸，没按下去，也没推开。"
    "灶膛的火光从门缝里透进来一线，落在草垫边上那摊血上。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "疼就出声。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长疼的时候没出过声。"
    "沈锋的手停在那儿，布条底下血又热了一层。"
    "他把布条四折的那一面翻开，重新压正位置，掌心加了三成力。"
    "霍山的缺角耳朵抖了一下，喉咙里滚出一声，没成咳，也没成笑。"
    "账房门外，宋青拨火的声音一下一下，火钳碰灶沿，节奏没乱。"
    "灯油矮下去半指，桌面上的重刀刀身映着灯花，九斤压着桌板没响。"
    "沈锋腾出另一只爪，从怀里的旧账里抽出一张折过的纸角，纸角上有半个旧戳记。"
    "他把纸角压在壶底下，纸边对齐桌沿，用掌根压平。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你把这个也带来了。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "第三页对完了，就翻第四页。"
    "霍山盯着那张纸角，耳朵转回来，朝着灯，朝着沈锋的方向。"
    "他的手从铜扣上挪开，按住了肋下沈锋掌背的位置，只按了一瞬。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "压吧。"
    "沈锋把膝上的火拨子取过来，灯焰凑近布条边缘，布烤出一股焦味。"
    "宋青端着热水进来，盆搁下，人横身挡在霍山和桌上的重刀之间。"
    "尾巴竖成一根棍，直直的，没再摆。"
    "草垫边的血洇到第二层，边扩到碗口大，慢慢停住了。"
    "沈锋数着血，把布条又压正了一次，掌背上的虎纹烫得发亮。"
    "桌上的酒碗空着，碗底一圈酒渍对着灯，倒映不出人影。"
    "他记下这个数：肋下一处，布四折，压到掌背发热，血止在碗口大。"
    "壶还搁在桌上，壶嘴朝着草垫这边，没对着人。"
    "沈锋把布条绕过第七道，收口处压进里层，打了个死结。"
    "结头歪了一点，他用爪背又推正了半分。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "第七道，死结，别自己拆。"
    "霍山低头看了一眼那结，喉咙里滚出一声短笑。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "打这么紧，怕我跑了。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "怕结松。"
    "霍山拇指按上领口的铜扣，蹭了两下，把扣子掖回衣里。"
    "衣襟合上，旧铜扣的棱角隔着布顶出一小块印子。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "肋下这处，压几日。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "三日。三日里换布，只换外层，死结不动。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "谁的手来换。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "我，或宋青。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "旁人呢。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "旁人手生，掀开布，血跟着就上来。"
    "霍山金眼落在沈锋右爪那根缺处，停了停。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "信任不足的人，救不全我这条命。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯。所以规矩定死，换布只此二人。"
    "宋青从灶边过来，手里拎着烫酒的小锡壶，壶身冒白汽。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，酒烫好了。灶里火我添了两块，压着没让它旺。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "守着火，别走开。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "记我账上。"
    "尾巴扫了一下柜台边，又竖回去。"
    "宋青把壶搁在霍山右手边的桌上，退半步，人仍横在那把重刀前面。"
    "半壶酒立在霍山右手边，壶嘴朝里，正对着草垫。"
    "霍山右手挪过去，没碰壶，指头在壶身烫汽上试了试温。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "肋下疼，喝了会咳。先止血。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "先止血。"
    "两人都没去碰那壶。"
    "苏三在门边站着，折扇合着，攥在爪里。"
    "他低头看了眼自己的说书袍袖口，卷起一只袖子。"
    $ vn3_focus("sujingyan", "angry")  # asset-inject:focus
    sujingyan "布不够了吧。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "数过，外层要三条备换。"
    "苏三把折扇插进腰带，两手捏住里衣下摆。"
    "布帛撕开一声，他顺着缝撕下第一条约两指宽。"
    $ vn3_focus("sujingyan", "sad")  # asset-inject:focus
    sujingyan "苏某这条袍子新做不满两月。"
    "第二第三条跟着下来，撕口齐着针脚，省得散边。"
    "他撕得慢，一条一条码在桌角，码到第七条停手，抚平了每条的折角。"
    "里衣空了大半，他拢了拢外袍，把腰带又紧了一扣。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "苏先生，我来码。"
    "宋青伸手把七条布捧过去，按宽窄分作两摞。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "宽的三条换外层，窄的垫里。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "记下。"
    "沈锋摸出怀里炭笔，在账纸背面画下两道记号，一宽一窄挨着。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "肋下一处，外层三条，垫里四条，死结不动。"
    "霍山看着那页纸，喉咙又滚出一声笑，笑到一半转成咳。"
    "咳了两声，他按着肋下停住，摊开掌看了看，再收拢。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "账纸背面记我。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "记的是伤。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "伤在人身上，就是记我。"
    "沈锋没答，把炭笔收进怀里，账纸压在空碗底下。"
    "灶火哔剥响了一声，宋青添的柴压住了火头，光矮下去半寸。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，酒凉了再烫一壶。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "凉了再烫。现在谁也不喝。"
    "半壶酒立在霍山右手边，白汽散尽，壶身摸上去只余一点温。"
    "血洇的第三层布边，干成了一个深色的圈。"
    "沈锋记下这个数：七道死结，七条布，宽三窄四，酒未开壶。"
    "宋青蹲到灶前，把酒壶坐上铁架，火苗舔着壶底转了一圈。"
    "他用三根指头扶壶颈，隔一会儿就把壶挪半寸，让热走得匀。"
    "壶嘴冒出细汽，他凑近闻了一下，又缩回去。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，这个火候行不行，再大就滚了。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "不滚，冒汽就够，滚了酒烈。"
    "苏三把折扇收进袖里，解开里衣上头两颗布扣。"
    "他把里衣下摆抻平，顺着布纹撕开第一道口子，布响得很脆。"
    "撕到一半他停手，把那一条抻直，量了量霍山臂上的伤处。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "沈爷，一条太窄，我撕成两指宽的。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯，两指宽，缠三圈压住布边。"
    "霍山坐在长凳上，右臂搭在桌沿，布卷底下露出血圈的边。"
    "他看着苏三撕布，拇指按了按领口的铜扣。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "这布是你自己穿的吗。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "苏某就这一件里衣，撕完当打赤膊的说书人。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "回头赔你一件。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "先记账上，跟徒弟学的。"
    "宋青在灶边回头插了一句，尾巴尖翘起来又落下。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "记我账上也行，苏先生，反正月底见真章。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "你账上已经欠了两碗酒面。"
    "苏三撕完第二条，把布条叠齐压在膝上，撕第三条时换了只手。"
    "爪垫磨过布面，撕口走得歪了一点，他把歪的那条抽出来摆在最底下。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "这条做压尾，凑合用。"
    "灶上的壶响得更细了，宋青用布垫着把壶提下来半寸，火苗矮了些。"
    "他盯着壶嘴的汽，汽稳了才把手松开。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，汽稳了，先温着。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "放着，谁也别动。"
    "霍山看了一眼那壶，没伸手。"
    "他换了个坐姿，左耳朝门那边偏了偏，门外只有风刮檐角的声。"
    "铜扣又被拇指蹭了两下，蹭完塞回衣襟里，布面抚平。"
    "宋青看了一眼那个动作，没问，往灶里又添了小半根柴。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "霍爷，您那扣子是不是旧物，我瞧您老摸它。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "旧物。"
    "沈锋抬眼扫了一下，又落回账纸上，炭笔在指间转了半圈。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "旧物少问。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "哦。"
    "宋青耳朵塌了塌，转身继续看火，尾巴垂下来贴着腿。"
    "苏三撕到第五条，把叠好的四条码成一摞，用掌根压平。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "还要几条。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "七条，宽三窄四，一条都不许少。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "苏某记下了，宽三条缠伤口，窄四条固定。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你说得比大夫还细。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "台上说书练出来的，列位听着细，其实苏某手没缝过针。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "那今晚你只管递布，缠的活我来。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "缠的活我来，你那手按不稳布边。"
    "霍山笑了一声，笑到一半咳了，咳完把左掌摊开看了看再收拢。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "行，你来。"
    "宋青趁这个空把壶又端起来掂了掂分量，壶底蹭着掌心还热。"
    "他步子压得慢，端壶走到桌边，一滴没晃洒，搁下时壶嘴朝外。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，烫好了，搁这儿了。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "先摆着。"
    "白汽从壶嘴冒出来，在灯下散成薄薄一层。"
    "苏三撕完第七条，把七条布理成一摞，宽三条在下，窄四条在上。"
    "他把这一摞推到沈锋手边，掌根又压了一下。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "七条，齐了。"
    "沈锋伸手按了按布摞的厚度，点了一下头。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "放下，等血圈再干一层再缠。"
    "霍山看了一眼那摞布，又看了一眼酒壶，右手在桌沿上敲了两下停住。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "酒好了也不喝，布齐了也不缠。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "等你咳完这阵。"
    "霍山又笑，这回没咳，把脸转向灶火那边，火光照着他眉骨的刀疤。"
    "铜扣在衣襟里没再响。"
    "灶火塌了一截，沈锋拿火钳把炭往中间拢了拢。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "再等等。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "等什么。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "等血圈干透，缠上才不渗。"
    "霍山把右手摊开，掌心的旧茧对着灯看了看，又收拢成拳。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "十年前你给我兄长包扎，也是这套讲究。"
    "沈锋没接话，把火钳靠回灶边，转身从柜里取出一只陶罐。"
    "罐口封着蜡，他爪甲抠开一角，倒出半把灰白的药粉在窄布条上。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "止血的，青隘自己配的，比朔州的强。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "朔州的药也是他配的。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯。"
    "苏三在旁边站着，折扇合在爪里，扇骨抵着掌心。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "沈爷，七条布，够裹三层。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "够了。"
    "宋青从门口探进半个身子，手里拎着一壶刚烫的黄酒。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，酒烫好了。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "放桌上，先给霍爷满一碗。"
    "宋青走到桌边，把壶放下，提壶倒酒，碗底磕了一下桌面。"
    "尾巴竖成一根棍，耳朵朝霍山那边偏着。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "小兄弟，手稳。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "……记我账上，这碗算我请。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "请我做什么。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "不做什么。"
    "霍山端起碗，没喝，先把碗墩在桌上，指头在碗沿敲了两下停住。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你这徒弟，话说一半就跑。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "他跑他的，你喝你的。"
    "宋青的尾巴垂下去半截，人却没退，横身往霍山前面挪了半步。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，先缠布还是先上药。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "药粉撒在伤口上，再缠。"
    "沈锋把那摞布拿过来，抽出最上面一条，抖开，对折。"
    "他捏住霍山的左腕，把袖子往上撸到肘弯。"
    "伤口在肘下三指处，一道斜口，血圈已经发暗。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "看什么，动手。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "口子深，边上有旧疤，我下布轻一点。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "轻什么，我又不是纸糊的。"
    "他笑了一声，笑到一半咳出声，把脸别向灶火。"
    "药粉撒下去，霍山的爪尖在桌面上抠了一下，木屑翘起一小片。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "霍爷，忍着点，这药性烈。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "烈好，烈了记得住。"
    "沈锋开始缠布，一圈压半圈，绕过肘弯，收头时打了两个结。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "三天别沾水，七天别提刀。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "七天。"
    "他把缠好的胳膊抬起来对着灯看了看，又放下。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长当年七天也提了。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "所以他没有第七天。"
    "霍山不说话了，左手把桌上的酒碗端起来，一口喝掉半碗。"
    "苏三把撕剩的碎布收进袖袋，折扇换到左手。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "沈爷，夜深了，苏某先回台子那边收拾醒木。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "走后门，别过长街。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "晓得。"
    "他朝霍山拱了拱爪，扇子往袖里一插，出门时脚步比来时轻。"
    "宋青还站在原地，眼睛盯着霍山缠布的胳膊。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "小兄弟，你还站着做什么。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "我怕你半夜翻身压着伤口。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你这徒弟，管得宽。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "他管的是我，你借宿一晚，顺带的。"
    "霍山又笑，这回没咳，左手把碗底最后一口酒喝干。"
    "他把空碗推到桌子中间，拇指在衣襟的铜扣上按了一下。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "再满一碗。"
    "宋青看了一眼沈锋，沈锋点了下头，宋青提壶给他续上。"
    "酒线细，倒得慢，尾巴却慢慢松下来，垂在腿边。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "霍爷，慢些喝，锅里还有。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "锅里还有就好。"
    "沈锋把药罐重新封上蜡，指腹把罐口的蜡抹平，放回柜里。"
    "他回身坐下，把腰刀从桌上挪到膝边，刀尖朝内。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "喝完这碗，去里屋睡。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "睡不着。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "睡不着就躺着听雨。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "没下雨。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "房檐滴露，一样。"
    "霍山端着第二碗，没喝，先搁在唇边停了片刻。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "沈锋。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "天亮后我要去黑水陂。"
    "沈锋擦葫芦的手停了一下。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "去那里做什么。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "看我兄长的旧船，沉在陂底，我要看一眼。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "一个人去不稳。"
    "灶火又塌下去一层，屋里只剩灯苗和酒气。"
    "宋青的手已经按在了腰侧短刀的柄上，自己又松开。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你点头，我一个人去。你摇头，我也一个人去。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "天亮再说。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "好，天亮再说。"
    "他把碗里的酒一口喝干，碗底朝上扣回桌上，指头在碗底敲了一下。"
    "灯苗跳了两下，灶膛里最后一块炭裂开，火星溅出来落在灰里灭了。"
    "霍山扶着桌沿站起来，缠布的胳膊垂在身侧，往里屋的门走。"
    "走到门边他停了一步，回头。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你徒弟这碗酒，记我账上。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "……不用。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "记账。"
    "门帘落下，脚步声进了里屋，木板响了两下就没了声。"
    "宋青站在原地，看着那碗扣着的空碗。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，他真的记账了。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "记下了。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "把碗收了，酒壶封上，明早我还得去柜上。"
    "宋青把碗和壶摞起来，端着往柜台走，尾巴尖扫了一下门框。"
    "沈锋一个人坐在桌边，把擦了一半的葫芦接着擦完。"
    "灯油浅了，他把灯芯捻短了半寸，火苗矮下去。"
    "桌面上还留着霍山爪尖抠起的那一小片木屑，他伸手把木屑捏起来，丢进灶膛。"
    "灶膛里火星亮了一下，暗了。"
    "沈锋把灯吹熄，摸黑往柜台那边走。"
    "黑地里，柜上的算盘珠子被宋青拨得一声一声响。"
    "算盘珠子响了一阵，停了。"
    "宋青手里还捏着半截麻绳，绳头绕在木牌上，绕了两道。"
    "他抬眼看了看黑地里的柜台，又低头把绳结收紧。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，账房那盏灯还有油吗。"
    "沈锋从柜台底下摸出火折子，吹了一口。"
    "火苗立起来，照见他半边吻部的银毛。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "有油，省着点用。"
    "宋青把木牌塞回衣襟，拍了两下。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "霍爷那把刀，真有九斤。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "看着门口。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "他指头那么一按，铜扣就陷下去半分。"
    "沈锋把火折子搁在灯座边，拿袖口擦了擦腰间酒葫芦。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "你数账，别数人家扣子。"
    "宋青尾巴垂了一下，又竖起来。"
    "他伸手把算盘拨回原位，珠子归了槽。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "欠账那笔，月底见真章。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "记你账上。"
    "前堂那边传来椅子腿蹭地的响动。"
    "宋青耳朵先转过去，爪按在刀柄上。"
    "沈锋提灯往门帘走，帘缝里漏出一线黄光。"
    "霍山坐在桌边，重刀横在桌上，刀尖对着自己胸口。"
    "他面前那只酒碗空了，碗底朝天。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "沈锋。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "不急。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你这酒，后劲长。"
    "霍山笑了，笑完咳了一声，把碗往桌上一墩。"
    "指头在碗沿敲了两下，停住。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "再来一碗。"
    "宋青从帘后钻出来，端起烫在灶上的酒壶。"
    "他走得慢，壶嘴一滴没洒，放到霍山手边。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "霍爷，壶烫，垫了布。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "好。"
    "霍山倒酒，倒到七分满就停了手。"
    "他喝了一口，拇指按在领口的旧铜扣上。"
    "铜扣磨得发亮，扣面上一道旧划痕。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "这扣子，是我兄长的。"
    "宋青的耳朵竖起来，尾巴僵在半空。"
    "霍山把碗放下，摊开右掌看了看，又收拢。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "朔州关的册子上有我的刀，也有他的。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "册子记了一笔，人没回来。"
    "宋青爪把衣襟按住，木牌的绳头从领口露出来一点。"
    "霍山的眼睛扫过去，在那截绳头上停了一息。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你那牌子，正面刻的什么。"
    "宋青退了半步，横身挡在柜台前。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "客官问这个做什么。"
    "霍山又笑了一声，这回没咳。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "不做什么，随口问。"
    "他端起碗，把酒喝干了。"
    "沈锋站在帘边，斗笠推上头顶半寸。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "霍山，你的刀尖，还对着自己。"
    "霍山低头看了一眼，伸手把刀转了半圈。"
    "刀尖朝外，朝着门。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "十年了，没人对我说这句。"
    "宋青去收空碗，爪碰到桌面那片旧划痕，停了停。"
    "霍山收刀入鞘，一声。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "天亮前，我走后门。"
    "沈锋把灯芯捻长了一分。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "后门的门闩，我徒弟换过新的。"
    "霍山的耳朵动了动，缺了一角的左耳没跟上。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "那更好，别在半道掉下来。"
    "宋青把碗摞好，端去灶边，尾巴扫过柜台帮。"
    "算盘珠子又响了一声，是他肘子碰的。"
    "霍山从怀里摸出一小串铜钱，数了数。"
    "他把钱压在壶底下。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "酒钱，多的记在他账上。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "哪笔账。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "月底见真章。"
    "宋青的尾巴竖成一根棍，耳朵却耷了半边。"
    "沈锋提着灯，往灶膛里添了一块柴。"
    "火光照到墙角，那里立着一根门闩，新木的茬口发白。"
    "霍山的爪在鞘上按了按，站起身。"
    "椅子腿在地上蹭出一道响，停住。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "水烧上了吗。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "烧着，灶上那壶。"
    "霍山点点头，朝后门的方向看了两眼。"
    "门板缝里透进来一线夜风，吹得灯苗偏了偏。"
    "宋青拿一块干布，把桌面那圈酒渍擦掉。"
    "布过刀鞘底下时，他放轻了爪。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "霍爷，这鞘上的皮，裂了道口。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "裂了三年，没换。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "掌柜的柜上有硝好的牛皮。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "月底再说。"
    "沈锋把壶提起来，掂了掂，剩小半壶。"
    "他给霍山那只碗又续了七分。"
    "壶嘴转回去，对着门。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "喝完这碗，水就开了。"
    "霍山捧起碗，没喝，先看碗底的裂。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你这碗也有裂。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "裂了十年，没换。"
    "霍山笑出声，这回咳得长，咳完把酒喝了一半。"
    "宋青把干布搭在柜角，绳头又从领口滑出来。"
    "他伸手把木牌按回衣襟里，按了两下。"
    "霍山的眼睛落在那只爪上，没说话。"
    "灶上的水壶响了，声音从细到粗。"
    "霍山放下碗，碗底磕在桌上，一声。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "沈锋，后门那条道，通哪儿。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "通黑水陂，再往前是渡口。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "走多久。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "快走，一炷香。"
    "霍山的爪把鞘口的皮裂捏住，捏了一下，松开。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "够了。"
    "宋青从灶上取下水壶，倒进一只粗陶盆，热气腾起来。"
    "他把一块叠好的布浸进去，拧了拧，递过去。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "擦手。"
    "霍山接了，厚掌把布摊开，慢慢擦。"
    "擦完他把布叠回原样，放在盆沿上。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你这徒弟，手脚利索。"
    "沈锋没接话，拿袖口擦了一下空酒葫芦。"
    "葫芦口朝天，他擦了三下，收回腰间。"
    "霍山把领口铜扣又按了一下，扣面那道划痕对着灯。"
    "灯苗晃了晃，划痕里的暗色深了一分。"
    "宋青收拾碗筷，把两只碗摞进木盆，端着往灶边走。"
    "他过霍山身后半步时，尾巴压低了，贴着腿。"
    "霍山站起来，重刀提在爪里，九斤的分量压得手腕沉了沉。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "灯，借一步。"
    "沈锋提灯绕过柜台，走到后门边，把门闩拉开半截。"
    "门缝里灌进来夜风，吹得灯苗贴着灯罩。"
    "霍山站在门槛内，回头看了一眼说书台的方向。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "台上那位，上月说的哪本。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "旧版话本，真事编的。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "谁请的。"
    "沈锋把灯提稳了，没答。"
    jump vn10_ch26

# ---------- Ch26 ----------
label vn10_ch26:
    $ vn3_bgm("day")
    scene bg vn10_da_tang_xi_jiao_san_zuo  # asset-inject:bg
    # CG: CG27《回望灯》：灯亮，门没关（沈锋、霍山）
    "黄昏的光从大堂斜进来，落在柜台前那半坛没喝完的酒上。"
    "赵钧站在柜台边，捕快服下摆还沾着街上的土。"
    $ vn3_focus("zhaojun", "angry")  # asset-inject:focus
    zhaojun "沈爷，霍爷，都在，正好。"
    "霍山进门前先用没缺的耳朵扫了一圈堂子，才把重刀解下横放桌面，刀尖朝自己胸口。"
    $ vn3_focus("huojun", "angry")  # asset-inject:focus
    huojun "结案怎么个结法，你先说。"
    "赵钧从怀里把油布包拢出来，绳结是死扣，他用爪尖挑了三下才挑开。"
    "包里是两册账册，边角磨得起毛，戳记朝上。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "斗殴私了，这是官面能认的那一笔。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "人证物证都对上了，罚没的手续我带来了，账册按例焚毁。"
    "霍山的拇指按在领口铜扣上，没松。"
    $ vn3_focus("huojun", "sad")  # asset-inject:focus
    huojun "私了。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长那一笔呢。"
    "赵钧伸手摸了一下腰牌，又把手放下来。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "旧案另册，归了档，候重审。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "卷子我重录了十年，哪一年缺什么，页脚我都注了补字。"
    "他把其中一册账册折进一方粗布里，勒了三道，放在柜台最外侧。"
    "另一册提在爪里，走向后院的方向。"
    "苏三从说书台后绕出来，折扇在爪里合着，扇骨上还留着裂口的茬。"
    $ vn3_focus("sujingyan", "angry")  # asset-inject:focus
    sujingyan "捕头，焚册的火，苏某能去看一眼么。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "官物过手，看可以，站远些。"
    "苏三的尾尖拍了拍台沿，乱半息才停。"
    "沈锋坐在西角老位子，袖口蹭着酒葫芦，始终没抬眼。"
    $ vn3_focus("shenfeng", "angry")  # asset-inject:focus
    shenfeng "铺子封不封。"
    "赵钧在门口停了半步，膝盖响了一声才站稳。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "斗殴那一笔结了，铺面是营业的铺面，捕衙的东西不封。"
    $ vn3_focus("zhaojun", "confident")  # asset-inject:focus
    zhaojun "该搁的地方，我把手续搁柜台上了，到了地方你自然看得见。"
    "他挡了半边门口，把那方粗布翻开一角，给街面上过路的人看了半页纸。"
    "街上看热闹的散了两个，剩下三个没动。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "重审要多久。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "卷子递上去，排队。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "我经手的卷子，页脚注了补，上头看得见。"
    "沈锋把擦好的葫芦搁下，提起壶给自己倒了一碗，壶把转向自己，壶嘴对着门。"
    $ vn3_focus("shenfeng", "sad")  # asset-inject:focus
    shenfeng "嗯。"
    "赵钧提着那册账册进了后院，火盆在院角，炭是干的。"
    "他蹲下去，掌垫压了一下火盆沿，两息才松开。"
    "账册撕成散页，一页一页送进火里，戳记那面朝下先烧。"
    "火光照在他灰白的口鼻上，纸灰往上飘，落回他肩头。"
    "苏三站在台阶下数着页数，报数还是台上腔，数到最后一页停了。"
    $ vn3_focus("sujingyan", "sad")  # asset-inject:focus
    sujingyan "四十七页，一页不少。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "存根拆了另订，跟我走。"
    "他把油布包重新拢回怀里，绳结扣死，站起身拍了两下膝盖上的灰。"
    "火盆里的纸烧透了，赵钧用火钳压了压，压平。"
    "大堂里，霍山把那碗没动过的酒端起来，一口喝净，碗墩在桌上，指头敲两下停住。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "铺子不封，那我今晚就住这儿。"
    "沈锋把壶往霍山那边推了半寸。"
    "柜台上那方粗布压着手续，边角被穿堂风掀起来，又落回去。"
    "赵钧把案卷折好，勒了三道绳，绳头收进案卷夹层里。"
    "他从柜台借了纸笔，就着灯写结案底稿，掌垫压住纸角。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "斗殴案，伤者医药钱，铺子垫付，记在台账上。"
    "铁掌柜从账房取来台账，翻开新页，蘸墨记了数目，画押。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "药钱三吊二，柜上出的，捕衙的东西回头报账。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "嗯，归了档。"
    "他写完最后一行，吹了吹墨，把底稿压在粗布底下。"
    "底稿末尾一行，字小，端端正正。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "黑水陂旧案，另册，候重审。"
    "苏三站在说书台边，手里捏着那本撕了封面的旧话本。"
    "封面摊在台上，那页撕去一半的旧话本，纸茬翻着白。"
    "他折了两折，又折两折，折成一只小纸船，放在柜台上的空碗里。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "列位，这本算是烧了，下一本，苏某起个新名。"
    "沈锋坐在西角老位子，拿袖口一下一下擦酒葫芦。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "叫什么。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "对饮。"
    "苏三说完，扇子合上，尾尖拍子乱半息，又停了。"
    "沈锋没接话，提壶给自己倒了一碗，碗空了才放下壶。"
    "霍山把重刀横放桌面，刀尖朝自己胸口，坐回凳子上。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "斗殴案就这么结了。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "官面结案，该搁的地方搁了。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "旧案呢。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "录供已齐，旧案定性：卖路雇凶，伏击致死。主谋铁掌柜钱通，把霍川一行的走道路线卖给北门溃兵，雇石下手；石为从犯，一并收押，候重审定罪。"
    "霍山拇指按了按领口的铜扣，按了两下，松开。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "沈锋呢。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "过所保人，失察藏卷十年，不坐同谋；领旧错，另册录供，随我回衙补录。"
    "赵钧摸了摸腰牌，摸完把手放回案卷上。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "我十年没搁下的卷子，不差这几日；人证物证都在卷里。"
    "宋青从后院进来，怀里端着叠好的围裙，在门槛外收住脚。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，围裙是叠着烧，还是收着。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "在押的归在押，围裙按线分，线外的不动。"
    "宋青应了一声，把围裙搁在线内的条凳上，退回线外站着。"
    "苏三下台前把折角抚平两回，把撕剩的书页拢成一摞。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "捕头，公开的进度，苏某台上能说几分。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "说铺子重新开张，说斗殴了结，说到另册为止。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "再往下呢。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "再往下，官物。"
    "苏三把书页抱进怀里，往账房走，扇骨在臂弯里敲了敲。"
    "霍山盯着那条线看了一会儿，伸爪在线上虚划了一道。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "线里头有什么。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "案子。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长的名字在不在里头。"
    "赵钧掌垫压住刀柄，压了两息，才松开。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "霍爷，我说的每一句，归档的都算数。"
    "霍山摊开掌看了看，收拢，把重刀收回背后，收刀入鞘一声。"
    "沈锋把壶放回原处，斗笠往前推半寸，压住桌角。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "老位子，明晚还在。"
    "赵钧把台账上药钱那一页看了一遍，页脚注了个'补'字。"
    "他挡了半边柜台，把底稿给铁掌柜看了半页，收回，折好。"
    $ vn3_focus("qiantong", "neutral")  # asset-inject:focus
    qiantong "捕头，这一行另册，柜上要不要记。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "柜上不记官物，记你垫的药钱就行。"
    "铁掌柜合上台账，把台账压回粗布底下，边角捋平。"
    "大堂里灯芯烧短了一截，火盆里最后一点纸灰塌下去。"
    call vn10_cg_mount_cg27  # CG 挂载: cg27
    "那只纸船浸了底，稳稳停在碗底，没有翻。"
    jump vn10_ch27

# ---------- Ch27 ----------
label vn10_ch27:
    $ vn3_bgm("night")
    scene bg vn10_zhang_fang  # asset-inject:bg
    # CG: CG28《刀与酒》：一年后同日，刀挂墙酒温炉，壶嘴转向桌内（沈锋、霍山）
    "账房的灯芯结了花，沈锋拿爪尖掐掉。"
    "桌上摊着一张旧官路图，四角用酒碗压住。"
    "赵钧坐在门边条凳上，油布包搁在膝头，绳结没解。"
    $ vn3_focus("songqing", "angry")  # asset-inject:focus
    songqing "师父，霍爷，天亮前城门不开，走也只有一条北道。"
    $ vn3_focus("huojun", "angry")  # asset-inject:focus
    huojun "北道我认得，过了黑水陂，三天到关。"
    $ vn3_focus("huojun", "sad")  # asset-inject:focus
    huojun "人走，刀走，话留在哪儿。"
    "沈锋把图上北道那一段拿指腹抹平，抹了两遍。"
    $ vn3_focus("shenfeng", "angry")  # asset-inject:focus
    shenfeng "话留在这儿，就是案卷里一页。"
    $ vn3_focus("shenfeng", "sad")  # asset-inject:focus
    shenfeng "带走，就是你们俩路上背着的一块。"
    "宋青的尾巴竖起来，扫了一下凳腿。"
    $ vn3_focus("songqing", "sad")  # asset-inject:focus
    songqing "我不背。要背也背卷子，不背话。"
    "霍山拇指按了按领口的铜扣，按了两息。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "公开，案子就活了。压着，人就死了第二回。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "沈锋，你说哪头。"
    "沈锋拿袖口擦了一下腰间的酒葫芦，擦的是空葫芦。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "卷子在捕头膝上，我看卷子。"
    "赵钧摸了摸腰牌，没掏油布包。"
    $ vn3_focus("zhaojun", "angry")  # asset-inject:focus
    zhaojun "官物。该搁的地方，只有两处。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "一处归档，一处随主。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "归了档，三十年后有人翻。随了主，路上就没了。"
    "宋青把短刀出半鞘，又自己按回去。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "掌柜的还欠我三个月工钱，记我账上那笔还没算。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，你要走，得先教我把柜台盘清。"
    "沈锋没接这句，把图上南边一段折了个角。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "徒弟，把后门那根门闩取下来。"
    "宋青愣了一下，尾巴先动，人后动。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "后门从来不闩的，师父。"
    if flag_后门钥匙:
        "那夜借下的后门钥匙还压在柜台抽屉里；后路留过活口，今夜才敢连前门也一起敞开。"
    else:
        "那夜后门上了死闩，后路没留；今夜拆闩开门，是把当年堵死的退路一并放了出来。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "前门今晚也别关。"
    "宋青去取门闩，脚步到门口停了半息，又回头。"
    "赵钧膝头油布包被他掌垫压住，按了好一会儿才松开。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "沈爷，门开着，夜里的风就进得来。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "风进来，话就藏不住。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "藏了十年，够了。"
    "霍山笑完咳了一声，拿碗在桌上墩了墩。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长的案，压在青隘十年，也算青隘替我背着。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "公开一半，还是全公开。"
    "沈锋把酒壶提起来，壶把转向自己，壶嘴对着门口。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "全公开，说书的明天就有词。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "一半，卷子里少一页。"
    "宋青从门边回来，手里攥着那根门闩，立在师父身侧。"
    "苏三推门进来，折扇合着，没开。"
    $ vn3_focus("sujingyan", "angry")  # asset-inject:focus
    sujingyan "沈爷，门没关，我就进来了。"
    $ vn3_focus("sujingyan", "sad")  # asset-inject:focus
    sujingyan "台上的词，苏某备了两版。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "一版天亮开讲，一版压箱底。"
    "沈锋抬眼看他，看他爪里那把裂过的扇子。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "说书的，哪一版好。"
    "苏三把扇骨茬口对着灯看了看，合扇放上台面。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "开讲那版。压箱底的，苏某写了十年也写不圆。"
    "霍山摊开掌看了看，又收拢。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "那就定。天亮，卷子归档，人走北道。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "门，开着。"
    "赵钧把油布包的绳结死扣又紧了半道，搁到桌角碗边。"
    "宋青把门闩立到墙根，退到柜台边，从怀里摸出一枚铜钱，放在灯下。"
    "灯芯又结了个花，没人去掐。"
    "沈锋把北道图上折角抚平，压回壶底。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "铁掌柜没来，柜上的账，明早徒弟盘。"
    "苏三先告退，出门时没带门，门板在风里晃了一声。"
    "赵钧起身，膝盖响了一下，油布包抱回怀里。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "天亮前，卷子到档房。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "沈爷，北道出了陂，就不是我的街面了。"
    "沈锋拿空碗碰了碰他那只碗，没倒酒。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯。"
    "赵钧出门，门板又晃了一声，没人去关。"
    "灯下的铜钱躺在账本上，宋青用指头把它推到账本折缝里，夹住。"
    "霍山解下重刀，横放桌面，刀尖朝自己胸口。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "酒，倒一碗。碗空了再说走的事。"
    "沈锋提壶，倒了一碗，酒线断了才收壶。"
    "碗里的酒映着灯，晃了两晃，停了。"
    "碗底磕在桌面，指头在碗沿敲两下，停住。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "好酒。比我兄长存的那坛差一点。"
    "沈锋拿袖口擦葫芦，擦了一下，又一下。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "差的哪一点。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "他埋酒，坛泥封上按一枚铜扣。"
    "霍山拇指按住领口那枚铜扣，按了一下，没拧下来。"
    "宋青端着烫壶站在桌边，尾巴竖成一根棍。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，酒窖那几坛，也有按过东西的泥封。"
    "沈锋收壶，壶把转向自己，壶嘴对着门。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "哪一坛。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "最里头，旧坛，泥封里有半个硬印。"
    "霍山笑了一下，笑到一半咳了，咳完把铜扣拧了下来。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "陪酒的东西，得进坛。"
    "他起身，重刀留在桌上没动，掌心托着铜扣走向后门。"
    "沈锋跟上，宋青提灯走在前头。"
    "灯照到最里头那排，三只旧坛靠墙，泥封发黑。"
    "霍山蹲下，指头抠开中间那只坛的泥封一角。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "留个扣给你，也算我请。"
    "铜扣按进泥封，按到一半停了，他用拇指碾平封泥边缘。"
    "沈锋看着那半个旧硬印，看的是泥封，没看坛身。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "宋青，取账本。"
    "宋青把新账本放上柜台，头一页空着，笔搁在边上。"
    "沈锋从柜后钉子上取下木牌，绳头是新结，硬。"
    "他翻过牌背，半个旧刻痕朝里，又把牌挂回去。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，这牌记谁。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "记空着，月底见真章。"
    "宋青把木牌塞回衣襟的绳没动，绳在牌上，绕了两道。"
    "霍山回到桌边，摊开掌看了看，再收拢。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "沈锋，案子我背着。你呢。"
    "沈锋数钱，压到壶底下，数完才答。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "真酒入坛，刀上梁。案子是你的，酒是我的。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "在押的人呢。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "归了档的东西，捕头背。"
    "霍山蹲下去，把重刀拿起来，没入鞘，横抱在臂弯里。"
    "宋青上前，横身挡在柜台前，尾巴扫了一下柜台帮。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "霍爷，刀要入鞘。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "鞘在梁上。"
    "沈锋搬来木凳，踩上去，从大梁上取下铁锁和锁环。"
    "宋青扶凳腿，灯举得高了半尺。"
    "重刀挂上锁环，霍山自己伸手扣锁，扣了一声，又试了一下锁舌。"
    call vn10_cg_mount_cg28  # CG 挂载: cg28
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "钥匙呢。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "一半给赵钧，一半在牌背绳结里。"
    "霍山下来，膝盖没响，掌垫在桌沿按了两息才松开。"
    "三道门闩卸下，摞在柜台角，宋青一根一根码平。"
    "沈锋走到说书台后，拾起醒木，裂口朝下放回台板。"
    "苏三在台后收拾，把裂扇攥在爪里，扇骨茬口对着灯看了看。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "沈爷，醒木裂了，还能用吗。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "能用，裂口朝下就行。"
    "苏三把折角抚平两回，没抚平，收进袖里。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "这本话本，最后一页写什么。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "写明天开门。"
    "霍山走到桌边，把空碗墩下，指头没再敲。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "酒钱。"
    "沈锋把壶底压着的钱推过去一半，留下一半。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "一半是酒钱，一半记你账上。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "记我账上，我月底收。"
    "霍山看着那半份钱，收了，放进怀里挨着空扣的位置。"
    "大梁上的刀映着灯，鞘口朝里，锁在环上不动。"
    "宋青把灯往账本那边挪了挪，笔还搁在边上，头一页仍空着。"
    "沈锋吹了一盏灯，留一盏，坐回老位子。"
    "霍山坐到对面，碗空着，没人再提壶。"
    "灯芯结了花，宋青伸手掐掉，指头上沾了一点黑。"
    "霍山把空碗翻过来扣在桌上，碗底一圈酒渍印在木纹里。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "明晚这个时辰，我在。"
    "沈锋拿袖口擦酒葫芦，擦一下，转半圈，再擦一下。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯。"
    "宋青从柜台底下摸出一块干布，把霍山面前的桌面水痕抹了。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，新账本我搁台面上了，头一页空着。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "看见了。"
    "宋青把笔往账本边上推正，笔杆上的墨已经干了半截。"
    "他退到柜台后，尾巴扫了一下柜台沿，又停住。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "月底见真章。"
    "霍山拇指按了按领口，铜扣不在，只按到布料。"
    "他左手在桌面摊开，看了看掌纹，再收拢成拳。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长的名字，账上要不要记一笔。"
    "沈锋提壶，给自己倒小半碗，壶嘴对门没放。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "先记账，不记名。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "为什么。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "名字笔画多，墨不够。"
    "霍山笑完咳了半声，拳头顶在桌沿上。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你这话十年没变。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "十年也没什么事变。"
    "宋青端了盏温水过来，放在霍山手边，走得慢，一滴没洒。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "霍爷，夜里凉，酒别空着喝。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你叫谁。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "叫你。"
    "霍山看着那盏温水，端起来喝了一口，碗放回原处。"
    "碗底磕在木桌上，声音比先前轻。"
    "沈锋翻开新账本，纸页哗啦一声，头一页白纸映着灯光。"
    "他拿起笔，蘸墨，悬在纸上，没落。"
    "墨在笔尖聚了一滴，坠回砚台里。"
    "他把笔搁回原位，笔尖朝里。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "明天的账，明天写。"
    "宋青的耳朵动了动，尾巴垂下来半截。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "那今晚这些呢。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "记在你脑子里。"
    "宋青下巴点了一下，又偏开脸，最后什么也没说。"
    "霍山站起身，重刀还锁在大梁上，他抬眼看了一下环扣。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "刀呢。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "锁着。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "钥匙。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "在我身上。"
    "霍山盯着他看了两息，没缺的耳朵往前压了压。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你防我。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "防谁都一样。"
    "霍山坐下，膝盖顶了桌腿，桌子晃了一下，灯苗歪了歪又立直。"
    "宋青走过去，从柜台角取下白天卸的三道门闩，一根一根码齐。"
    "木闩上有旧包浆，头一道有个指节宽的凹口。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "明早开门，先上哪道。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "底下一道。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "记住了。"
    "他把三道闩摞好，最上面那道用布条缠了一圈。"
    "沈锋起身，走到说书台边，台板后头有半截扇骨茬。"
    "他用缺了一根爪的右爪把扇骨茬抠下来，捏在指间看了。"
    "茬口斜的，断口发白，没有上过漆。"
    "他把扇骨茬放在台板上，摆正。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "苏先生的扇子。"
    "宋青凑过来看了一眼，鼻子皱了一下。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "裂成两半那把。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯。"
    "醒木在台角，裂口朝下扣着，底面一圈旧墨痕。"
    "沈锋伸手把醒木翻过来，裂口朝上，缝里卡着一小片灯花灰。"
    "他吹了口气，灰散了。"
    "醒木重新扣回去，还是裂口朝下。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，这木往后还用吗。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "看苏先生回不回来。"
    "宋青把醒木用干布擦了一遍，擦完手上的布黑了一块。"
    "霍山走过来，站在台边，低头看那半截扇骨茬。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "说书的欠你酒钱。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "欠三天了。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "追吗。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "追不上人就不追。"
    "霍山哼了一声，转身回座，桌上的温水还剩半盏。"
    "沈锋回到老位子，先把壶把转向自己，壶嘴仍对着门。"
    "他从怀里摸出钱串，数了七枚，压在壶底下。"
    "铜钱在桌上摞成一叠，钱边磨得发亮。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "徒弟，明早的菜钱。"
    "宋青快步过来，接过钱，绳头在指上绕了两圈。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "记我账上还是花。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "花。"
    "宋青把钱揣进衣襟，贴着木牌放好，绳绕两道。"
    "大梁上那盏灯晃了一下，刀鞘的影子在墙上移了半寸。"
    "霍山喝完温水，把碗口朝下扣在桌上。"
    "沈锋吹熄最后一盏灯前的半截灯芯，屋里只剩一点红。"
    "新账本摊开，头一页空着，笔搁在纸边。"
    "三道闩摞在柜台角，醒木扣着，裂口朝下。"
    "宋青把裂扇的碎骨拢进掌心，一根一根码在台板后头。"
    "茬口朝灯，断处还带着半点朱漆。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，这扇骨要不要也归档。"
    "柜台后没应声，只有抹布擦过木面的声音。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "放抽屉里，别搁台上。"
    "宋青拉开抽屉，把碎骨倒进去，扇面一角折了两折压在上头。"
    "他关抽屉的手停了半息，又拉开一条缝看了一眼，才推死。"
    "后门外有脚步声，鞋底碾过石阶，慢，一步是一步。"
    "宋青的手先按上短刀柄，尾巴竖成一根棍。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "我，捕衙的。"
    "门闩响了一声，门缝里先进来一截油布包，绳结是死扣。"
    "赵钧侧身进门，先扫了一眼柜台角摞着的三道闩。"
    "他坐下时膝盖响了一声，把油布包搁在桌上，没解绳。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "沈爷，卷子到了该搁的地方。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "记下了。"
    "沈锋从柜台后出来，手里还攥着抹布，搭在肩上。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "案子归了档，今夜有人翻过故纸房。"
    "灯芯上的红点跳了一下，宋青的尾巴压低了半寸。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "窗闩是完的，土没动，就少了一页。"
    "赵钧用掌垫压着刀柄说了两息，才松开，去摸腰牌。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "少的那页，我记得字。"
    "沈锋把桌上的空碗摞起来，摞到第三只才开口。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "哪年哪月的字。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "页脚有个补字，墨淡，是我自己注的。"
    "他解开死扣，摊开油布一角，露出一沓卷子，折痕勒过三道。"
    "宋青凑近半步，又被自己按住，退回柜台边。"
    $ vn3_focus("zhaojun", "confident")  # asset-inject:focus
    zhaojun "只给沈爷看半页，剩下的，到了地方你自然看得见。"
    "半页纸上头一行缺了角，撕口发白，是新的。"
    "沈锋看完，把油布包往赵钧那边推回去，指尖没碰纸。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "翻卷子的人，留没留下别的。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "灰。衣裳上蹭下来的灰，粗，掺着麻丝。"
    "赵钧从怀里摸出一小块布片，摊在油布包上，布边毛着。"
    "沈锋拿起布片，对着灯捻凑近，先看边，再翻背面。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "守夜的呢。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "后巷口，头破了一个，人在家躺着，问不出话。"
    "宋青的爪在柜台沿上抠了一下，木头响了一声，他自己先缩了手。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，后巷那条道，我昨日送酒走过。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "明早再走一遍，走白天。"
    "赵钧把布片收回怀里，重新勒绳，扣打得比原先更紧。"
    "他起身，膝盖又响了一声，油布包拢进怀里，胳膊压住包角。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "卷子先搁我这儿，官物。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "看着门口。"
    "赵钧走到门口，手搭上闩，回头看了宋青一眼。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "徒弟，夜里少出门。"
    "门合上，脚步声下了石阶，一步一步远了。"
    "宋青把闩重新插上，插到底，又用掌根推了一遍。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，灰掺麻丝，是谁家的料。"
    "沈锋没答，把肩上的抹布取下来，叠成方块，压在新账本上。"
    "他提出酒壶，往自己那只空碗里倒了半碗，没动第二只碗。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "睡。"
    "灯芯上的红点缩了缩，宋青的短刀还出着半鞘。"
    "他自己低头看了一眼，把刀按了回去，绳结在指上勒出一道白印。"
    "新账本头一页空着，抹布的方角压住纸边，笔搁在原处。"
    "大梁上刀鞘的影子又移了半寸，停在墙角不动了。"
    "后半夜风从门缝里钻进来，灯苗歪了一下又立直。"
    "沈锋把酒葫芦的塞子按紧，袖口在葫芦肚上擦了两下。"
    "宋青没回后屋，搬了条凳坐在柜台边，短刀横在膝上。"
    "沈锋看了他一眼，没说话，把碗里的酒喝了一口。"
    "街上更声敲过两遍，第三遍还没来。"
    "宋青的耳朵先立起来，尾巴跟着绷成一根棍。"
    "后巷里有东西蹭过墙根，一声，停了，又一声。"
    "沈锋放下碗，指头在桌面上按了按。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "别出鞘，先听。"
    "宋青点头，把膝上的刀用掌心压住。"
    "蹭墙的声音挪到后门那侧，停住不动了。"
    "门板底下漏进一线灯影，影子站定，没走。"
    "沈锋起身，斗笠往桌上扣好，走过去隔着门板站了半步。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "谁。"
    "门外静了两息，一声低咳。"
    "是只熊的咳，闷，压着嗓子。"
    "沈锋的手搭上闩，又停了，先从门缝里看了一眼。"
    "门缝里露出半截捕快服的衣角，油布包的绳结卡在腰侧。"
    "沈锋抽闩，开了一人宽，人没让开。"
    "赵钧站在阶下，左肩的伤侧朝里，风把他的毛吹得贴住脖子。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "沈爷，打扰。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "这个时辰。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "官物，该搁的地方到了。"
    "他把油布包从怀里拢出来，绳结是死扣，指尖先碰了碰结头。"
    "沈锋没接，侧身让开门，自己站在灯影外半步。"
    "赵钧进门，宋青从凳上站起来，横身挡在柜台前。"
    "赵钧扫了他一眼，目光落在短刀鞘上，又抬开。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "徒弟？站得住。"
    "宋青没答话，尾巴没收回去。"
    "沈锋回到桌边坐下，把新账本上的抹布拿开，压在自己碗底。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "坐。"
    "赵钧没坐，油布包搁在桌角，离壶一掌远。"
    "宋青去灶上提了热水，烫了第三只碗，走得慢，一滴没洒。"
    "他把碗放到赵钧面前，自己退回柜台，手搭在刀柄上。"
    "赵钧解开死扣，一拉，绳头退出来，油布摊开三层。"
    "案卷露出来，折口勒了三道麻线，页脚有一行小注。"
    "他挡住半边灯，只把半页纸对着灯翻开。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "十年前黑水陂，卷子缺一页。"
    "沈锋没看纸，先看赵钧的爪，爪垫上沾着新泥。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "泥是窖口的。"
    "赵钧把那页纸翻过来，纸角有个戳记，印色发灰。"
    "沈锋这才凑近半寸，看了戳记，再看纸角，撕口是新的。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "补的。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "补的。我注了页脚。"
    "宋青从柜台边挪近两步，被沈锋抬手按住肩膀，停在原地。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，那半个戳，我见过。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "记着，别说。"
    "宋青闭了嘴，短刀又出了半鞘，他自己按回去。"
    "赵钧把纸页折回原折，勒上三道麻线，装回油布。"
    "他系扣系到一半，停住，摸了摸腰牌，又把手放下。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "后巷里那个，不是我的人。"
    "沈锋把壶提起来，壶把转向自己，壶嘴对着门。"
    "他往赵钧的碗里倒酒，倒到七分，停手，没劝。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "喝。"
    "赵钧端碗，膝盖响了一声，坐下了。"
    "门外巷子里，蹭墙的声音又起，往黑水陂那头去了。"
    "巷子里的脚步声淡下去，沈锋把葫芦收进怀里。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "黑水陂那头，我明日辰时到。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "不急。"
    "赵钧起身，油布包往怀里拢了拢，绳结又紧了一道。"
    "他走到门口，停半步，回头看了眼柜台后的宋青。"
    $ vn3_focus("zhaojun", "neutral")  # asset-inject:focus
    zhaojun "说书的，明日台上少说半句。"
    "门板合上，风从缝里挤进来，把桌上的灯压矮了一截。"
    "宋青过去收碗，指头在碗沿碰到湿的一圈。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，那个蹭墙的，脚步是外乡的。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "你怎么听出来的。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "落脚先蹭后跟，边城人不当心这个。"
    "沈锋把壶嘴那滴残酒甩进碗，壶放回柜，壶把朝里。"
    "苏三从说书台那头过来，折扇合着，扇骨在他爪里转了半圈。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "沈爷，那半页纸，我在书上编过一样的戳。"
    "沈锋的眼从灯上挪到他脸上，停了两息。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "谁递给你的本子。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "上月，一壶春外柜，一个掮客，铜钱压着话本送来。"
    "折扇在苏三爪里合死了，扇骨茬口硌着掌垫。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "掌柜的知道么。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "铁掌柜只当是寻常定钱。"
    "沈锋从怀里摸出三枚钱，压在壶底下，指头点了点。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "明日辰时前，你去外柜，把这定钱问出个来处。"
    $ vn3_focus("sujingyan", "neutral")  # asset-inject:focus
    sujingyan "问不出来呢。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "问不出来就回来，别多站。"
    "苏三把扇子插回腰后，下台前又把折角抚平了两回。"
    "霍山从角落那张桌起身，重刀提在爪里，没横回桌面。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我随他去外柜。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "你不是来喝酒的。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "酒喝完了。"
    "霍山把刀背到背后，铜扣在领口闪了一下，他拇指按了按。"
    "宋青横身到两人前头，尾巴竖成一根棍。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "我也去。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "看店。"
    "宋青的耳朵塌下去，爪子攥住腰侧短刀柄，没拔。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "记我账上，师父，这笔我记着。"
    "沈锋蹭了蹭那只空葫芦，揣回怀里，抬手掀开半扇门板。"
    "巷子里风大，吹得灯苗在柜台后歪了一下。"
    "宋青把灯扶正，去够门闩，闩落到底，声音在空堂里荡了一圈。"
    "他把地上的两只空碗摞好，捧进账房，摆在账台角上。"
    "账台上摊着旧账册，翻到的一页记着三枚钱的进项，墨还没干透。"
    "宋青盯了半晌，抽出短刀，刀尖挑开衣襟，把旧木牌挪出来看了看。"
    "牌背那半个旧刻痕对着灯，绳结头硬，他绕了两道又塞回去。"
    "后门那头有人叩门，叩了几声停下，隔一会儿又叩。"
    "宋青握刀柄的手紧了，尾巴扫了一下柜台。"
    fv_spk_001 "宋伙计，后院柴垛歪了，掌柜的让我来码柴。"
    "宋青把短刀按回鞘，走过去，先够门后的条凳，横身挡在门缝前。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "掌柜的几时叫的你。"
    fv_spk_001 "掌灯前，他亲口说的。"
    "宋青从门缝里看了眼来人的手，两只，都空着，袖口沾着柴屑。"
    "他把门闩卸了半截，门开一条缝，条凳还横在脚下。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "码柴可以，码完就走。"
    fv_spk_001 "成。"
    "看门伙计侧身进来，肩上扛着一捆柴，往院里去，脚印踩得很实。"
    "宋青跟着出去，条凳抱在怀里，退到柴垛三步外站定。"
    "后院墙根的草让风压得贴了地，墙头上没有影子。"
    "伙计码完最后一捆，拍拍掌垫，转身要走。"
    fv_spk_001 "柴码齐了，宋伙计。"
    "宋青没应声，等他的脚步出了后门，才把门重新闩上。"
    "他抱条凳回到堂里，灯比先前又矮了些，他添了一根灯芯。"
    "柜台上壶还在原处，壶把朝里，壶底压着三枚钱。"
    "宋青把条凳放到柜台边坐下，短刀横在膝上，望着那扇合死的门板。"
    "灯芯烧到半截，爆了一个小火星，落在柜台面上熄了。"
    "宋青伸手把火钳拨过的炭往灶口推了推。"
    "门板外有脚步，不急，一步一顿，踩在青石上带回声。"
    "他站起来，短刀出半鞘，尾巴竖成一根棍。"
    "脚步停在门外，指节叩了门板三下，不轻不重。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "打烊了。"
    "门外静了两息，那声音又开口，压得很低，粗粝。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "找个人，喝碗酒。"
    "宋青握着刀柄没松，往门缝那边偏了偏耳朵。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "打烊了，明天再来。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我千里路来的，就一碗。"
    "门外的人退了半步，斗篷下摆扫过门槛，声音更沉了。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你去通传一声，就说朔州来的，姓霍。"
    "宋青的手指在刀柄上换了个位置，又按回鞘里。"
    "他想起柜上那三枚钱，想起师父晌午擦葫芦的样子。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "你等着。"
    "他闩没开，隔着门板说完，转身往账房去。"
    "账房门虚掩着，里头灯亮，账本摊开压着一方镇纸。"
    "沈锋坐在灯下，袖口搭在膝上，正一下一下擦那只空葫芦。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，门口有人，朔州来的，姓霍。"
    "擦葫芦的手停了，葫芦口朝下，控了控，没有酒。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "几个人。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "一个，脚步重，带了刀，九斤上下。"
    "沈锋把葫芦塞进腰间，账本合上，镇纸压回原角。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "门开半扇，灯别动。"
    "宋青应了一声，先出账房，脚步比来时慢。"
    "他抽了门闩，拉开门板半扇，侧身让开，横在门框里。"
    "门口的虎比门框宽，黑斗篷上落着夜露，重刀背在背后。"
    "霍山先用没缺的左耳扫了一圈堂内，才迈门槛。"
    "他的爪垫踩过地板，木板响了一声，尘从梁上落了一点。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "站住，刀留下。"
    "霍山低头看了看这徒弟，金眼从半鞘的短刀上扫过。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "刀不离身，规矩我懂，我坐角落。"
    "宋青的尾巴没放下来，跟着他往西角走，隔着三步。"
    "霍山把重刀从背上解下来，横放在桌面上，刀尖朝自己胸口。"
    "他坐下，条凳吱了一声，拇指按了按领口的铜扣。"
    "铜扣磨得发亮，边上一道旧刻痕，让他的爪垫盖住了。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "烫一壶，两碗。"
    "宋青没动，先看西角那张桌，桌角有一道深色旧印。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "客人坐别的桌。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我就坐这儿，年年有人坐，我知道。"
    "宋青的手指又碰到刀柄，这回没出鞘，只攥着。"
    "账房门响，沈锋出来，斗笠推在背后，青袍下摆沾着灯烟。"
    "他走到柜台后，提了那把壶，壶把转向自己，壶嘴对着门。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "霍山。"
    "霍山站起来的动作很慢，条凳又吱了一声。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "沈锋，十年了，你嗓子没变。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "你的耳朵缺了。"
    "霍山笑了一下，笑到一半咳了，咳完摊开掌看了看再收拢。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "北边风硬，磨的。"
    "沈锋把两只粗碗墩在桌上，倒满一碗，另一碗空着。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "坐。"
    "霍山坐回去，没碰那碗酒，两只爪垫摊在桌沿。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "酒不急，我先问一句，我兄长的位子，这些年谁坐。"
    "沈锋提壶的手停在半空，酒线断了，滴回壶口。"
    "他把壶放下，壶把朝自己，拉过条凳坐到对面。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "我。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "年年霜降后第三日。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "随他去。"
    "霍山低头看那道深色旧印，爪垫在印上按了按，又收回。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "这印是他那晚搁碗磕的，我认得。"
    "宋青站在三步外，短刀在鞘里，尾巴慢慢垂了半寸。"
    "沈锋拿袖口擦了一下空葫芦，擦完把葫芦搁在两人中间。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "先喝酒，还是先看东西。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "看东西。"
    "沈锋从怀中摸出一个布卷，搁在桌心，布角让灯照出毛边。"
    "霍山没急着解，先伸手把两碗酒都往桌内推了半寸。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "酒放在里头，别让人碰着。"
    "宋青的耳朵动了一下，嘴张了张，又闭上，退到柜台边。"
    "他把短刀横在膝上重新坐下，眼睛盯着西角那盏灯。"
    "灯芯又矮了一截，他抽了根新的备在手边，没添。"
    "西角那边，布卷的绳结解到一半，霍山的爪垫停住了。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "这绳，是他惯打的死扣。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "布是我换的，里头东西没动。"
    "霍山解开最后一圈，布面摊开，一角压着三枚同样的旧钱。"
    "他把最上头那枚钱捏起来，对着灯转了半圈。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "钱眼里的锉痕，我兄长自己锉的，防人调包。"
    "沈锋端起自己那碗，喝了一口，碗底磕在桌面上。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "看完钱，看纸。"
    "布卷里抽出一页折过三折的纸，纸角发脆，边上有水渍。"
    "霍山先翻到背面看戳记，看完才翻回正面，一行一行过。"
    "他的爪垫在纸上停了一息，纸边让指头压出一道折痕。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "这行字不是他写的，墨太新。"
    "沈锋把碗放下，袖口又碰了一下那只空葫芦。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "我知道，所以留了十年。"
    "柜台边，宋青把手里那根灯芯攥紧了，绳头硌进掌心。"
    jump vn10_ch28

# ---------- Ch28 ----------
label vn10_ch28:
    $ vn3_bgm("ending")
    scene bg vn10_da_tang_xi_jiao_san_zuo  # asset-inject:bg
    if flag_并肩守夜:
        "那一夜并肩守过来的，天亮后仍坐回同一间馆，壶在中间，刀分左右。"
    elif flag_各守一端:
        "那一夜各守一端的，事平后也各走一路；长街回头，只望得见同一盏灯。"
    if flag_抱刀回腰:
        "那夜把刀抱回腰后，旧伤归在刀上；今日宋青仍按刀站在师父侧后，刀没再离过鞘。"
    elif flag_喝止徒弟:
        "那夜抬手按下徒弟的爪；今日堂子里遇事先退半步，火气压在人前头。"
    "霜降后第三日过完，柜台上的旧账本翻开在头一页。"
    "墨是新的，笔搁在砚边，笔尖还带湿。"
    $ vn3_focus("shenfeng", "angry")  # asset-inject:focus
    shenfeng "记账。"
    "沈锋提笔，在头一行写下年份月份，笔停了停。"
    "宋青从酒窖上来，肩上搭着布巾，手里端着一只空碗。"
    $ vn3_focus("songqing", "angry")  # asset-inject:focus
    songqing "师父，西角的碗收了。"
    $ vn3_focus("shenfeng", "sad")  # asset-inject:focus
    shenfeng "凉了没有。"
    $ vn3_focus("songqing", "sad")  # asset-inject:focus
    songqing "凉了，我换了热的。"
    "他把空碗扣在柜角，碗底朝天，压着一块旧毡。"
    "霍山坐在老位子，九斤重刀横在桌面，刀尖朝自己胸口。"
    "半壶酒推到他手边，坛底朝天，泥封上留着旧刻字。"
    "一个是沈，一个是霍，刻痕浅，指腹摸得出来。"
    $ vn3_focus("huojun", "angry")  # asset-inject:focus
    huojun "这坛谁埋的。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "你兄长，霜降前一年。"
    "霍山拇指按了按领口的旧铜扣，铜扣磨得发亮。"
    $ vn3_focus("huojun", "sad")  # asset-inject:focus
    huojun "埋了几年。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "十年。"
    "霍山笑了，笑完咳了两声，端起坛子把底倒干。"
    "他把空坛放回桌面，指头在坛身敲两下，停住。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "字还在，酒没了。"
    "老位子旁边摆着一把空椅，椅前一只碗，碗里的酒冒着热气。"
    "宋青守在台边，尾巴竖成一根棍，眼睛不离那把椅。"
    "热气散了，他端走碗，回柜台又满上一碗，端回来放下。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "凉了就换，月底见真章。"
    "第三碗凉透之前，霍山的靴声从门口进来。"
    "宋青横身挡在椅前，短刀出了半鞘，又自己按回去。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "霍爷，这碗不是给你的。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我知道给谁的。"
    "他绕过椅，把重刀靠在台柱上，坐下，没碰那只碗。"
    "故纸房的窗漏一线光，照在案卷摊开的一页上。"
    "页脚一行小字，墨色发乌，写着一个补字。"
    "另册单独装了一函，函签上写着重审二字。"
    "经手人签押落在函尾，笔画收得干净，没有涂改。"
    "文书把函扣上，锁扣咬合，咔的一声。"
    "柜账摊在灯下，头一行墨迹已干。"
    "各条结局依次落记，一行一注，注尾画押。"
    "能喝的线记，坛空字现，二人分饮，账清。"
    "守椅的线记，碗凉三换，椅空至夜，账悬。"
    "入衙的线记，卷补另册，重审有押，账移交。"
    "刀埋的线记，连鞘入土，坑在酒窖西北角，账销。"
    "刀挂的线记，旧腰刀挂柜后钉子，鞘口朝下，账存。"
    "刀锁的线记，刀入箱上大梁，锁梁扣死，钥匙交柜，账封。"
    "人走的线记，后门闩落，履痕朝天，账待。"
    "宋青一笔一笔誊完，把笔搁回砚边。"
    "酒窖里点一盏油灯，西北角的土是新翻的。"
    "沈锋蹲下去，用手背按了按夯实的土面。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "记我账上。"
    "宋青在窖口接话，声音顺着阶梯落下来。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "记的是谁的头一笔。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "霍川那一坛。"
    "灯芯爆了一下，沈锋抬手掐了，窖里黑下来。"
    "后院井台边，空酒坛斜靠着井栏，坛口朝天。"
    "霍山把坛扶正，摊开掌看了看，再收拢。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "坛留下，字我带走。"
    "他用刀背沿坛底敲了一圈，泥封剥落下来，落进他掌心。"
    "他收刀入鞘，一声，把两片泥封按进怀里贴着铜扣。"
    "天蒙蒙亮，宋青点亮柜灯，把账本合上。"
    "合上前他又翻开头一页，看了一眼那一行注。"
    "注尾多了一个小押，不是师父的，是宋字的笔画。"
    "他把账本压在柜角那块旧毡底下，扣上空碗。"
    "灯芯剪短，柜台抹了一遍，门板下了一半。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "掌柜的，月底见真章。"
    "街上头一挂车的轮声从长街滚过来，停在一壶春外柜门前。"
    "柜账头一行墨迹干透，年月之后，落记，账清一半。"
    "空碗翻在毡上，碗底朝天，等着下一碗凉了再换。"
    "门闩落下的声音传到后院，井边的坛又斜了。"
    "霍山伸手，把它扶正。"
    "井绳还湿着，坛口对准了屋檐滴下的水线。"
    "霍山把坛底的泥圈抠掉一块，垫了半片碎瓦。"
    "他用没缺的那只耳朵朝堂屋方向扫了一下，门闩响过，没人出来。"
    "腰间铜扣硌着掌心，他拇指按了按，扣齿是平的。"
    "堂屋里柜灯又亮了一线，宋青的脚步从柜台后绕出来。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "那只虎，你怎么还站在井边。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "坛歪了。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "歪了该我来扶。"
    "宋青横身挡在坛前，尾巴竖成一根棍。"
    "霍山看他腰侧短刀，刀柄上缠的布条换过了。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "布条谁给你缠的。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "我自己缠的，缠了三道。"
    "宋青的短刀出了半鞘，他自己按回去，绳绕两道的木牌在衣襟里鼓起一块。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "牌还挂着。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "挂着。"
    "霍山伸手要摸那块牌的位置，手到半路停住，摊开掌看了看，收拢。"
    "后门吱一声，沈锋进来，斗笠上的露水甩在门槛外。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "老位子。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，壶我先烫上。"
    "宋青进了堂屋，端烫酒壶走得慢，一滴没洒。"
    "沈锋坐西角，壶把转向自己，人没起身。"
    "他拿袖口蹭着酒葫芦，手上蹭到发滞，这才停住。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "每年这个日子，我坐这儿。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "今年多我一个。"
    "霍山解下重刀，横放桌面，刀尖朝自己胸口。"
    "过所的印戳边角磨圆了，朔州关那页折痕最深。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "刀入册的关文带了。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "带了，一页没少。"
    "沈锋看物证先看戳记，再看纸角，看完把过所推回刀旁。"
    "宋青把碗墩在桌上，退到柜台，尾巴扫了一下柜台沿。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "苏先生说过这坛埋的位置，井往南三步。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "三步是量过还是猜的。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "量过的，绳头我拴了记号。"
    "沈锋倒了酒不劝，碗空了才提壶。"
    "霍山端碗，喝了一口，指头在桌上敲两下停住。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "这酒我兄长那年也喝过。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯。"
    "霍山笑了一下，接着咳，咳完把碗墩稳。"
    "他解下领口铜扣，搁在碗边，扣面朝上。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我兄长的，去年贴在我领口，今年该归位。"
    "沈锋看铜扣先看扣齿，再看扣背的旧刻，看完不伸手。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "放柜上，别放碗里。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "掌柜的说过，柜上东西要记账。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "记，写霍字，别写客字。"
    "宋青取了账本，翻开头一页那一行注，笔尖悬着没落。"
    "他先把木牌从衣襟里掏出来，绳绕两道，绳结头硬。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，这牌背面半个旧刻痕，我描过一回，没描全。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "描不全就不描。"
    "宋青把牌塞回衣襟，尾巴垂下来，又慢慢摆正。"
    "霍山把重刀收刀入鞘，一声，鞘尾磕在桌腿上。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "沈锋，往后这坛，谁看。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "我每年霜降后第三日来。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我也来。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "我也来，我月底清账那日顺路。"
    "沈锋数了酒钱压在壶底下，铜钱摞齐，最上面一枚转正了字。"
    "霍山的旧铜扣在碗边映着柜灯，扣面那圈绿锈没擦。"
    "宋青落笔记下，霍字头一笔起得重，收笔轻。"
    "账本合上，压回柜角旧毡底下，铜扣搁在毡上，挨着账本的边。"
    "沈锋把斗笠往前推了半寸，压住桌角。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "壶嘴别对着门了，人齐了。"
    "宋青伸手转壶，壶嘴转回灶那头，手在壶把上停了一下才松。"
    "霍山把过所折好收进怀里，折痕压着朔州关那一页。"
    "井边的坛口接住一滴檐水，水面晃了一圈，平了。"
    "账房的灯芯挑过一回，火苗稳了，照见桌上摊开的半页衙档抄件。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，这页脚多出一行小字，墨色不一样。"
    "沈锋把那页抄件转过来，指尖停在页脚，那里补着两列小字。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "后来的人写的，笔锋细，写的年份对不上正页。"
    "霍山凑近，没缺的那只耳朵朝纸面压了压。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "念出来，一字一字念。"
    "宋青接过抄件，嗓子放低，把页脚那行念完。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "记的是另册候重审，落了个押字，没落名字。"
    "霍山笑了一下，接着咳了一声，拇指按住领口的旧铜扣。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "另册在哪。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "故纸房。掌柜的押着，得有人具名去提。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我去。我具名。"
    "沈锋把抄件抹平，压回桌角那块镇纸底下，纸角露出一截。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "押字认的是铺保，不认的路数。你的名字进了衙档，案就坐在你身上。"
    "霍山摊开掌心看了看，再收拢，掌垫上一道旧茧泛白。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "那让谁的名字进去。"
    "宋青的尾巴竖成一根棍，横身挡在账本那侧。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "我记的账，字是我的字。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "都不进。口径只有一条，案卷在衙档，页脚有补记，另册候重审。"
    "霍山把重刀从桌上提起来，横着又放回去，刀尖照旧朝自己胸口。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "候到什么时候。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "候到有名字肯进去，或者候到没人问。"
    "宋青把短刀出半鞘，自己又按了回去，绳头在指缝里绕了两道。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "月底见真章，重审那天我也去，记我账上。"
    "霍山看了一眼那条尾巴，收了眼，改看桌上的抄件。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "徒弟像徒弟。"
    "沈锋起身取过柜角的账本，翻开，头一行还空着。"
    "他提笔蘸墨，悬了一息，落下头一行。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "旧案一宗，卷入衙档页脚，另册候重审。"
    "宋青凑过去看，那行字的收笔压得很平，墨没洇开。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，西角那张椅子，明天有人问起来我怎么说。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "老位子，人没到。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "就这一句。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "就这一句，谁问都这一句。"
    "宋青点头，把这句在嘴里过了一遍，尾巴慢慢放平了。"
    "霍山从怀里摸出一小串钱，墩在桌角，指头敲了两下停住。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "提另册的手续钱，多了算茶水。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "账上记你一半，记铺保一半。"
    "霍山笑了一声，这一回没咳。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "行，账上见。"
    "沈锋合上账本，头一行隔着纸面压住底下的旧账页。"
    "宋青把账本送回柜角旧毡底下，铜扣挪了半寸，挨着账本压好的边。"
    "灯芯爆了个花，宋青伸手剪了，火苗矮下去又立起来。"
    "霍山把抄件折好，折痕压着页脚那行小字，收进怀里贴着过所。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "故纸房明天开门么。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "辰时开门，辰时三刻人到齐。"
    "宋青数了数桌上的钱串，分作两小摞，各压在账本的左右角外。"
    "檐水又滴下一滴，打在后窗的瓦沿上，屋里没人抬头。"
    "沈锋把镇纸挪开，抄件那半页露出来，页脚小字朝上。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "我去把西角的碗收了，收完落柜。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "碗留下，筷子收。"
    "宋青应了一声，走的时候脚步放轻，门帘落下没有响。"
    "霍山把重刀立起，收刀入鞘一声，刀靠在桌腿旁。"
    "账本头一行压着镇纸底下，墨色干透了，边角没起毛。"
    "沈锋把筷子拢进一只空碗，碗沿磕了下桌面，没有响。"
    "霍山右手摊开，掌心朝上瞧了瞧，再一根根收拢回去。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "抄件那页，我能带回去看么。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "纸角有戳记，你要看的是戳记。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "戳记之外，还有一行。"
    "沈锋把镇纸挪回来，压住那半页，没挪到底，留出小字那一行。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "辰时三刻你自己看，纸离了柜子，账就不作数。"
    "霍山的手指停在镇纸边上一停，收了回去，改去按领口的铜扣。"
    "铜扣磨得发亮，扣脚那里凹进去一块，拇指压了两回。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "这扣子，是我兄长袍子上的。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "我记得那件袍子。"
    "檐水又落一滴，打在瓦沿上，屋里还是没人抬头。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你收容他那年，我走在朔州道上看犯人的册子。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "册子上那一页如今归档了，你在故纸房翻不到。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "翻不到的东西，嘴上能补么。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嘴上补的，你未必信。"
    "霍山笑了一声，笑完咳了一下，把袖子挡在吻部前。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你这人还是这样，一句话掰成两截卖。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "铁掌柜账上卖酒，不卖话。"
    "门外脚步声近，帘子被掀开一角，宋青端着一壶烫酒进来。"
    "壶走得慢，壶嘴没滴一滴，他先把壶墩在霍山手边。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "霍爷，趁烫。"
    "尾巴在身后竖成一根棍，扫过柜台的边，他自己没察觉。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你师父教的规矩。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "先教倒酒，再教收碗，最后教握刀。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "握刀最难。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "月底见真章，霍爷坐上席看。"
    "宋青应完就走，门帘落下，这回带起一线风，吹得账本角翘起。"
    "沈锋伸手把角按平，顺手把左右两摞钱串往账本里侧推了半寸。"
    "霍山提壶倒酒，倒满一碗，壶把转向自己，壶嘴对着门。"
    "碗墩在桌上，指头在碗沿敲两下，停在第二下末尾。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "我明日看一眼故纸房，看一眼就走。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "走哪条道。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "来时那条，朔州关册上我的刀还没销。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "刀在册上，人在店里，两样都对得上。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "对得上，就拆不开了。"
    "沈锋没接这句，从柜台底下摸出一只空碗，摆在壶嘴对面。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "酒是店里的，碗也用店里的，喝完记账。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "记我账上还是记你账上。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "记在你房钱那一页底下。"
    "霍山把两只碗都斟满，自己那碗端起来，先送到嘴边闻了一下。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "这酒比我兄长那年的陈。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "同一窖，晚埋了十年。"
    "霍山喝了半碗，把碗放回桌上，碗底压住账本边角一线。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "沈锋，我把话摆在前头。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "你先喝完这一碗。"
    "霍山把剩下的半碗喝了，碗口朝下扣在桌上，指头压着碗底。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "故纸房里那页，页脚那行字，十年前我见过一回。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "见过一回，明天就是第二回。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "第二回看完，我未必还走得成。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "碗押在这，人走得成走不成，碗替你记着。"
    "檐水停了，后窗瓦沿只剩一线湿，霍山把壶里余酒倒进自己那碗。"
    "倒完他把壶推回柜台边，壶把朝着沈锋那一侧。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "碗押着，壶也押着。"
    "沈锋收起那只空碗，碗底朝上倒扣进筷笼旁边，没出声。"
    "后院柴门响了一下，宋青抱着那把腰刀进来，肩上还搭着块擦桌布。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，灯油我添过了，西角的桌腿我也楔紧了。"
    "他把腰刀横放在柜台里侧，刀尖朝墙，绳结还照原样打着。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "天亮前我不动它，你吩咐过的。"
    "说完他退了半步，短刀在腰侧晃了一下，他自己伸手按住刀鞘。"
    "门外板路脚步声上来，一轻一重，重的那个踩得稳。"
    "霍山推门进来，斗篷上还带着外面的潮气，铜扣在领口闪了一线。"
    "他先用没缺的那只耳朵朝堂中扫了一遍，再朝柜台看过去。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "客官，这店里，还有别的人没有。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "掌柜的在后头记账，酒客早就散了。"
    "宋青答完话，人先横过去半步，站到柜台前面，尾巴竖成一根棍。"
    "霍山的目光落在他腰侧的短刀上，停了一停，又挪开。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "小兄弟，这刀，出过血没有。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "没出过，月底见真章。"
    "霍山低笑了一声，笑到一半咳了两下，用爪背抵住吻部。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "月底见真章，这话我二十岁上，也这么说过。"
    "宋青的耳朵往后压了压，攥刀柄的手松了半分，又攥回去。"
    "霍山走到西角那张桌前，重刀解下来，横放在桌面上，刀尖对着自己胸口。"
    "他把斗篷的下摆掀开一角坐下，拇指按了按领口的铜扣，按了两下。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "板凳腿不平，凑合坐，我这把年纪，讲究不动了。"
    "宋青没接话，转身进了账房，出来时端着一只烫过的酒壶，走得慢，一滴没洒。"
    "他把壶放在霍山桌角，壶嘴转过去对着门，又把一只空碗摆在壶边。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "烫过的，客人喝烫酒压潮气，这是店里规矩。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "规矩好，规矩比人活得长。"
    "他给自己倒了半碗，酒面上腾起一线白汽，他没急着喝，先看那白汽散尽。"
    "宋青退到柜台后，拿出抹布擦台面，尾巴一下一下扫过柜沿。"
    "擦到第三下，他停了，隔着堂子问出声。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "霍爷，你这刀，九斤还是八斤。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "九斤，过所上写的是九斤，朔州关入的册。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "过所也随身带着？"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "带着，纸都磨毛了，字还在。"
    "宋青哦了一声，抹布重新动起来，这次擦得快了些。"
    "霍山把那半碗喝了，碗底磕在桌上，指头在碗沿敲了两下，停住。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "小兄弟，你师父收你那年，你多大。"
    "宋青的尾巴僵住了，抹布压在台面上没抬。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "入行那年，怎么问这个。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "随口问，你记不记得入行前的事。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "记不记得，跟喝酒有什么相干。"
    "霍山端起碗又放下，摊开右掌看了看，再收拢成拳。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "不相干，是我多嘴，酒钱记我账上。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "账上可以，月底一起结。"
    "宋青说完这句，把抹布拧了搭上柜沿，人退进账房门口，没再出来。"
    "霍山一个人坐着，把那碗酒喝到只剩一线，壶里再没倒出来。"
    "他伸手把壶转了半圈，壶嘴对着自己，看了一阵，又转回去对着门。"
    "窗外板路上传来两声犬吠，远了，堂子里只剩灯芯结花的一声轻响。"
    "霍山把碗推到桌子正中，碗沿对着柜台的方向。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "碗押在这，人走不走得成，明晚之前，给你个准话。"
    "宋青站在账房门框后，半张脸探出来，耳朵朝着堂子那头竖着。"
    "那只虎没回头看，只把斗篷领口的铜扣解开又扣上。"
    "他把手里的铜钱数了一遍，一枚一枚码在桌角，码成一小摞。"
    "最上面一枚磕了一下桌面，才停手。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "酒钱在这，多的算那碟豆子。"
    "宋青没应声，尾巴先绷直了，抵着门框。"
    "霍山起身，重刀从桌上拿下来，横抱在臂弯里，刀尖朝自己胸口。"
    "他走过柜台前，脚步放慢，没缺的那只耳朵扫过堂子，一盏一盏听过去。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "明晚之前，我还在城里。"
    "这话不是说给谁听的，他说完就往门边走。"
    "门板推开，冷风灌进来，灯芯歪了一下。"
    "宋青从账房门口出来了，手里还攥着那块抹布。"
    "他盯着桌上那摞铜钱，一枚一枚数过去，数完又数一遍。"
    "数目对得上，连豆子的钱也够。"
    "他把铜钱收进柜台底下的木匣，动作很慢，一枚一响。"
    "那只虎压下的碗还留在桌子正中，碗沿朝着柜台。"
    "宋青伸手要去收碗，指尖碰到碗沿，又缩了回来。"
    "他改了主意，把碗端起来，倒扣在桌角，压住一张旧草纸。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "碗留在这，谁也不许动。"
    "这话是说给后头听的，后头没有回应。"
    "他把桌面上剩下的酒渍擦干净，抹布拧了两把，水痕在桌面上勾出一道弯。"
    "腰侧的短刀出了半鞘，他用拇指按回去，按了两回才服帖。"
    "衣襟里的旧木牌硌着胸口，他抬手隔着布按了按。"
    "门外犬吠又起了一声，短得很，半截就断了。"
    "宋青的耳朵转向门那边，尾巴在身后摆了半下，停住。"
    "楼梯响，师父下来了，斗笠拿在手里，没戴。"
    "沈锋走到柜台边，先看了一眼倒扣的碗，再看门口。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "他刚走。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "嗯，刚走，钱给了，没短。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "问你话了吗。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "问了一句，问记不记得。"
    "沈锋的爪子在柜台上敲了一下，没敲第二下。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "你怎么答的。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "我说记不记得，跟喝酒有什么相干。"
    "沈锋把斗笠往柜台上一放，笠沿压住了那张旧草纸的角。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "答得还行。"
    "宋青的尾巴松下来了，垂着，尖上还在动。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "师父，他桌上那壶，最后他自己转的，壶嘴冲门。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "嗯，冲门是要走，冲人是要谈。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "那他转回去又冲门，算什么。"
    "沈锋没答，拿袖口擦了擦放在柜上的斗笠，擦了一下就停。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "明晚他来给准话，你也坐堂里。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "我坐堂里，我抱条凳。"
    $ vn3_focus("shenfeng", "neutral")  # asset-inject:focus
    shenfeng "凳子够用，刀不许出鞘。"
    "宋青低头看了一眼腰侧，短刀的绳结还系得紧。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "月底见真章，刀不出鞘也出力气。"
    "沈锋的吻部动了一下，没笑出来，转身往账房去。"
    "宋青把倒扣的碗又端起来，翻回正面，摆在桌子正中。"
    "碗底压住那张旧草纸，草纸上有个淡掉的酒印。"
    "他把柜台里的灯芯挑短了半寸，火苗矮下去。"
    "门口的板路上，脚步声早听不见了，只剩风刮门缝的响。"
    "宋青最后看了一眼那只压着草纸的碗，转身把门板上闩。"
    "闩木推到底，他的爪垫在闩上按了按，确认卡死了。"
    "他退回柜台后，把抹布搭上原来的位置，抹布角对齐柜沿。"
    "木匣里那摞铜钱码得整齐，匣盖合上，扣鼻扣进槽里，一声轻响。"
    "宋青的尾巴扫过柜台底沿，帮他把最后一枚铜钱的印子扫进了匣缝。"
    "他站定，耳朵仍朝着门口，听了好一阵，才转身去收长凳。"
    "长凳归位，四条腿的印子对上地板上的旧磨痕。"
    "他拍了拍掌，掌垫上沾了点酒气，他闻了闻，去灶间打水洗手。"
    "灶间的水缸盖上压着半块砖，他掀开，水瓢搅了一下水面。"
    "凉水冲过爪子，他把短刀解下来搁在灶台上，先洗手，再擦刀。"
    "刀身擦过几遍，他停住手，把刀推回鞘里，绳结在鞘上勒紧。"
    "旧木牌从衣襟里掏出来，牌背的半个旧刻痕对着灯，他看了一眼就塞回去。"
    "绳结头是新的，硬，他捏了捏，捏不动，收手。"
    "他把木牌贴身放平，长出一口气，吹熄了灶间的油灯。"
    "堂子那头只剩一盏灯，灯下那只翻回正中的碗还压着草纸。"
    "宋青站了一会儿，走过去把那张草纸抽出来，对折，再对折。"
    "折好的草纸塞进衣襟，跟木牌挨着放。"
    "他把碗收进柜台，碗底朝上扣好，明晚要用的时候，就在老地方。"
    "灯芯他又挑短了半寸，火苗压成豆大的一点。"
    "他吹灯，堂子里黑下来，只有门缝里透进一线街上的光。"
    "他摸着黑走到楼梯口，爪子搭上扶手，停了一步，又回头看了一眼门口。"
    "门闩还卡得死死的，他这才上楼，一步一步，踩得很轻。"
    "天没亮透，账房窗纸上先透出一点灰白。"
    "宋青下楼先推开后门闩，探出半个头看了看后院。"
    "院里水缸沿上凝着一层潮气，他用爪背敲了敲缸沿。"
    "他把前堂三张桌子挨张擦过，抹布拧干又摊开，摊在柜台上晾。"
    "擦到西角那张桌，他多擦了两遍，桌角一道旧刻痕被抹布带过去，没擦掉。"
    "他从柜台底下取出那只碗，翻回正面，摆回西角老位置。"
    "草纸他没再铺，只从灶间抓了一撮粗盐，撒在碗沿外一圈。"
    "前门的门闩他又去推了一遍，推不动，退开半步。"
    "街上有板车压过石板的响动，一声，又一声，远了。"
    "他搬了条凳坐在柜台后头，短刀横在膝上，鞘口冲着自己。"
    "灶膛里他塞了两根柴，火折子吹了三口才着。"
    "火起后他把烫酒的黑陶壶坐上去，壶嘴对着门口。"
    "壶盖噗噗跳了两下，他伸手把壶提下来，垫了块旧布。"
    "楼梯响，一步一步，比来那晚慢。"
    "霍山下来，斗篷搭在小臂上，重刀没背，提在手里。"
    "他先用没缺的那只耳朵朝堂子扫了一圈，才迈步。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "水烧了没有。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "壶在灶上，霍爷自取。"
    "霍山把重刀横放在西角桌上，刀尖朝着自己胸口。"
    "他在条凳上坐下，凳腿在地上磨出一声短响。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "西角这桌子，谁的位子。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "一位老客的，每年霜降后第三日来。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "今年来没来。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "前晚来过，坐到灯油见底。"
    "霍山的拇指按了按领口的铜扣，按了两下。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "他坐这桌，背朝门还是脸朝门。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "脸朝门，左手边留了空凳。"
    "霍山低头看了看自己右手边的空位，没说话。"
    "他把铜扣又按了一下，这回停住了。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "烫酒倒一碗。"
    "宋青起身取碗，走得不快，尾巴却竖成一根棍。"
    "烫好的酒倒进碗里，酒面冒一层白汽，他把碗墩在西角桌上。"
    "霍山的指头在桌面上敲了两下，停住。"
    "他端碗，先闻，再喝，一口就放下。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "酒是存了几年。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "掌柜的说，坛泥是前年的。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "前年的酒，封得住这个味。"
    "他又端起碗喝了一口，咽了一下，咳了两声，笑了。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "呛着了，酒烈，不怪酒。"
    "宋青从柜台里拿出一只空碗，摆在霍山左手边的空位前。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "霍爷要添人，碗先备着。"
    "霍山盯着那只空碗看了半晌，金眼压下来。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "谁教你摆的。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "没人教，老客来都是这么摆的。"
    "霍山摊开右掌看了看掌纹，又慢慢收拢成拳。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "前晚那位老客，几点走的。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "过了子时，走前把碗翻扣在草纸上。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "碗扣纸上，压的是什么意思。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "掌柜的没说，我也不问。"
    "霍山把碗里的酒喝净，碗底朝天墩回桌上。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "添满，这一碗我慢慢喝。"
    "宋青提壶，第二碗倒到八分，留了两分晃。"
    "霍山解下腰间一只旧酒囊，搁在重刀旁边，囊口系绳磨得发亮。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "这囊里装的，是我兄长存过的酒。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "霍爷是要对酒，还是要对账。"
    "霍山的手停在囊绳上，耳尖朝宋青转了半圈。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "你这小子，问话比倒酒还快。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "月底见真章，我先记着。"
    "霍山笑了一声，扯开囊绳，往空出的那只碗里斟了一指深的酒。"
    "两只碗并排在西角桌上，一只满，一只浅。"
    "窗纸上的灰白透成了淡青，街口的更梆敲了最后一下。"
    "宋青把短刀从膝上拿下来，插回腰侧，绳绕了两道。"
    $ vn3_focus("huojun", "neutral")  # asset-inject:focus
    huojun "灶上还剩多少柴。"
    $ vn3_focus("songqing", "neutral")  # asset-inject:focus
    songqing "够烧到天亮，霍爷慢慢喝。"
    "霍山点头，把浅的那只碗往自己面前挪了一寸。"
    "宋青退回柜台后，把晾干的抹布叠成四折，压在账本上。"
    jump vn10_end

# ---------- 收尾 ----------
label vn10_end:
    $ vn3_bgm("night")
    # 结局路由：抱刀回腰 → E3 领错随衙；各守一端 → E2 分头出城；并肩守夜 → E1 守馆对饮；其余落 E1。
    if flag_抱刀回腰:
        jump vn10_ending_e3
    elif flag_各守一端:
        jump vn10_ending_e2
    elif flag_并肩守夜:
        jump vn10_ending_e1
    else:
        jump vn10_ending_e1


label vn10_ending_e1:
    $ vn3_bgm("ending")
    $ vn3_unlock_ending("E1")
    $ _vn10_reached = "E1"
    scene bg vn10_da_tang_xi_jiao_san_zuo  # asset-inject:bg
    $ vn3_focus("shenfeng", "neutral")
    "收束一：守馆对饮。旧案另册，三证归档，沈锋留馆，霍山坐回老位子，两人一壶酒对饮到天明。"
    call vn10_cg_mount_cg28  # CG 回调: cg28《刀与酒》
    $ vn3_focus("huojun", "neutral")
    huojun "馆保住了，案另册翻；今晚这壶喝完，明天照常开门。"
    if flag_三证交卷:
        "引路、口供、地契三卷并档，画押在卷；往后谁抽这一页，得从赵钧这儿过。"
    # 结局收束 CG · D 集新增槽位 2026-12-07（仅挂点，不增删台词与分支）
    show cg29 at cg_push_slow zorder 100
    "得到：酒馆保住，双名落位，旧账有人接着翻。代价：沈锋旧错另册留痕，出馆仍须候重传唤。"
    jump vn10_end_final


label vn10_ending_e2:
    $ vn3_bgm("emotional")
    $ vn3_unlock_ending("E2")
    $ _vn10_reached = "E2"
    scene bg vn10_jiao_kou_tai_jie  # asset-inject:bg
    $ vn3_focus("shenfeng", "neutral")
    "收束二：分头出城。旧案录供已交，两人各守一端，事平后各走一路，不在馆中并留。"
    call vn10_cg_mount_cg26  # CG 挂载: cg26《雪巷出城》
    $ vn3_focus("huojun", "neutral")
    huojun "北闸那条路我走，馆里清柜交给你；长街回头，只望得见同一盏灯。"
    # 结局收束 CG · D 集新增槽位 2026-12-07（仅挂点，不增删台词与分支）
    show cg30 at cg_push_slow zorder 100
    "得到：人证脱身前险路，案卷交捕衙。代价：霍山走北闸寻旧路余脉，沈锋留守清柜，长街回望同一盏灯，再会无期。"
    jump vn10_end_final


label vn10_ending_e3:
    $ vn3_bgm("ending")
    $ vn3_unlock_ending("E3")
    $ _vn10_reached = "E3"
    scene bg vn10_zhang_fang  # asset-inject:bg
    $ vn3_focus("shenfeng", "neutral")
    "收束三：领错随衙。沈锋当堂领过所保人之旧错，随赵钧回衙补录供词；霍山留馆等下文。"
    call vn10_cg_mount_cg07  # CG 回调: cg07《捕头对簿》
    $ vn3_focus("zhaojun", "neutral")
    zhaojun "所保人的旧错你领，供词回衙补录；馆里那位先留着，下文等传票。"
    if flag_伤线归刀:
        "刀归腰后，旧伤这条线录进卷里；不坐同谋，只领失察藏卷之错。"
    # 结局收束 CG · D 集新增槽位 2026-12-07（仅挂点，不增删台词与分支）
    show cg31 at cg_push_slow zorder 100
    "得到：旧案定性落卷，主谋与下手各归其位。代价：沈锋离馆录供，酒馆暂由宋青、苏三照看，开馆日期未定。"
    jump vn10_end_final


label vn10_end_final:
    $ vn3_bgm("emotional")
    $ vn3_stage_reset()
    "第二十八章终。"
    "堂上留着一盏灯，门缝留着一线，碗扣在旧毡上，等来年霜降后第三日。"
    $ renpy.pause(1.2, hard=True)
    hide screen say
    if WIRE_QA:
        $ renpy.quit()
    return
