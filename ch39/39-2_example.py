import cv2
import numpy as np

gray = cv2.imread("samples/bottles.png", cv2.IMREAD_GRAYSCALE)
centers = [133, 368, 602, 838, 1071, 1306]                          # 39-1절에서 찾은 병의 가운데
NECK_Y, LABEL_Y = 250, 438                                          # 병목과 라벨 위쪽

for i, cx in enumerate(centers, 1):
    column = gray[NECK_Y:LABEL_Y, cx - 15:cx + 16].mean(axis=1)     # 가운데 31줄의 평균
    drop = np.diff(cv2.GaussianBlur(column.reshape(-1, 1), (1, 5), 0).ravel())   # 바로 위 칸과의 차이
    surface = NECK_Y + int(drop.argmin()) + 1                       # 가장 크게 어두워지는 자리
    fill = (LABEL_Y - surface) / (LABEL_Y - NECK_Y)                 # 라벨 위에서 병목까지 중 찬 비율
    print(f"{i}번 병: 윗면 y {surface}, 찬 비율 {fill:.0%}")
# 1번 병: 윗면 y 317, 찬 비율 64%
# 2번 병: 윗면 y 320, 찬 비율 63%
# 3번 병: 윗면 y 387, 찬 비율 27%
# 4번 병: 윗면 y 315, 찬 비율 65%
# 5번 병: 윗면 y 319, 찬 비율 63%
# 6번 병: 윗면 y 316, 찬 비율 65%
