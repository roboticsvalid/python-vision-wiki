import cv2
import numpy as np
from find_table import find_table

CAMERA = np.array([80, -310, 575])                        # 카메라 위치(작업대 기준 mm). 줄자로 잰다
PART_H = 14                                               # 부품 높이(mm)

def find_parts(image, H):
    """사진에서 주황 부품을 찾아 [(x mm, y mm, 각도), ...]를 돌려준다."""
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
    mask = cv2.inRange(hsv, (5, 130, 90), (20, 255, 255))
    parts = []
    for c in cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0]:
        if cv2.contourArea(c) < 3000:
            continue
        mm = cv2.perspectiveTransform(c.astype(np.float32), H)     # 윤곽선 전체를 mm로 바꾼다
        mm = mm.reshape(-1, 2)
        mm += (CAMERA[:2] - mm) * (PART_H / 2) / CAMERA[2]         # 높이 때문에 밀린 만큼 되돌린다
        box = cv2.boxPoints(cv2.minAreaRect(mm.astype(np.float32)))
        a, b = box[1] - box[0], box[2] - box[1]
        long = a if np.hypot(*a) > np.hypot(*b) else b             # 긴 변의 방향이 부품의 방향
        angle = np.degrees(np.arctan2(long[1], long[0])) % 180
        parts.append((*box.mean(axis=0), angle))
    return parts
