import cv2
import numpy as np

img = np.zeros((1, 3, 3), dtype=np.uint8)   # 세로 1, 가로 3, 채널 3인 아주 작은 컬러 사진
img[0, 0] = (0, 0, 255)                      # BGR 순서이므로 (0, 0, 255)는 빨강
img[0, 1] = (0, 255, 0)                      # 초록
img[0, 2] = (255, 0, 0)                      # 파랑
b, g, r = cv2.split(img)                     # cv2.split: 컬러 사진을 채널 3장으로 나눠 돌려준다
print("R 채널:", r[0])
# cv2.cvtColor(사진, 변환 방식): 색 표현을 바꾼 새 사진을 돌려준다
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)   # 흑백으로
print("흑백:", gray[0])
rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)     # RGB 순서로
print("RGB로 바꾼 첫 픽셀:", rgb[0, 0])
# R 채널: [255   0   0]
# 흑백: [ 76 150  29]
# RGB로 바꾼 첫 픽셀: [255   0   0]
