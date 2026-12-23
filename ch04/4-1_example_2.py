import cv2
import numpy as np

# np.random.default_rng(씨앗): 난수 생성기를 돌려준다. 씨앗이 같으면 매번 같은 난수가 나온다
rng = np.random.default_rng(0)
# np.full(모양, 값, dtype): 모든 칸이 같은 값인 배열을 만들어 돌려준다
img = np.full((200, 300), 50, dtype=np.uint8)                       # 어두운 트레이
for cx in [50, 110, 170, 230]:
    # cv2.circle(사진, 중심(x, y), 반지름, 색, 두께): 원을 그린다. 두께 -1은 속을 채운다
    cv2.circle(img, (cx, 100), 22, 210, -1)                         # 흰 알약 4개
# np.clip(배열, 최소, 최대): 범위를 벗어난 값을 최소·최대로 자른 배열을 돌려준다
img = np.clip(img + rng.normal(0, 8, img.shape), 0, 255).astype(np.uint8)

# cv2.threshold(흑백 사진, 기준값, 최댓값, 방식): (실제 기준값, 0·255로 나눈 사진)을 돌려준다
_, b = cv2.threshold(img, 128, 255, cv2.THRESH_BINARY)
# cv2.connectedComponents(흑백 사진): (덩어리 수, 덩어리 번호 사진)을 돌려준다(배경도 1개로 센다)
n = cv2.connectedComponents(b)[0] - 1                               # 흰 덩어리 수 (0번은 배경)
# cv2.countNonZero(흑백 사진): 0이 아닌 픽셀 수를 돌려준다
print("알약 수:", n, " 흰 픽셀 비율:", round(cv2.countNonZero(b) / b.size, 3))
# 알약 수: 4  흰 픽셀 비율: 0.101
