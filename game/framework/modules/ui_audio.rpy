# 本部 BGM 槽（第三方 CC0 1.0 素材，素材自身许可；项目本体为 MIT，台账见 qa 音乐授权台账 csv）
# 2026-12-11 BGM 重做：5 槽扩为 7 槽；播放走 relative_volume（Ren'Py 8.5 music.play 无 volume 形参）。
init offset = 1

default vn3_bgm_key = None
default vn3_last_bgm_error = None

define audio.bgm_title = "audio/bgm/title.mp3"
define audio.bgm_day = "audio/bgm/day.mp3"
define audio.bgm_suspense = "audio/bgm/suspense.ogg"
define audio.bgm_tension = "audio/bgm/tension.mp3"
define audio.bgm_emotional = "audio/bgm/emotional.ogg"
define audio.bgm_ending = "audio/bgm/ending.mp3"
define audio.bgm_night = "audio/bgm/night.mp3"

init python:
    VN3_BGM = {
        "title": "audio/bgm/title.mp3",
        "day": "audio/bgm/day.mp3",
        "suspense": "audio/bgm/suspense.ogg",
        "tension": "audio/bgm/tension.mp3",
        "emotional": "audio/bgm/emotional.ogg",
        "ending": "audio/bgm/ending.mp3",
        "night": "audio/bgm/night.mp3",
    }

    def vn3_bgm(key, fade=1.5, fadeout=None, volume=0.55):
        """切 BGM：同一首不重开；缺文件静默跳过并记错误；交叉淡入淡出。
        fade：常规 1.5，冲击/转折 0.6，收束 2.0；fadeout 缺省同 fade；
        volume 仅作用 music 通道（relative_volume 0.5~0.6），不碰 voice。"""
        if fadeout is None:
            fadeout = fade
        path = VN3_BGM.get(key, key)
        if not path:
            return False
        try:
            if not renpy.loadable(path):
                store.vn3_last_bgm_error = "not loadable: %s" % path
                return False
            store.vn3_bgm_key = key
            cur = renpy.audio.music.get_playing(channel="music")
            if cur:
                norm = str(cur).replace("\\", "/")
                if norm == path or norm.endswith("/" + path) or norm.endswith(path):
                    return True
            renpy.audio.music.play(path, channel="music", loop=True,
                                   fadein=fade, fadeout=fadeout,
                                   relative_volume=volume)
            return True
        except Exception as e:
            store.vn3_last_bgm_error = "%r (%r)" % (path, e)
            return False

    def vn3_bgm_resume():
        key = getattr(store, "vn3_bgm_key", None)
        return vn3_bgm(key, fade=0.0) if key else False

    def vn3_bgm_stop(fade=1.5):
        try:
            if renpy.audio.music.get_playing(channel="music"):
                renpy.audio.music.stop(channel="music", fadeout=fade)
            return True
        except Exception:
            return False


label after_load:
    $ vn3_bgm_resume()
    return
