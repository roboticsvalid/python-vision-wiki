from pathlib import Path
import cv2
import numpy as np

NAMES, SIZE = ["bolt", "nut", "washer"], 640
SPRITES = [[cv2.imread(str(p), cv2.IMREAD_UNCHANGED) for p in sorted(Path("samples/sprites").glob(n + "_*.png"))]
           for n in NAMES]

def make_background(rng):
    """색, 얼룩, 밝기 기울기를 무작위로 섞은 배경을 만든다."""
    spots = cv2.resize(rng.normal(0, 1, (6, 6)).astype(np.float32), (SIZE, SIZE), interpolation=cv2.INTER_CUBIC)
    ramp = np.linspace(rng.uniform(0.7, 1.3), rng.uniform(0.7, 1.3), SIZE)[None, :, None]
    return rng.uniform(20, 170, 3) * ramp + (spots * rng.uniform(2, 12))[..., None]

def paste(image, part, x, y, angle, scale, rng):
    """부품을 돌리고 줄여 (x, y)에 붙인 뒤, 부품이 덮은 상자를 돌려준다."""
    h, w = part.shape[:2]
    m = cv2.getRotationMatrix2D((w / 2, h / 2), angle, scale)
    m[:, 2] += (x - w / 2, y - h / 2)
    layer = cv2.warpAffine(part, m, (SIZE, SIZE)).astype(np.float32)
    alpha = layer[..., 3:] / 255
    shadow = cv2.GaussianBlur(np.roll(alpha[..., 0], rng.integers(-6, 7, 2), (0, 1)), (0, 0), 5)[..., None]
    image *= 1 - rng.uniform(0.2, 0.55) * shadow                       # 그림자를 먼저 깐다
    image[:] = image * (1 - alpha) + layer[..., :3] * rng.uniform(0.75, 1.2) * alpha
    ys, xs = np.where(alpha[..., 0] > 0.5)
    return (xs.min(), ys.min(), xs.max(), ys.max()) if len(xs) > 50 else None

def make_one(seed):
    """합성 사진 한 장과 YOLO 라벨 줄 목록을 돌려준다."""
    rng = np.random.default_rng(seed)
    image, lines, placed = make_background(rng), [], []
    base = rng.uniform(0.35, 1.05)                                      # 사진마다 카메라 높이가 다른 셈
    for _ in range(rng.integers(3, 16)):
        x, y = rng.uniform(20, SIZE - 20, 2)
        if any(np.hypot(x - a, y - b) < 150 * base for a, b in placed):   # 너무 겹치면 건너뛴다
            continue
        placed.append((x, y))
        k = int(rng.integers(3))
        part = SPRITES[k][rng.integers(len(SPRITES[k]))]
        box = paste(image, part, x, y, rng.uniform(0, 360), base * rng.uniform(0.9, 1.1), rng)
        if box:
            x0, y0, x1, y1 = np.array(box) / SIZE
            lines.append(f"{k} {(x0 + x1) / 2:.5f} {(y0 + y1) / 2:.5f} {x1 - x0:.5f} {y1 - y0:.5f}")
    image = cv2.GaussianBlur(image, (0, 0), rng.uniform(0.3, 1.1))
    image += rng.normal(0, rng.uniform(1, 6), image.shape)              # 카메라 잡티
    return np.clip(image, 0, 255).astype(np.uint8), lines

if __name__ == "__main__":
    root = Path("parts_data")
    for split, seeds in {"train": range(0, 40), "val": range(9000, 9010)}.items():
        (root / "images" / split).mkdir(parents=True, exist_ok=True)
        (root / "labels" / split).mkdir(parents=True, exist_ok=True)
        boxes = 0
        for s in seeds:
            image, lines = make_one(s)
            cv2.imwrite(str(root / "images" / split / f"{s:05d}.jpg"), image)
            (root / "labels" / split / f"{s:05d}.txt").write_text("\n".join(lines))
            boxes += len(lines)
        print(f"{split}: 사진 {len(seeds)}장, 박스 {boxes}개")
    (root / "data.yaml").write_text("train: images/train\nval: images/val\nnames: [bolt, nut, washer]\n")
# train: 사진 40장, 박스 261개
# val: 사진 10장, 박스 57개
