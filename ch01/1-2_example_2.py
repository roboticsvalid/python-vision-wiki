import cv2
import numpy as np

img = np.zeros((100, 200), dtype=np.uint8)   # 세로 100, 가로 200 검은 사진
# cv2.circle(사진, 중심(x, y), 반지름, 색, 두께): 원을 그린다. 두께 -1은 속을 채운다
cv2.circle(img, (150, 30), 5, 255, -1)       # 가로 150, 세로 30 자리에 흰 점
print("img[30, 150] =", img[30, 150])         # 배열로 읽을 때는 [y, x] 순서
ys, xs = np.nonzero(img)                      # 0이 아닌 칸의 (y 목록, x 목록)을 돌려준다
print("점 위치 x 범위:", xs.min(), "~", xs.max(), " y 범위:", ys.min(), "~", ys.max())
# img[30, 150] = 255
# 점 위치 x 범위: 145 ~ 155  y 범위: 25 ~ 35
