"""converter.py — quy đổi box thô của model về chuẩn DUY NHẤT của Lab 25:
[xmin, ymin, xmax, ymax] trong hệ 0–1000.

Đã điền hằng số theo kết quả đo thực tế trong submission/convention_probe.json
(Qwen/Qwen3-VL-4B-Instruct -> norm1000, xyxy).
"""

INFERRED_SCALE = "norm1000"
INFERRED_ORDER = "xyxy"


def to_standard_box(raw_box, img_w, img_h):
    """raw_box (4 số theo quy ước của model) -> [xmin, ymin, xmax, ymax] 0–1000 (float).

    - Đổi thứ tự trục theo INFERRED_ORDER, đổi thang đo theo INFERRED_SCALE
      (absolute_pixels: chia cho img_w / img_h rồi × 1000).
    - Sắp xếp lại để xmin <= xmax, ymin <= ymax; clip vào [0, 1000].
    """
    if raw_box is None or len(raw_box) != 4:
        raise ValueError("raw_box must contain 4 numeric values")

    a, b, c, d = map(float, raw_box)
    if INFERRED_ORDER == "xyxy":
        x1, y1, x2, y2 = a, b, c, d
    elif INFERRED_ORDER == "yxyx":
        y1, x1, y2, x2 = a, b, c, d
    else:
        raise ValueError(f"Unsupported INFERRED_ORDER: {INFERRED_ORDER}")

    if INFERRED_SCALE == "norm1000":
        pass
    elif INFERRED_SCALE == "relative01":
        x1, y1, x2, y2 = x1 * 1000.0, y1 * 1000.0, x2 * 1000.0, y2 * 1000.0
    elif INFERRED_SCALE == "absolute_pixels":
        if img_w <= 0 or img_h <= 0:
            raise ValueError("img_w and img_h must be > 0 for absolute_pixels")
        x1, x2 = (x1 / img_w) * 1000.0, (x2 / img_w) * 1000.0
        y1, y2 = (y1 / img_h) * 1000.0, (y2 / img_h) * 1000.0
    else:
        raise ValueError(f"Unsupported INFERRED_SCALE: {INFERRED_SCALE}")

    xmin, xmax = sorted((x1, x2))
    ymin, ymax = sorted((y1, y2))
    return [
        round(min(1000.0, max(0.0, xmin)), 1),
        round(min(1000.0, max(0.0, ymin)), 1),
        round(min(1000.0, max(0.0, xmax)), 1),
        round(min(1000.0, max(0.0, ymax)), 1),
    ]
