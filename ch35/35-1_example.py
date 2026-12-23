import cv2
import numpy as np

frame = cv2.imread("samples/agv.png")
hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
yellow = cv2.inRange(hsv, (18, 90, 80), (35, 255, 255))          # 노란색만 남긴다
yellow[:360] = 0                                                 # 화면 아래 절반(바닥)만 본다
edges = cv2.Canny(yellow, 50, 150)
lines = cv2.HoughLinesP(edges, 1, np.pi / 180, 40, minLineLength=60, maxLineGap=20)
for x1, y1, x2, y2 in lines.reshape(-1, 4)[:5]:
    angle = np.degrees(np.arctan2(y1 - y2, x2 - x1)) % 180       # 가로가 0도, 세로가 90도
    print(f"({x1}, {y1}) - ({x2}, {y2})  각도 {angle:.0f}도")
print("찾은 직선:", len(lines), "개")
# (622, 717) - (627, 622)  각도 87도
# (693, 620) - (705, 719)  각도 97도
# (801, 387) - (866, 362)  각도 21도
# (815, 394) - (893, 359)  각도 24도
# (693, 627) - (703, 710)  각도 97도
# 찾은 직선: 5 개
