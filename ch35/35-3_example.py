import cv2
import numpy as np

gray = cv2.GaussianBlur(cv2.imread("samples/plate.png", cv2.IMREAD_GRAYSCALE), (7, 7), 0)
circles = cv2.HoughCircles(gray, cv2.HOUGH_GRADIENT, 1.2, 80, param1=120, param2=32,
                           minRadius=20, maxRadius=60).reshape(-1, 3)
radius = np.median(circles[:, 2])                         # 대부분의 구멍 크기
print(f"구멍 {len(circles)}개, 보통 반지름 {radius:.0f}px")
for x, y, r in circles:
    if abs(r - radius) > radius * 0.1:                    # 보통보다 10% 넘게 다르면 불량
        print(f"크기 불량: ({x:.0f}, {y:.0f}) 반지름 {r:.0f}px")
print("판정:", "OK" if len(circles) == 24 else f"NG, {24 - len(circles)}개 모자람")
# 구멍 23개, 보통 반지름 43px
# 크기 불량: (362, 377) 반지름 32px
# 판정: NG, 1개 모자람
