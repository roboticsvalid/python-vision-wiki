import numpy as np

table = np.array([[-180, 120], [180, 120], [180, -120], [-180, -120]], float)       # 작업대에서 본 위치
robot = np.array([[430.6, 178.9], [429.2, -181.3], [189.7, -180.4], [190.9, 180.2]])   # 손끝을 대고 읽은 로봇 값

ct, cr = table.mean(axis=0), robot.mean(axis=0)           # 두 묶음의 가운데
U, _, Vt = np.linalg.svd((table - ct).T @ (robot - cr))   # 가장 잘 맞는 회전을 구한다
R = Vt.T @ np.diag([1, np.sign(np.linalg.det(Vt.T @ U.T))]) @ U.T
t = cr - R @ ct

error = np.linalg.norm((table @ R.T + t) - robot, axis=1)
turn = np.degrees(np.arctan2(R[1, 0], R[0, 0]))
print(f"회전 {turn:.1f}도, 이동 ({t[0]:.1f}, {t[1]:.1f}) mm")
print("점마다 남은 오차(mm):", error.round(2).tolist())
np.savez("table_to_robot.npz", R=R, t=t, turn=turn)       # 로봇이나 작업대를 옮기기 전까지 계속 쓴다
# 회전 -90.2도, 이동 (310.1, -0.7) mm
# 점마다 남은 오차(mm): [0.2, 0.27, 0.37, 0.39]
