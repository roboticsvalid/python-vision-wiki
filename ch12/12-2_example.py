import cv2
import numpy as np

# np.random.default_rng(씨앗): 난수 생성기를 돌려준다. 씨앗이 같으면 매번 같은 난수가 나온다
rng = np.random.default_rng(0)
# np.full(모양, 값, dtype): 모든 칸이 같은 값인 배열을 만들어 돌려준다
img = np.full((200, 200), 128, dtype=np.uint8)
for x in range(20, 200, 30):
    # cv2.rectangle(사진, 왼쪽위(x, y), 오른쪽아래(x, y), 색, 두께): 사각형을 그린다. 두께 -1은 속을 채운다
    cv2.rectangle(img, (x, 40), (x + 12, 160), 30, -1)       # 검은 줄무늬 (선명한 경계)

# cv2.Laplacian(사진, 자료형): 밝기가 급하게 바뀌는 곳이 큰 값인 사진을 돌려준다(선명도 측정에 쓴다)
def sharp(g): return cv2.Laplacian(g, cv2.CV_64F).var()

print(f"원본: 선명도 {sharp(img):.0f}")
for n in [5, 15]:                                            # 가로 방향 모션 블러
    # np.ones(모양): 모든 칸이 1인 배열을 돌려준다
    k = np.ones((1, n), np.float32) / n
    print(f"번짐 {n}px: 선명도 {sharp(cv2.filter2D(img, -1, k)):.0f}")
for sigma in [3, 15]:                                        # 게인을 올린 효과
    # np.clip(배열, 최소, 최대): 범위를 벗어난 값을 최소·최대로 자른 배열을 돌려준다
    noisy = np.clip(img + rng.normal(0, sigma, img.shape), 0, 255).astype(np.uint8)
    print(f"노이즈 sigma={sigma}: 평평한 곳 표준편차 {noisy[170:195, 5:195].std():.1f}, 선명도 {sharp(noisy):.0f}")
# 원본: 선명도 784
# 번짐 5px: 선명도 97
# 번짐 15px: 선명도 51
# 노이즈 sigma=3: 평평한 곳 표준편차 3.1, 선명도 972
# 노이즈 sigma=15: 평평한 곳 표준편차 15.0, 선명도 5224
