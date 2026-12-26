# ============================================================
#  书法标题（流金大理石）。字形包围盒居中几何走 fv_logo_layout；
#  顶边安全距 / 限高 / 中心比例由核心层 fw_logo_target() + fw_menu_anchors()
#  按当前横/竖屏实算，作品配置 WORK_LOGO_BBOX / WORK_LOGO_CENTER_X 可覆盖。
# ============================================================

init python:

    VN3_LOGO_PERIOD = 762
    VN3_LOGO_GOLD = "images/ui/gold_flow_762.png"

    def fv_logo_layout():
        """Logo 可见包围盒去透明边后的摆放几何（作品级参数位，不在屏内写死）。

        返回 crop（相对原 mask 画布的包围盒）、zoom、显示宽高、中心 x 与顶边距。
        放大规则对标 VN3《光蚀之处》实测占比（横屏 宽/屏宽≈0.56、高/屏高≈0.35），
        由核心层 fw_logo_target() 给比例；按 bbox 等比换算，宽高互相钳制，不拉伸。
        WORK_LOGO_CENTER_X 仍可作品级覆盖；旧 WORK_LOGO_MAX_H / WORK_LOGO_TOP_MARGIN
        不再参与统一放大规则（避免把对标 VN3 的占比重新压回旧小尺寸）。
        """
        bbox = tuple(getattr(store, "WORK_LOGO_BBOX", None) or (0, 0, WORK_LOGO_W, WORK_LOGO_H))
        bx, by, bw, bh = bbox
        bw = float(bw) if bw > 0 else float(WORK_LOGO_W)
        bh = float(bh) if bh > 0 else float(WORK_LOGO_H)
        aspect = bw / bh

        m = fw_metrics()
        target = fw_logo_target()
        anc = fw_menu_anchors()

        if m["portrait"]:
            # 竖屏：以安全宽 × 目标宽占比定宽。高度先受锚点预留的竖屏 LOGO 带
            # （ch*0.237）钳制，避免压到下方导航列；再受竖屏高上限兜底。
            dw = m["safe_w"] * target["w_ratio"]
            dh = dw / aspect
            band_cap = m["ch"] * 0.237
            h_cap = min(band_cap, m["ch"] * target["h_max"])
            if dh > h_cap:
                dh = h_cap
                dw = dh * aspect
        else:
            # 横屏：以 cover 画布宽 × 目标宽占比定宽（基线口径同 VN9，cw/ch），
            # 高度受画布高 0.52 上限兜底；宽占比硬下限 0.56，不足时高上限上浮到 0.55。
            dw = m["cw"] * target["w_target"]
            dh = dw / aspect
            h_cap = m["ch"] * target["h_max"]
            if dh > h_cap:
                dh = h_cap
                dw = dh * aspect
            # 宽下限救援：被高上限压到 0.56 以下时，允许高上浮到 float 上限再等比放大。
            w_min = target.get("w_min", 0.56)
            if dw / m["cw"] < w_min:
                h_cap2 = m["ch"] * target.get("h_max_float", target["h_max"])
                dw = m["cw"] * w_min
                dh = dw / aspect
                if dh > h_cap2:
                    dh = h_cap2
                    dw = dh * aspect
            w_cap = m["cw"] * target["w_max"]
            if dw > w_cap:
                dw = w_cap
                dh = dw / aspect
            # 与导航列 / 进度卡 / 关于退出 / 外链按横/纵缝距让位（不缩 LOGO、不拉伸）。
            gap_x = 25.0
            gap_y = 24.0
            other_rects = [anc.get(k) for k in ("nav_rect", "card_rect", "quiet_rect", "promo_rect")
                           if anc.get(k)]
            cx_raw = getattr(store, "WORK_LOGO_CENTER_X", None)
            if cx_raw is None:
                cx_px = anc["logo_center_x"]
            elif 0.0 < cx_raw <= 1.0:
                cx_px = m["cw"] * cx_raw
            else:
                cx_px = float(cx_raw)
            logo_top = anc["logo_top"]
            half_w = dw / 2.0
            half_h = dh / 2.0
            cy = logo_top + dh / 2.0
            for rr in other_rects:
                rx0, ry0, rx1, ry1 = rr
                x_overlap = not (rx1 <= cx_px - half_w or rx0 >= cx_px + half_w)
                y_overlap = not (ry1 <= cy - half_h or ry0 >= cy + half_h)
                if x_overlap:
                    if ry1 <= cy:
                        half_h = min(half_h, max(0.0, cy - gap_y - ry1))
                    elif ry0 >= cy:
                        half_h = min(half_h, max(0.0, ry0 - gap_y - cy))
                    else:
                        half_h = 0.0
                if y_overlap:
                    if rx1 <= cx_px:
                        half_w = min(half_w, max(0.0, cx_px - gap_x - rx1))
                    elif rx0 >= cx_px:
                        half_w = min(half_w, max(0.0, rx0 - cx_px))
                    else:
                        half_w = 0.0
            if half_w > 0:
                max_dw = 2.0 * half_w
                if dw > max_dw:
                    dw = max_dw
                    dh = dw / aspect
            if half_h > 0:
                max_dh = 2.0 * half_h
                if dh > max_dh:
                    dh = max_dh
                    dw = dh * aspect

            # 宽下限硬保：让位压缩不得把宽压到 w_min 以下；不足按宽下限回等比，
            # 不拉伸、不重绘。横屏宽占比 0.56 为硬约束，优先于让位缩量；
            # 像素取整上抬半档，避免 int 四舍五入把比值落到 0.56 以下。
            if dw / m["cw"] < w_min:
                dw = m["cw"] * (w_min + 0.001)
                dh = dw / aspect

        zoom = dh / bh
        center_x = getattr(store, "WORK_LOGO_CENTER_X", None)
        if center_x is None:
            center_x = anc["logo_center_x"]
        top = anc["logo_top"]

        # 返回前整数层宽下限兜底：横屏不得因让位/取整把宽压到 0.56 以下。
        _w = int(round(dw))
        _h = int(round(dh))
        if not m["portrait"] and (_w / m["cw"]) < w_min:
            _w = int(m["cw"] * w_min + 0.999)
            _h = int(round(_w / aspect))

        return {
            "crop": bbox,
            "zoom": zoom,
            "w": _w,
            "h": _h,
            "center_x": center_x,
            "top": int(round(top)),
            "ratio_w": dw / m["cw"],
            "ratio_h": dh / m["ch"],
        }

    def vn3_logo_layout():
        return fv_logo_layout()

    def _fv_logo_reduce():
        try:
            return bool(persistent.reduce_motion)
        except Exception:
            return False

    def fv_title_breathe_guard():
        """标题呼吸：减少动态时回落静态 vn3_flat，否则挂呼吸变换。"""
        if _fv_logo_reduce():
            return store.vn3_flat
        return store.fv_title_breathe


transform vn3_gold_flow_a:
    xoffset 0
    linear 10.0 xoffset -762
    repeat

transform vn3_gold_flow_b:
    xoffset -320
    linear 17.0 xoffset -1082
    repeat

image vn3_logo_gold_base = Transform(
    AlphaMask(At(VN3_LOGO_GOLD, vn3_gold_flow_a), WORK_LOGO_MASK),
    crop=(0, 0, WORK_LOGO_W, WORK_LOGO_H))

image vn3_logo_gold_sheen = Transform(
    AlphaMask(At(VN3_LOGO_GOLD, vn3_gold_flow_b), WORK_LOGO_MASK),
    crop=(0, 0, WORK_LOGO_W, WORK_LOGO_H),
    alpha=0.30,
    blend="add")

image vn3_title_logo = Fixed(
    "vn3_logo_gold_base",
    "vn3_logo_gold_sheen",
    xysize=(WORK_LOGO_W, WORK_LOGO_H))

transform vn3_title_breathe:
    alpha 0.94
    linear 7.0 alpha 1.0
    linear 7.0 alpha 0.94
    repeat

transform fv_title_breathe:
    alpha 0.94
    linear 7.0 alpha 1.0
    linear 7.0 alpha 0.94
    repeat
