import cv2
import numpy as np

def align(test, good):
    """test를 돌리고 옮겨 good에 겹친 사진과 돌아간 각도를 돌려준다."""
    orb = cv2.ORB_create(4000)
    kp1, des1 = orb.detectAndCompute(test, None)
    kp2, des2 = orb.detectAndCompute(good, None)
    pairs = cv2.BFMatcher(cv2.NORM_HAMMING).knnMatch(des1, des2, k=2)
    match = [a for a, b in pairs if a.distance < 0.7 * b.distance]
    src = np.float32([kp1[m.queryIdx].pt for m in match])
    dst = np.float32([kp2[m.trainIdx].pt for m in match])
    M, _ = cv2.estimateAffinePartial2D(src, dst, ransacReprojThreshold=2.0)
    angle = np.degrees(np.arctan2(M[1, 0], M[0, 0]))
    return cv2.warpAffine(test, M, (good.shape[1], good.shape[0]), borderMode=cv2.BORDER_REPLICATE), angle

if __name__ == "__main__":
    good = cv2.imread("samples/board_ok.png")
    test = cv2.imread("samples/board_ng.png")
    moved, angle = align(test, good)
    print(f"{angle:.2f}도 돌려서 맞췄다")
    diff = cv2.absdiff(good, moved).max(axis=2)
    board = diff[100:860, 120:1160]                       # 책상을 빼고 기판 안쪽만 본다
    print(f"차이가 40을 넘는 픽셀: {(board > 40).mean():.1%}")
# 2.58도 돌려서 맞췄다
# 차이가 40을 넘는 픽셀: 1.2%
