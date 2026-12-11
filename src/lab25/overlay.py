"""Bước 6 — Visual overlay: Gold box (xanh lá) + Predicted box (đỏ)."""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

GOLD_COLOR = (0, 200, 0)
PRED_COLOR = (230, 0, 0)


def norm1000_to_pixels(box, img_w: int, img_h: int) -> list[int]:
    """[xmin, ymin, xmax, ymax] 0–1000 -> pixel của ảnh kích thước (img_w, img_h)."""
    x1, y1, x2, y2 = (float(v) for v in box)
    return [
        max(0, min(img_w, int(round(x1 * img_w / 1000.0)))),
        max(0, min(img_h, int(round(y1 * img_h / 1000.0)))),
        max(0, min(img_w, int(round(x2 * img_w / 1000.0)))),
        max(0, min(img_h, int(round(y2 * img_h / 1000.0)))),
    ]


def draw_overlay(image_path, gold_box, pred_box, out_path, caption: str = "") -> Path:
    """Vẽ gold (xanh lá) và pred (đỏ) lên ảnh gốc, lưu PNG vào out_path.

    - gold_box / pred_box: box 0–1000 hoặc None (bỏ qua box None).
    - Độ dày nét tỉ lệ với kích thước ảnh (≥ 3 px), có nhãn "GOLD"/"PRED".
    - caption (tuỳ chọn) in ở góc trên trái trên nền đen.
    """
    with Image.open(image_path) as raw_im:
        im = ImageOps.exif_transpose(raw_im).convert("RGB")

    w, h = im.size
    draw = ImageDraw.Draw(im)
    stroke = max(3, int(round(min(w, h) / 200.0)))
    font = ImageFont.load_default()
    pad = 3

    for box, color, label in ((gold_box, GOLD_COLOR, "GOLD"), (pred_box, PRED_COLOR, "PRED")):
        if not box or len(box) != 4:
            continue
        x1, y1, x2, y2 = norm1000_to_pixels(box, w, h)
        rx1, ry1 = max(0, min(w - 1, x1)), max(0, min(h - 1, y1))
        rx2, ry2 = max(0, min(w - 1, x2)), max(0, min(h - 1, y2))
        draw.rectangle([rx1, ry1, rx2, ry2], outline=color, width=stroke)

        tb = draw.textbbox((0, 0), label, font=font)
        tw, th = tb[2] - tb[0], tb[3] - tb[1]
        lx = rx1
        ly = max(0, ry1 - th - 2 * pad)
        draw.rectangle([lx, ly, min(w - 1, lx + tw + 2 * pad), min(h - 1, ly + th + 2 * pad)], fill=color)
        draw.text((lx + pad, ly + pad), label, fill=(255, 255, 255), font=font)

    if caption:
        tb = draw.textbbox((0, 0), caption, font=font)
        tw, th = tb[2] - tb[0], tb[3] - tb[1]
        draw.rectangle([0, 0, min(w - 1, tw + 2 * pad + 2), min(h - 1, th + 2 * pad + 2)], fill=(0, 0, 0))
        draw.text((pad + 1, pad + 1), caption, fill=(255, 255, 255), font=font)

    out = Path(out_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    im.save(out, format="PNG")
    return out
