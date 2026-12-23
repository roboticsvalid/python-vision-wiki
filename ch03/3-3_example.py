import cv2
import numpy as np

def to_lab(bgr):
    # cv2.cvtColor(사진, 변환 방식): 색 표현(BGR, 흑백, HSV 등)을 바꾼 새 사진을 돌려준다
    return cv2.cvtColor(np.uint8([[bgr]]), cv2.COLOR_BGR2LAB)[0, 0].astype(float)

ref = to_lab((30, 60, 200))                                        # 기준 인쇄 색
for name, bgr in [("같은 로트", (32, 62, 198)), ("약간 연함", (50, 80, 215)), ("다른 잉크", (30, 100, 200))]:
    d = float(np.linalg.norm(to_lab(bgr) - ref))
    print(f"{name}: 색차 {d:5.1f} -> {'합격' if d < 10 else '불합격'}")
# 같은 로트: 색차   1.7 -> 합격
# 약간 연함: 색차  15.6 -> 불합격
# 다른 잉크: 색차  25.5 -> 불합격
