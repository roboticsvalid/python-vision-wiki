import cv2
import numpy as np

# np.random.default_rng(씨앗): 난수 생성기를 돌려준다. 씨앗이 같으면 매번 같은 난수가 나온다
rng = np.random.default_rng(5)
# np.full(모양, 값, dtype): 모든 칸이 같은 값인 배열을 만들어 돌려준다
g = np.full((200, 300), 90, dtype=np.uint8)
# cv2.rectangle(사진, 왼쪽위(x, y), 오른쪽아래(x, y), 색, 두께): 사각형을 그린다. 두께 -1은 속을 채운다
cv2.rectangle(g, (40, 50), (140, 150), 170, -1)                 # 대비 큰 부품
# cv2.circle(사진, 중심(x, y), 반지름, 색, 두께): 원을 그린다. 두께 -1은 속을 채운다
cv2.circle(g, (220, 100), 45, 115, -1)                           # 대비 작은 부품 (배경과 25 차이)
# np.clip(배열, 최소, 최대): 범위를 벗어난 값을 최소·최대로 자른 배열을 돌려준다
g = np.clip(g + rng.normal(0, 8, g.shape), 0, 255).astype(np.uint8)
# cv2.GaussianBlur(사진, (커널 가로, 세로), 0): 가운데에 무게를 더 둔 평균으로 흐리게 한 사진을 돌려준다
g = cv2.GaussianBlur(g, (5, 5), 0)

for lo, hi in [(10, 30), (30, 90), (60, 180)]:
    # cv2.Canny(흑백 사진, 아래 기준, 위 기준): 경계선만 흰색인 사진을 돌려준다
    e = cv2.Canny(g, lo, hi)
    # cv2.countNonZero(흑백 사진): 0이 아닌 픽셀 수를 돌려준다
    print(f"기준 {lo:2d}/{hi:3d}: 사각형 쪽 {cv2.countNonZero(e[:, 30:150]):5d}, 원 쪽 {cv2.countNonZero(e[:, 170:270]):5d}, 전체 {cv2.countNonZero(e):5d}")
# 기준 10/ 30: 사각형 쪽  5203, 원 쪽  4715, 전체 13460
# 기준 30/ 90: 사각형 쪽   400, 원 쪽   332, 전체   732
# 기준 60/180: 사각형 쪽   400, 원 쪽     0, 전체   400
