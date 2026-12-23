import cv2
import numpy as np

# np.random.default_rng(씨앗): 난수 생성기를 돌려준다. 씨앗이 같으면 매번 같은 난수가 나온다
rng = np.random.default_rng(2)
# np.array(목록): 파이썬 목록을 NumPy 배열로 바꿔 돌려준다
K_true = np.array([[800, 0, 320], [0, 800, 240], [0, 0, 1]], dtype=np.float64)
dist_true = np.array([-0.20, 0.05, 0, 0, 0], dtype=np.float64)
# np.zeros(모양, dtype): 모든 칸이 0인 배열을 만들어 돌려준다
board = np.zeros((9 * 6, 3), np.float32)
board[:, :2] = np.mgrid[0:9, 0:6].T.reshape(-1, 2) * 25.0          # 한 칸 25mm, 내부 코너 9x6

obj_pts, img_pts = [], []
for _ in range(15):                                                  # 15장, 화면 곳곳·여러 각도로
    rvec = rng.uniform(-0.5, 0.5, 3)
    tvec = np.array([rng.uniform(-250, 50), rng.uniform(-180, 30), rng.uniform(400, 600)])
    # cv2.projectPoints(실제 점들, 회전, 이동, K, 왜곡): 실제 3D 점이 사진의 어디에 찍히는지 돌려준다
    pts, _ = cv2.projectPoints(board, rvec, tvec, K_true, dist_true)
    obj_pts.append(board)
    img_pts.append((pts + rng.normal(0, 0.2, pts.shape)).astype(np.float32))   # 코너 검출 오차 0.2px

# cv2.calibrateCamera(실제 점들, 사진 점들, 사진 크기, None, None): (오차, 카메라 행렬 K, 왜곡 계수, 회전들, 이동들)을 돌려준다
err, K, dist, _, _ = cv2.calibrateCamera(obj_pts, img_pts, (640, 480), None, None)
print(f"재투영 오차 {err:.3f}px")
print(f"fx {K[0, 0]:.1f}, fy {K[1, 1]:.1f}, cx {K[0, 2]:.1f}, cy {K[1, 2]:.1f}  (정답 800, 800, 320, 240)")
print(f"k1 {dist[0, 0]:.3f}, k2 {dist[0, 1]:.3f}  (정답 -0.200, 0.050)")
# 재투영 오차 0.275px
# fx 799.9, fy 800.1, cx 321.1, cy 242.3  (정답 800, 800, 320, 240)
# k1 -0.198, k2 0.045  (정답 -0.200, 0.050)
