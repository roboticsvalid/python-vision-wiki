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
    image, lines = make_one_obb(7)
    for line in lines:                                                  # 라벨을 그려 눈으로 확인한다
        pts = (np.array(line.split()[1:], float).reshape(4, 2) * SIZE).astype(int)
        cv2.polylines(image, [pts], True, (0, 200, 255), 3)
    cv2.imwrite("obb_check.jpg", image)
    print("박스", len(lines), "개, 첫 줄:", lines[0])
# 박스 6 개, 첫 줄: 1 0.68739 0.04091 0.82535 0.17436 0.70708 0.29662 0.56912 0.16317
