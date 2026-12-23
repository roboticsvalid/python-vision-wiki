import cv2
import numpy as np
from tracker import Tracker, find_parts

MM_PER_PX = 0.5                                           # 1픽셀이 0.5mm
cap = cv2.VideoCapture("samples/conveyor.mp4")
fps = cap.get(cv2.CAP_PROP_FPS)
empty, tracker, xs = cap.read()[1], Tracker(), {}
for i in range(1, 345):
    ok, frame = cap.read()
    if not ok:
        break
    for tid, (x, y) in tracker.update([p[1] for p in find_parts(frame, empty)]).items():
        if 150 < x < 800:                                 # 화면에 온전히 들어온 동안만 잰다
            xs.setdefault(tid, []).append((i / fps, x))

for tid, p in xs.items():
    t, x = np.array(p).T
    speed = np.polyfit(t, x, 1)[0] * MM_PER_PX            # 시간-위치 직선의 기울기가 속도
    print(f"{tid}번: {speed:.1f} mm/s ({len(p)}프레임으로 계산)")
# 1번: 112.3 mm/s (87프레임으로 계산)
# 2번: 112.5 mm/s (86프레임으로 계산)
# 3번: 112.5 mm/s (86프레임으로 계산)
# 4번: 112.6 mm/s (87프레임으로 계산)
# 5번: 112.4 mm/s (86프레임으로 계산)
# 6번: 112.5 mm/s (86프레임으로 계산)
# 7번: 112.5 mm/s (86프레임으로 계산)
# 8번: 112.4 mm/s (87프레임으로 계산)
