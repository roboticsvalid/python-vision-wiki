import cv2
import numpy as np

# np.array(목록): 파이썬 목록을 NumPy 배열로 바꿔 돌려준다
K = np.array([[800, 0, 320], [0, 800, 240], [0, 0, 1]], dtype=np.float64)
dist = np.array([-0.20, 0.05, 0, 0, 0], dtype=np.float64)

pts = np.array([[[330, 245]], [[500, 240]], [[620, 450]]], dtype=np.float32)    # 중심 근처, 오른쪽, 오른쪽 아래 모서리
# cv2.undistortPoints(점들, K, 왜곡 계수): 점 좌표의 렌즈 왜곡을 펴서 돌려준다
fixed = cv2.undistortPoints(pts, K, dist, P=K)
for p, q in zip(pts[:, 0], fixed[:, 0]):
    print(f"찍힌 좌표 ({p[0]:.0f}, {p[1]:.0f}) -> 보정 ({q[0]:.1f}, {q[1]:.1f}), 이동 {np.linalg.norm(q - p):.1f}px")
# 찍힌 좌표 (330, 245) -> 보정 (330.0, 245.0), 이동 0.0px
# 찍힌 좌표 (500, 240) -> 보정 (501.9, 240.0), 이동 1.9px
# 찍힌 좌표 (620, 450) -> 보정 (633.5, 459.5), 이동 16.5px
