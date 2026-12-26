# ============================================================================
#  刀与酒 · 作品配置（本工程唯一允许手写的文件）
#  禁止在此改样式 / 点位 / 字号 / 圆角 / 间距；只允许下列参数。
#  口径基准：VN4《洛瑟兰王庭》已验收样板；身高 185cm ↔ 基准可见高 832px。
# ============================================================================

define WORK_ID = "vn10"
define WORK_SLUG = "wineblade"
define WORK_TITLE_ZH = "刀与酒"
define WORK_TITLE_EN = "ADrinkBeforeDying"
define WORK_BUILD_NAME = "ADrinkBeforeDying"
define WORK_PACKAGE = "com.sukakanger.wineblade"
define WORK_PUBLISHER = "SukaKanger Produced。"

# ---- 版本常量（本作版本单一真值；外部号/内部号/构建号/发行名由框架拼装，界面不得手写版本串）----
# 外部 = <MAJOR>.<CHAPTERS>.<PATCH>-<STAGE>；内部 = <YEAR><PATCH 四位>；构建 = <MAJOR>.<CHAPTERS>.<PATCH>。
define WORK_VERSION_MAJOR = 1
define WORK_VERSION_YEAR = 2026
define WORK_VERSION_CHAPTERS = 28
define WORK_VERSION_PATCH = 2
define WORK_VERSION_STAGE = "5-beta"

# ---- P0 开局三门槛差异绑定 ----
# 现有取名屏名（回灌通用取名组件到位后切换为新组件屏名）。
define WORK_NAME_SCREEN = "vn3_name_entry"
# 开局设置页底部主按钮文案（按本部刀与酒气质定制，七部不重复）。
define WORK_START_BUTTON = "落座，先饮一盏"

# ---- 主菜单 Logo（字形 alpha 包围盒居中；顶边安全距 / 限高走本层配置）----
define WORK_LOGO_MASK = "images/branding/logo_hq_vn10.png"
define WORK_LOGO_SRC = "images/branding/logo_hq_vn10.png"
define WORK_LOGO_W = 762
define WORK_LOGO_H = 270
define WORK_LOGO_BBOX = (0, 1, 1492, 716)
define WORK_LOGO_CENTER_X = 0.5
define WORK_LOGO_TOP_MARGIN = 56
define WORK_LOGO_MAX_H = 200

# ---- 主题令牌（唯一主题入口；界面模块只引用 FV_* 令牌名，不写死色值）----
define WORK_PALETTE = {
        "FV_GOLD": "#c9a45c",
        "FV_GOLD_SOFT": "#D5B880",
        "FV_GOLD_DIM": "#8D7340",
        "FV_INK": "#e9dfca",
        "FV_DIM": "#a69a84",
        "FV_FAINT": "#6C6456",
        "FV_PANEL": "#1b2421",
        "FV_PANEL_HI": "#24302b",
        "FV_PAPER": "#d9cbb3",
        "FV_PAPER_HI": "#DED1BC",
        "FV_PAPER_INK": "#22251f",
}

# ---- 背景钩子 ----
define WORK_BG_DAY = "images/bg/VN10-001.jpg"
define WORK_BG_NIGHT = "images/bg/VN10-001.jpg"
define WORK_BG_MENU_NIGHT = "images/bg/VN10-001.jpg"
define WORK_BG_LOADING = "images/bg/VN10-002.jpg"
# 本地外壳兼容键名（沿用工程内既有读取点）
define WORK_MENU_BG_FILE = "images/bg/VN10-001.jpg"
define WORK_LOADING_BG_FILE = "images/bg/VN10-002.jpg"
define WORK_DAY_BG_FILE = "images/bg/VN10-001.jpg"
# 主菜单背景分流：gradient = 共享层分层渐变（顶/底色取本部令牌）；image = 整张主菜单图。
define WORK_MENU_BG_MODE = "auto"

# ---- 主角 / 称呼 ----
define WORK_PROTAG_TAG = "huojun"
define WORK_NAME_TO_TAG = {
        "霍山": "huojun",
        "铁掌柜": "qiantong",
        "沈锋": "shenfeng",
        "宋青": "songqing",
        "苏三": "sujingyan",
        "赵钧": "zhaojun",
        "石": "thug",
        "韩五": "scout",
}
define WORK_BUST_CROP = {
    "huojun": (525, 35, 620, 620),
    "qiantong": (595, 56, 412, 412),
    "shenfeng": (366, 35, 620, 620),
    "songqing": (474, 35, 620, 620),
    "sujingyan": (580, 58, 380, 380),
    "zhaojun": (470, 35, 620, 620),
}
define WORK_DEFAULT_PLAYER = "霍山"
define WORK_NAME_PREFIX = ""
define WORK_PLAYER_SURNAME = "霍"
define WORK_PLAYER_ALIASES = {"honorific": ['霍大人'], "diminutive": ['小霍'], "title": ['客官']}
define WORK_TYPE_SOUND_ENABLED = False
# 逐字打字音绑定（素材全部取自本部既有 audio/ui，不新生成）；留空列表 = 静音。
define WORK_TYPE_TICKS = ["audio/ui/type_1.wav"]
define WORK_TYPE_TICK_VOLUME = 0.22

# ---- 发行外链（占位聚合兜底；建独立页后只改本层）----
define WORK_ITCH_URL = "https://vlink.cc/sukakanger"
define WORK_URL_VLINK = "https://vlink.cc/sukakanger"
define WORK_URL_BILI = "https://space.bilibili.com/"
define WORK_URL_AFDIAN = "https://afdian.com/a/sukakanger"
define WORK_URL_GITHUB = "https://github.com/SukaKanger"
define WORK_URL_DOUYIN = "https://www.douyin.com/"
define WORK_URL_YUEDONG = ""

# ---- 章节 / CG / 结局计数（init -50 赋值，晚于 work 配置加载）----
init -50 python:
    store.WORK_CHAPTER_TOTAL = 28
    store.WORK_CG_TOTAL = 31
    store.WORK_ENDING_TOTAL = 7

# ---- 舞台归一化与身高分档（离线实测包围盒；框架层不内置角色表）----
init python:

    # 基准：185cm ↔ WORK_SPRITE_H；各角色可见高 = 768 × cm / 185（旧 832 留档）。
    WORK_SPRITE_H = 768  # 旧值 832（832 口径留档，20261201 切 768 着色像素基准）
    WORK_SPRITE_REF_CM = 185
    WORK_SPRITE_GAP_PX = 28

    WORK_SPRITE_NORM = {
        "shenfeng": (256, 91, 1025, 1429),
        "huojun": (382, 92, 772, 1430),
        "sujingyan": (533, 91, 471, 1429),
        "qiantong": (435, 92, 665, 1429),
        "zhaojun": (502, 91, 532, 1429),
        "songqing": (494, 92, 548, 1426),
    }

    WORK_SPRITE_HEIGHT_CM = {
        "shenfeng": 188,
        "huojun": 192,
        "sujingyan": 175,
        "qiantong": 195,
        "zhaojun": 190,
        "songqing": 178,
        "thug": 172,
        "scout": 178,
    }

    # CG 逐张焦点表：left/center/right；理由见备注。20:9 全画幅不变形。
    WORK_CG_FOCUS = {
        "cg01": ("center", "灶边双人平衡构图"),
        "cg02": ("center", "挂弩双人居中"),
        "cg03": ("center", "说书台群像居中"),
        "cg04": ("center", "桌前双人对坐居中"),
        "cg05": ("center", "灯下双人对坐居中"),
        "cg06": ("center", "三人围桌居中"),
        "cg07": ("center", "贴墙捕头单人居中"),
        "cg08": ("center", "托盘双人居中"),
        "cg09": ("left", "刀客近景与握刀手势在画面左半"),
        "cg10": ("center", "巷道对峙双人中轴"),
        "cg11": ("center", "棋盘双人对坐居中"),
        "cg12": ("center", "书卷双人共案居中"),
        "cg13": ("center", "门口双人对称"),
        "cg14": ("center", "近景双人对坐居中"),
        "cg15": ("center", "台上说书人居中，听众环列"),
        "cg16": ("center", "倒酒双人居中"),
        "cg17": ("left", "两人在左侧门边对书，右侧门框为背景"),
        "cg18": ("center", "门口双人平衡"),
        "cg19": ("center", "近景伤护双人居中"),
        "cg20": ("center", "灯下单人居中"),
        "cg21": ("center", "街面三人纵深居中"),
        "cg22": ("center", "交刀近景居中"),
        "cg23": ("center", "纸面双人对案居中"),
        "cg24": ("center", "桌前护理双人居中"),
        "cg25": ("center", "灶边双人对称"),
        "cg26": ("center", "雪道双人纵深居中"),
        "cg27": ("right", "提灯人影在右侧巷尾，左侧为背影前景"),
        "cg28": ("center", "柜前三人平衡构图"),
    }

define WORK_BG_MENU_DAY = "images/bg/VN10-105.jpg"
