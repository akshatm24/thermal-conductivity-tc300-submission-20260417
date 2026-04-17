from pathlib import Path

from PIL import Image


def main() -> None:
    repo_root = Path(__file__).resolve().parents[1]
    src = repo_root / "outputs" / "figures" / "plot_trackb_pdp_top4.png"
    dst = repo_root / "ppt" / "figures" / "plot_trackb_pdp_top4_grid.png"

    if not src.exists():
        raise FileNotFoundError(f"Missing source figure: {src}")

    image = Image.open(src).convert("RGB")
    width, height = image.size

    panels = []
    step = height / 4.0
    for i in range(4):
        top = int(max(0, round(i * step - (18 if i > 0 else 0))))
        bottom = int(min(height, round((i + 1) * step + (18 if i < 3 else 0))))
        panels.append(image.crop((0, top, width, bottom)))

    cell_w = max(panel.width for panel in panels)
    cell_h = max(panel.height for panel in panels)
    canvas = Image.new("RGB", (cell_w * 2, cell_h * 2), "white")

    for idx, panel in enumerate(panels):
        row, col = divmod(idx, 2)
        x = col * cell_w + (cell_w - panel.width) // 2
        y = row * cell_h + (cell_h - panel.height) // 2
        canvas.paste(panel, (x, y))

    dst.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(dst)
    print(dst)


if __name__ == "__main__":
    main()
