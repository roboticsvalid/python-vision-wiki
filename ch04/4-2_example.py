import cv2
import numpy as np

# np.random.default_rng(씨앗): 난수 생성기를 돌려준다. 씨앗이 같으면 매번 같은 난수가 나온다
rng = np.random.default_rng(1)
# np.full(모양, 값, dtype): 모든 칸이 같은 값인 배열을 만들어 돌려준다
base = np.full((200, 300), 60.0)
for cx in [60, 150, 240]:
    # cv2.circle(사진, 중심(x, y), 반지름, 색, 두께): 원을 그린다. 두께 -1은 속을 채운다
    cv2.circle(base, (cx, 100), 30, 190, -1)                       # 부품 3개

for light in [1.0, 0.6, 1.3]:
    # np.clip(배열, 최소, 최대): 범위를 벗어난 값을 최소·최대로 자른 배열을 돌려준다
    img = np.clip(base * light + rng.normal(0, 6, base.shape), 0, 255).astype(np.uint8)
    # cv2.threshold(흑백 사진, 기준값, 최댓값, 방식): (실제 기준값, 0·255로 나눈 사진)을 돌려준다
    _, fixed = cv2.threshold(img, 128, 255, cv2.THRESH_BINARY)
    t, otsu = cv2.threshold(img, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    # cv2.connectedComponents(흑백 사진): (덩어리 수, 덩어리 번호 사진)을 돌려준다(배경도 1개로 센다)
    nf = cv2.connectedComponents(fixed)[0] - 1
    no = cv2.connectedComponents(otsu)[0] - 1
    print(f"조명 {light:.1f}: 고정(128) {nf}개 | 오츠(기준 {t:.0f}) {no}개")
# 조명 1.0: 고정(128) 3개 | 오츠(기준 83) 3개
# 조명 0.6: 고정(128) 55개 | 오츠(기준 60) 3개
# 조명 1.3: 고정(128) 3개 | 오츠(기준 102) 3개
