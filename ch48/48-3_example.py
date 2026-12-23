import cv2
import numpy as np
from detector import Detector
from make_data import NAMES, SIZE, make_one

def recall(detect, seeds):
    """종류별로 정답 중 몇 %를 찾았는지 돌려준다."""
    hit, total = np.zeros(3), np.zeros(3)
    for s in seeds:
        image, lines = make_one(s)
        found = [(n, x + w / 2, y + h / 2) for n, _, (x, y, w, h) in detect(image)]
        for line in lines:
            k, cx, cy, w, h = [float(v) for v in line.split()]
            total[int(k)] += 1
            near = [f for f in found if f[0] == NAMES[int(k)] and np.hypot(f[1] - cx * SIZE, f[2] - cy * SIZE) < 20]
            hit[int(k)] += bool(near)                         # 같은 종류가 20픽셀 안에 있으면 맞힌 것
    return hit / total

exam = range(50000, 50040)                                    # 학습에 쓰지 않은 시험 사진 40장
now, new = recall(Detector("samples/parts.onnx", NAMES), exam), recall(Detector("samples/parts_int8.onnx", NAMES), exam)
for name, a, b in zip(NAMES, now, new):
    print(f"{name:6s} 지금 {a:6.1%}  새것 {b:6.1%}  차이 {(b - a) * 100:+.1f}%p")
print("판정:", "교체" if new.mean() >= now.mean() - 0.005 and (now - new).max() < 0.02 else "보류")
# bolt   지금 100.0%  새것  98.9%  차이 -1.1%p
# nut    지금 100.0%  새것 100.0%  차이 +0.0%p
# washer 지금 100.0%  새것 100.0%  차이 +0.0%p
# 판정: 교체
