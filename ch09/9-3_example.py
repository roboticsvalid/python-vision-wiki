import cv2
import numpy as np

# np.zeros(모양, dtype): 모든 칸이 0인 배열을 만들어 돌려준다
binary = np.zeros((160, 400), dtype=np.uint8)
for cx in [70, 200, 330]:
    # cv2.circle(사진, 중심(x, y), 반지름, 색, 두께): 원을 그린다. 두께 -1은 속을 채운다
    cv2.circle(binary, (cx, 80), 50, 255, -1)              # 와셔 바깥
for cx in [70, 330]:
    cv2.circle(binary, (cx, 80), 20, 0, -1)                # 구멍 (가운데 와셔는 구멍 없음)

# cv2.findContours(흑백 사진, 찾는 방식, 저장 방식): (윤곽선 목록, 계층 정보)를 돌려준다
contours, hier = cv2.findContours(binary, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_SIMPLE)
outers = [i for i in range(len(contours)) if hier[0][i][3] == -1]
# cv2.boundingRect(윤곽선): 감싸는 반듯한 사각형 (x, y, 너비, 높이)를 돌려준다
outers.sort(key=lambda i: cv2.boundingRect(contours[i])[0])
for n, i in enumerate(outers, 1):
    holes = sum(1 for j in range(len(contours)) if hier[0][j][3] == i)
    print(f"와셔 {n}: 구멍 {holes}개 -> {'OK' if holes == 1 else 'NG'}")
# 와셔 1: 구멍 1개 -> OK
# 와셔 2: 구멍 0개 -> NG
# 와셔 3: 구멍 1개 -> OK
