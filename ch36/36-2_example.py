import cv2
import numpy as np

CENTER, RADIUS = (480, 480), 380                          # 문자판 가운데와 반지름(픽셀)
ZERO_DEG, FULL_DEG, FULL_VALUE = 225, -45, 10             # 눈금 0과 10의 각도, 최대 눈금

gray = cv2.imread("samples/gauge.png", cv2.IMREAD_GRAYSCALE)
angles = np.arange(ZERO_DEG, FULL_DEG, -0.5)              # 눈금 0에서 시계 방향으로 0.5도씩
rad = np.radians(angles)
profile = np.zeros(len(angles))
for r in np.arange(0.22, 0.36, 0.02) * RADIUS:            # 숫자 안쪽의 원 여러 개를 더한다
    xs = (CENTER[0] + r * np.cos(rad)).round().astype(int)
    ys = (CENTER[1] - r * np.sin(rad)).round().astype(int)    # 사진은 아래로 갈수록 y가 커진다
    profile += gray[ys, xs]

needle = angles[profile.argmin()]                         # 가장 어두운 각도가 바늘이다
value = (ZERO_DEG - needle) / (ZERO_DEG - FULL_DEG) * FULL_VALUE
print(f"바늘 각도 {needle:.1f}도 -> {value:.2f} bar")
# 바늘 각도 53.5도 -> 6.35 bar
