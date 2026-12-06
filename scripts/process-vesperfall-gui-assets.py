from __future__ import annotations

import importlib.util
from pathlib import Path
from PIL import Image

REPO_ROOT = Path(__file__).resolve().parent.parent
SRC_DIR = REPO_ROOT / "assets" / "vesperfall-ui"
OUT_DIR = REPO_ROOT / "public" / "assets" / "ui" / "vesperfall"


def load_gui_helpers():
    helper_path = Path(__file__).resolve().parent / "process-gui-assets.py"
    spec = importlib.util.spec_from_file_location("process_gui_assets", helper_path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Nao foi possivel carregar {helper_path}")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def measure_tray_cavities(tray_webp: Path) -> None:
    im = Image.open(tray_webp).convert("RGBA")
    w, h = im.size
    px = im.load()

    # Vertical bounds where interior midnight-blue velvet dominates over black obsidian rim
    top_y, bot_y = h, 0
    for y in range(h):
        blue_cols = sum(
            1 for x in range(int(w * 0.08), int(w * 0.92), 3)
            if px[x, y][3] > 200 and px[x, y][2] > px[x, y][0] + 12 and px[x, y][2] < 110
        )
        if blue_cols > 15:
            top_y = min(top_y, y)
            bot_y = max(bot_y, y)

    mid_y = (top_y + bot_y) // 2 if top_y < bot_y else h // 2
    segs: list[tuple[int, int, float]] = []
    in_seg = False
    start = 0
    for x in range(w):
        r, g, b, a = px[x, mid_y]
        is_velvet = a > 200 and (b > r + 10) and r < 45 and g < 60 and b < 115
        if is_velvet and not in_seg:
            start = x
            in_seg = True
        elif not is_velvet and in_seg:
            if x - start > 25:
                segs.append((start, x - 1, (start + x - 1) / 2))
            in_seg = False

    print(
        f"Tray {tray_webp.name} ({w}x{h}): vertical velvet y={top_y}..{bot_y} "
        f"(top={top_y/h*100:.1f}%, bottom={(h-bot_y)/h*100:.1f}%)"
    )
    if segs:
        left_pct = segs[0][0] / w * 100
        right_pct = (w - 1 - segs[-1][1]) / w * 100
        print(f"  Horizontal slots span: left={left_pct:.1f}%, right={right_pct:.1f}%")
        for i, (x0, x1, c) in enumerate(segs, start=1):
            print(f"    Slot {i}: x={x0}..{x1} (w={x1-x0+1}) center={c:.1f} ({c/w*100:.2f}%)")


def main() -> None:
    helpers = load_gui_helpers()
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    assets = [
        ("panel-sidebar-frame.jpg", "panel-sidebar-frame.webp", 640),
        ("header-title-banner.jpg", "header-title-banner.webp", 640),
        ("tray-dice-wooden.jpg", "tray-dice-wooden.webp", 680),
        ("scroll-combat-log.jpg", "scroll-combat-log.webp", 480),
        ("btn-crimson.jpg", "btn-crimson.webp", 380),
        ("btn-gold.jpg", "btn-gold.webp", 380),
        ("btn-square.jpg", "btn-square.webp", 160),
        ("modal-open-book.jpg", "modal-open-book.webp", 760),
    ]

    for src_name, out_name, max_dim in assets:
        src_path = SRC_DIR / src_name
        with Image.open(src_path) as im:
            w, h = im.size
            pre_limit = max_dim * 2
            if max(w, h) > pre_limit:
                scale = pre_limit / float(max(w, h))
                im = im.resize(
                    (max(1, round(w * scale)), max(1, round(h * scale))),
                    Image.Resampling.LANCZOS,
                )
            cut = helpers.remove_white_backdrop_bfs(im, threshold=236, feather=208)
            final_img = helpers.resize_max(cut, max_dim)
            out_path = OUT_DIR / out_name
            final_img.save(out_path, "WEBP", quality=90, method=4)
            print(f"  - {out_name}: {final_img.size} ({out_path.stat().st_size / 1024:.1f} KB)")

    measure_tray_cavities(OUT_DIR / "tray-dice-wooden.webp")


if __name__ == "__main__":
    main()
