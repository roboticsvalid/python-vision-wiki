import cv2
import numpy as np

# np.full(모양, 값, dtype): 모든 칸이 같은 값인 배열을 만들어 돌려준다
board = np.full((50, 100, 3), (40, 130, 40), dtype=np.uint8)       # 초록 기판
# cv2.rectangle(사진, 왼쪽위(x, y), 오른쪽아래(x, y), 색, 두께): 사각형을 그린다. 두께 -1은 속을 채운다
cv2.rectangle(board, (35, 15), (65, 35), (40, 40, 180), -1)         # 빨간 부품
# cv2.cvtColor(사진, 변환 방식): 색 표현(BGR, 흑백, HSV 등)을 바꾼 새 사진을 돌려준다
gray = cv2.cvtColor(board, cv2.COLOR_BGR2GRAY)
r = board[:, :, 2]
print("흑백  : 부품", gray[25, 50], " 기판", gray[5, 5], " 차이", abs(int(gray[25, 50]) - int(gray[5, 5])))
print("R 채널: 부품", r[25, 50], " 기판", r[5, 5], " 차이", abs(int(r[25, 50]) - int(r[5, 5])))
# 흑백  : 부품 82  기판 93  차이 11
# R 채널: 부품 180  기판 40  차이 140
