import cv2
import numpy as np

caps = {"자리1": (40, 40, 200), "자리2": (40, 40, 190), "자리3": (60, 180, 60), "자리4": (35, 35, 120)}   # BGR
# np.zeros(모양, dtype): 모든 칸이 0인 배열을 만들어 돌려준다
img = np.zeros((100, 400, 3), dtype=np.uint8)
for i, color in enumerate(caps.values()):
    # cv2.circle(사진, 중심(x, y), 반지름, 색, 두께): 원을 그린다. 두께 -1은 속을 채운다
    cv2.circle(img, (50 + i * 100, 50), 35, color, -1)

# cv2.cvtColor(사진, 변환 방식): 색 표현(BGR, 흑백, HSV 등)을 바꾼 새 사진을 돌려준다
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
# cv2.inRange(사진, 아래값, 위값): 범위 안 픽셀은 255, 밖은 0인 마스크를 돌려준다
red1 = cv2.inRange(hsv, (0, 100, 60), (10, 255, 255))           # 빨강 앞쪽
red2 = cv2.inRange(hsv, (170, 100, 60), (179, 255, 255))        # 빨강 뒤쪽
# cv2.bitwise_or(a, b): 둘 중 하나라도 켜진 곳을 남긴 사진을 돌려준다
red = cv2.bitwise_or(red1, red2)

for i, name in enumerate(caps):
    cell = red[:, i * 100:(i + 1) * 100]
    # cv2.countNonZero(흑백 사진): 0이 아닌 픽셀 수를 돌려준다
    ratio = cv2.countNonZero(cell) / (np.pi * 35 * 35)
    print(f"{name}: 빨강 비율 {ratio:4.0%} -> {'정상(빨간 캡)' if ratio > 0.8 else '혼입 의심'}")
# 자리1: 빨강 비율 100% -> 정상(빨간 캡)
# 자리2: 빨강 비율 100% -> 정상(빨간 캡)
# 자리3: 빨강 비율   0% -> 혼입 의심
# 자리4: 빨강 비율 100% -> 정상(빨간 캡)
