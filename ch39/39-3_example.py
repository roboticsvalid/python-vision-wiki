import cv2
import numpy as np

def tilt_of(mask):
    """이진 사진에서 가장 큰 덩어리의 (기울기, 가운데)를 돌려준다. 없으면 None이다."""
    cs = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)[0]
    if not cs or max(map(cv2.contourArea, cs)) < 800:
        return None
    (cx, cy), _, angle = cv2.minAreaRect(max(cs, key=cv2.contourArea))
    return (angle + 45) % 90 - 45, (cx, cy)                         # 가로·세로에서 벗어난 각도

if __name__ == "__main__":
    hsv = cv2.cvtColor(cv2.imread("samples/bottles.png"), cv2.COLOR_BGR2HSV)
    red = cv2.inRange(hsv, (0, 120, 90), (8, 255, 255)) | cv2.inRange(hsv, (172, 120, 90), (179, 255, 255))
    green = cv2.inRange(hsv, (70, 80, 50), (95, 255, 220))
    green = cv2.morphologyEx(green, cv2.MORPH_CLOSE, np.ones((75, 5), np.uint8))
    for i, cx in enumerate([133, 368, 602, 838, 1071, 1306], 1):
        cap, label = tilt_of(red[:, cx - 90:cx + 90]), tilt_of(green[:, cx - 90:cx + 90])
        cap_text = f"{cap[0]:+.1f}도, 높이 y {cap[1][1]:.0f}" if cap else "없음"
        print(f"{i}번 병: 뚜껑 {cap_text} / 라벨 {label[0]:+.1f}도")
# 1번 병: 뚜껑 +2.2도, 높이 y 207 / 라벨 +0.0도
# 2번 병: 뚜껑 +10.8도, 높이 y 198 / 라벨 +0.0도
# 3번 병: 뚜껑 +0.0도, 높이 y 207 / 라벨 +0.0도
# 4번 병: 뚜껑 +0.0도, 높이 y 207 / 라벨 +4.8도
# 5번 병: 뚜껑 없음 / 라벨 +0.0도
# 6번 병: 뚜껑 +0.0도, 높이 y 208 / 라벨 +0.0도
