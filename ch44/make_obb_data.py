"""회전 박스 학습 데이터 만들기: obb_data 폴더에 합성 사진과 라벨, data.yaml을 만든다. 먼저 실행한 뒤 학습 예제를 실행한다."""
from pathlib import Path
import cv2
import numpy as np
from make_data import SPRITES, SIZE, make_background, paste

def sprite_box(part):
    """부품 조각에 딱 맞는 회전 사각형의 네 꼭짓점을 돌려준다."""
    solid = (part[..., 3] > 127).astype(np.uint8)
    points = np.vstack(cv2.findContours(solid, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0])
    return cv2.boxPoints(cv2.minAreaRect(points))

def make_one_obb(seed):
    """합성 사진 한 장과 회전 박스 라벨 줄을 돌려준다."""
    rng = np.random.default_rng(seed)
    image, lines, placed = make_background(rng), [], []
    base = rng.uniform(0.35, 1.05)
    for _ in range(rng.integers(3, 16)):
        x, y = rng.uniform(60, SIZE - 60, 2)
        if any(np.hypot(x - a, y - b) < 150 * base for a, b in placed):
            continue
        placed.append((x, y))
        k = int(rng.integers(3))
        part, angle = SPRITES[k][rng.integers(len(SPRITES[k]))], rng.uniform(0, 360)
        paste(image, part, x, y, angle, base, rng)
        h, w = part.shape[:2]
        m = cv2.getRotationMatrix2D((w / 2, h / 2), angle, base)        # 붙일 때와 같은 변환
        m[:, 2] += (x - w / 2, y - h / 2)
        corners = (sprite_box(part) @ m[:, :2].T + m[:, 2]) / SIZE
        lines.append(f"{k} " + " ".join(f"{v:.5f}" for v in np.clip(corners, 0, 1).ravel()))
    image += rng.normal(0, rng.uniform(1, 6), image.shape)
    return np.clip(image, 0, 255).astype(np.uint8), lines

if __name__ == "__main__":
    root = Path("obb_data")
    for split, seeds in (("train", range(0, 700)), ("val", range(1000, 1080))):      # 학습용 700장, 검증용 80장
        for kind in ("images", "labels"):
            (root / kind / split).mkdir(parents=True, exist_ok=True)
        for seed in seeds:
            image, lines = make_one_obb(seed)
            cv2.imwrite(str(root / "images" / split / f"{seed:04d}.jpg"), image)
            (root / "labels" / split / f"{seed:04d}.txt").write_text("\n".join(lines), encoding="utf-8")
        print(split, len(seeds), "장")
    names = "\n".join(f"  {i}: {n}" for i, n in enumerate(["bolt", "nut", "washer"]))
    (root / "data.yaml").write_text(f"path: {root.resolve().as_posix()}\ntrain: images/train\nval: images/val\nnames:\n{names}\n", encoding="utf-8")
    print("obb_data/data.yaml 저장")
