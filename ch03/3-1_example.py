import cv2
import numpy as np

red = np.uint8([[[40, 40, 200]]])                       # 밝은 조명의 빨간 캡 (BGR)
for light in [1.0, 0.6, 0.3]:
    # np.clip(배열, 최소, 최대): 범위를 벗어난 값을 최소·최대로 자른 배열을 돌려준다
    px = np.clip(red.astype(float) * light, 0, 255).astype(np.uint8)
    # cv2.cvtColor(사진, 변환 방식): 색 표현(BGR, 흑백, HSV 등)을 바꾼 새 사진을 돌려준다
    h, s, v = cv2.cvtColor(px, cv2.COLOR_BGR2HSV)[0, 0]
    print(f"조명 {light:.1f}: BGR {px[0, 0]}  ->  H {h:3d}, S {s:3d}, V {v:3d}")
# 조명 1.0: BGR [ 40  40 200]  ->  H   0, S 204, V 200
# 조명 0.6: BGR [ 24  24 120]  ->  H   0, S 204, V 120
# 조명 0.3: BGR [12 12 60]  ->  H   0, S 204, V  60
