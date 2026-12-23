import cv2
import numpy as np

image = cv2.imread("samples/bottles.png")
hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
green = cv2.inRange(hsv, (70, 80, 50), (95, 255, 220))              # 라벨의 초록색
green = cv2.morphologyEx(green, cv2.MORPH_CLOSE, np.ones((75, 5), np.uint8))   # 가운데 흰 띠를 메운다
boxes = [cv2.boundingRect(c) for c in cv2.findContours(green, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)[0]
         if cv2.contourArea(c) > 5000]
for i, (x, y, w, h) in enumerate(sorted(boxes), 1):
    print(f"{i}번 병: 가운데 x {x + w // 2}, 라벨 위쪽 y {y}, 폭 {w}")
# 1번 병: 가운데 x 134, 라벨 위쪽 y 441, 폭 154
# 2번 병: 가운데 x 368, 라벨 위쪽 y 441, 폭 148
# 3번 병: 가운데 x 603, 라벨 위쪽 y 441, 폭 144
# 4번 병: 가운데 x 837, 라벨 위쪽 y 436, 폭 152
# 5번 병: 가운데 x 1072, 라벨 위쪽 y 441, 폭 148
# 6번 병: 가운데 x 1306, 라벨 위쪽 y 440, 폭 153
