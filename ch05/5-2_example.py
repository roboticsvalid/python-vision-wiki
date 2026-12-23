import cv2
import numpy as np

# np.random.default_rng(씨앗): 난수 생성기를 돌려준다. 씨앗이 같으면 매번 같은 난수가 나온다
rng = np.random.default_rng(1)
# np.full(모양, 값, dtype): 모든 칸이 같은 값인 배열을 만들어 돌려준다
clean = np.full((200, 300), 80, dtype=np.uint8)
# cv2.rectangle(사진, 왼쪽위(x, y), 오른쪽아래(x, y), 색, 두께): 사각형을 그린다. 두께 -1은 속을 채운다
cv2.rectangle(clean, (100, 60), (200, 140), 180, -1)                 # 부품
noisy = clean.copy()
r = rng.random(clean.shape)
noisy[r < 0.03] = 255                                                # 반사점 3%
noisy[r > 0.97] = 0                                                  # 먼지 점 3%

# cv2.GaussianBlur(사진, (커널 가로, 세로), 0): 가운데에 무게를 더 둔 평균으로 흐리게 한 사진을 돌려준다
# cv2.medianBlur(사진, 커널 크기): 주변 값의 중앙값으로 바꿔 점 잡티를 지운 사진을 돌려준다
for name, g in [("필터 없음", noisy), ("가우시안 5", cv2.GaussianBlur(noisy, (5, 5), 0)), ("미디언 5", cv2.medianBlur(noisy, 5))]:
    # np.abs(배열): 각 칸의 절댓값을 돌려준다
    diff = np.abs(g.astype(int) - clean.astype(int))
    print(f"{name:7s}: 원래 사진과 30 넘게 다른 픽셀 {int((diff > 30).sum()):5d}개")
# 필터 없음  : 원래 사진과 30 넘게 다른 픽셀  3579개
# 가우시안 5 : 원래 사진과 30 넘게 다른 픽셀  1194개
# 미디언 5  : 원래 사진과 30 넘게 다른 픽셀    23개
