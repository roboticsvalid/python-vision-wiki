import cv2
import numpy as np
from ultralytics import YOLO

def long_side(w, h, r):
    """폭, 높이, 회전(라디안)을 받아 (긴 변, 짧은 변, 긴 변의 각도 0~180도)를 돌려준다."""
    if w < h:
        w, h, r = h, w, r + np.pi / 2
    return w, h, -np.degrees(r) % 180                            # 사진은 y가 아래라 부호를 뒤집는다
