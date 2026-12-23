import cv2
import numpy as np

# np.random.default_rng(씨앗): 난수 생성기를 돌려준다. 씨앗이 같으면 매번 같은 난수가 나온다
rng = np.random.default_rng(2)
# np.clip(배열, 최소, 최대): 범위를 벗어난 값을 최소·최대로 자른 배열을 돌려준다
empty = np.clip(rng.normal(60, 6, (200, 300)), 0, 255).astype(np.uint8)    # 빈 트레이
# cv2.threshold(흑백 사진, 기준값, 최댓값, 방식): (실제 기준값, 0·255로 나눈 사진)을 돌려준다
t, b = cv2.threshold(empty, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
hi, lo = empty[b > 0].mean(), empty[b == 0].mean()
# cv2.countNonZero(흑백 사진): 0이 아닌 픽셀 수를 돌려준다
print(f"빈 트레이 오츠 기준 {t:.0f}, 흰 픽셀 비율 {cv2.countNonZero(b) / b.size:.0%}, 두 무리 평균 차이 {hi - lo:.1f}")
print("판정:", "물체 있음" if hi - lo > 40 else "물체 없음 (차이가 너무 작음)")
# 빈 트레이 오츠 기준 59, 흰 픽셀 비율 50%, 두 무리 평균 차이 9.6
# 판정: 물체 없음 (차이가 너무 작음)
