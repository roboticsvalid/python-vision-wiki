import cv2
import numpy as np
from ultralytics import YOLO

def long_side(w, h, r):
    """폭, 높이, 회전(라디안)을 받아 (긴 변, 짧은 변, 긴 변의 각도 0~180도)를 돌려준다."""
    if w < h:
        w, h, r = h, w, r + np.pi / 2
    return w, h, -np.degrees(r) % 180                            # 사진은 y가 아래라 부호를 뒤집는다

if __name__ == "__main__":
    result = YOLO("samples/parts_obb.pt").predict("samples/test_1.png", imgsz=512, conf=0.4, verbose=False)[0]
    for (cx, cy, w, h, r), k in zip(result.obb.xywhr.tolist(), result.obb.cls.tolist()):
        if result.names[int(k)] == "bolt":
            length, width, angle = long_side(w, h, r)
            print(f"볼트 ({cx:.0f}, {cy:.0f}): 길이 {length:.0f}px, 폭 {width:.0f}px, {angle:.0f}도")
# 볼트 (107, 182): 길이 192px, 폭 62px, 172도
# 볼트 (178, 458): 길이 196px, 폭 63px, 33도
# 볼트 (631, 457): 길이 196px, 폭 66px, 84도
