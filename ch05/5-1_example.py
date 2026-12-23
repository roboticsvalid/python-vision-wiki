import cv2
import numpy as np

# np.random.default_rng(씨앗): 난수 생성기를 돌려준다. 씨앗이 같으면 매번 같은 난수가 나온다
rng = np.random.default_rng(0)
# np.full(모양, 값, dtype): 모든 칸이 같은 값인 배열을 만들어 돌려준다
img = np.full((200, 300), 70.0)
for cx in [60, 150, 240]:
    # cv2.circle(사진, 중심(x, y), 반지름, 색, 두께): 원을 그린다. 두께 -1은 속을 채운다
    cv2.circle(img, (cx, 100), 30, 170, -1)                         # 박스 3개
# np.clip(배열, 최소, 최대): 범위를 벗어난 값을 최소·최대로 자른 배열을 돌려준다
img = np.clip(img + rng.normal(0, 30, img.shape), 0, 255).astype(np.uint8)   # 높은 게인의 잡티

# cv2.GaussianBlur(사진, (커널 가로, 세로), 0): 가운데에 무게를 더 둔 평균으로 흐리게 한 사진을 돌려준다
for name, g in [("블러 없음", img), ("가우시안 5x5", cv2.GaussianBlur(img, (5, 5), 0)),
                ("가우시안 9x9", cv2.GaussianBlur(img, (9, 9), 0))]:
    # cv2.threshold(흑백 사진, 기준값, 최댓값, 방식): (실제 기준값, 0·255로 나눈 사진)을 돌려준다
    _, b = cv2.threshold(g, 120, 255, cv2.THRESH_BINARY)
    # cv2.connectedComponents(흑백 사진): (덩어리 수, 덩어리 번호 사진)을 돌려준다(배경도 1개로 센다)
    n = cv2.connectedComponents(b)[0] - 1
    print(f"{name:10s}: 흰 덩어리 {n:4d}개 (정답 3)")
# 블러 없음     : 흰 덩어리 1835개 (정답 3)
# 가우시안 5x5  : 흰 덩어리    3개 (정답 3)
# 가우시안 9x9  : 흰 덩어리    3개 (정답 3)
