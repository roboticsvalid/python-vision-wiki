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

if __name__ == "__main__":
    H, found = find_table(cv2.imread("samples/robot_table.png"))
    for i, p in sorted(found.items()):
        print(f"마커 {i}번: 픽셀 ({p[0]:.0f}, {p[1]:.0f}) = 작업대 {MARKER_MM[i]} mm")
    center = cv2.perspectiveTransform(np.float32([[[640, 480]]]), H)[0, 0]
    print(f"사진 한가운데는 작업대의 ({center[0]:.0f}, {center[1]:.0f}) mm")
# 마커 0번: 픽셀 (333, 181) = 작업대 (-180, 120) mm
# 마커 1번: 픽셀 (1101, 340) = 작업대 (180, 120) mm
# 마커 2번: 픽셀 (1029, 860) = 작업대 (180, -120) mm
# 마커 3번: 픽셀 (126, 636) = 작업대 (-180, -120) mm
# 사진 한가운데는 작업대의 (0, 0) mm
