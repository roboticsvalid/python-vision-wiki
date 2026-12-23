import cv2
import numpy as np

MARKER_MM = {0: (-180, 120), 1: (180, 120), 2: (180, -120), 3: (-180, -120)}   # 마커 번호: 자로 잰 위치

def find_table(image):
    """마커 네 개를 찾아 픽셀 → 작업대 mm 변환 행렬을 돌려준다."""
    dictionary = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_4X4_50)
    corners, ids, _ = cv2.aruco.ArucoDetector(dictionary).detectMarkers(image)
    found = {int(i): c.reshape(4, 2).mean(axis=0) for i, c in zip(np.ravel(ids), corners)}
    missing = set(MARKER_MM) - set(found)
    if missing:
        raise RuntimeError(f"마커 {sorted(missing)}번이 안 보인다")
    pixels = np.float32([found[i] for i in MARKER_MM])
    return cv2.getPerspectiveTransform(pixels, np.float32(list(MARKER_MM.values()))), found
