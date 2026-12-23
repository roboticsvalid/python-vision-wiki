import cv2
import numpy as np
from tiles import starts

image = cv2.imread("samples/sparse_tray.png")             # 부품이 9개만 놓인 트레이
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
edges = cv2.Canny(cv2.GaussianBlur(gray, (5, 5), 0), 40, 120)
for tile in [640, 400, 300]:
    spots = [(x, y) for y in starts(1920, tile, tile // 3) for x in starts(2560, tile, tile // 3)]
    busy = [(x, y) for x, y in spots if np.count_nonzero(edges[y:y + tile, x:x + tile]) > 100]
    print(f"조각 {tile}px: 전체 {len(spots)}개 중 {len(busy)}개만 본다")
# 조각 640px: 전체 24개 중 15개만 본다
# 조각 400px: 전체 70개 중 26개만 본다
# 조각 300px: 전체 130개 중 29개만 본다
