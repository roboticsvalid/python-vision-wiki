import cv2
import numpy as np

# np.zeros(모양, dtype): 모든 칸이 0인 배열을 만들어 돌려준다
binary = np.zeros((160, 560), dtype=np.uint8)
# cv2.circle(사진, 중심(x, y), 반지름, 색, 두께): 원을 그린다. 두께 -1은 속을 채운다
cv2.circle(binary, (70, 80), 45, 255, -1)                        # 원
# cv2.rectangle(사진, 왼쪽위(x, y), 오른쪽아래(x, y), 색, 두께): 사각형을 그린다. 두께 -1은 속을 채운다
cv2.rectangle(binary, (160, 40), (240, 120), 255, -1)            # 정사각
cv2.rectangle(binary, (290, 60), (410, 100), 255, -1)            # 길쭉
cv2.circle(binary, (490, 80), 45, 255, -1)
cv2.circle(binary, (530, 50), 25, 0, -1)                         # 깨진 원

# cv2.findContours(흑백 사진, 찾는 방식, 저장 방식): (윤곽선 목록, 계층 정보)를 돌려준다
cs = sorted(cv2.findContours(binary, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)[0],
            # cv2.boundingRect(윤곽선): 감싸는 반듯한 사각형 (x, y, 너비, 높이)를 돌려준다
            key=lambda c: cv2.boundingRect(c)[0])
for c in cs:
    # cv2.contourArea(윤곽선): 윤곽선이 둘러싼 넓이(픽셀)를 돌려준다
    # cv2.arcLength(윤곽선, 닫힘 여부): 윤곽선 둘레 길이(픽셀)를 돌려준다
    area, peri = cv2.contourArea(c), cv2.arcLength(c, True)
    circ = 4 * np.pi * area / peri ** 2
    # cv2.minAreaRect(윤곽선): 기울어진 최소 사각형 ((중심x, 중심y), (너비, 높이), 각도)를 돌려준다
    w, h = cv2.minAreaRect(c)[1]
    ar = max(w, h) / min(w, h)
    # cv2.convexHull(점들): 점들을 감싸는 볼록한 껍질을 돌려준다
    solid = area / cv2.contourArea(cv2.convexHull(c))
    kind = "깨짐" if solid < 0.95 else "길쭉" if ar > 2 else "원" if circ > 0.85 else "사각"
    print(f"원형도 {circ:.2f}  가로세로비 {ar:.2f}  꽉참 {solid:.2f} -> {kind}")
# 원형도 0.89  가로세로비 1.00  꽉참 0.99 -> 원
# 원형도 0.79  가로세로비 1.00  꽉참 1.00 -> 사각
# 원형도 0.59  가로세로비 3.00  꽉참 1.00 -> 길쭉
# 원형도 0.75  가로세로비 1.08  꽉참 0.92 -> 깨짐
