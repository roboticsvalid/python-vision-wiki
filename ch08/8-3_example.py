import cv2
import numpy as np

# np.full(모양, 값, dtype): 모든 칸이 같은 값인 배열을 만들어 돌려준다
img = np.full((240, 400, 3), (90, 90, 90), dtype=np.uint8)
# np.array(목록): 파이썬 목록을 NumPy 배열로 바꿔 돌려준다
belt = np.array([[60, 0], [340, 0], [380, 239], [20, 239]], dtype=np.int32)    # 사다리꼴 벨트
# cv2.fillPoly(사진, [점들], 색): 다각형 안을 색으로 채운다
cv2.fillPoly(img, [belt], (50, 50, 50))
for cx, cy in [(150, 60), (220, 140), (260, 200)]:
    # cv2.circle(사진, 중심(x, y), 반지름, 색, 두께): 원을 그린다. 두께 -1은 속을 채운다
    cv2.circle(img, (cx, cy), 15, (0, 140, 255), -1)                         # 벨트 위 주황 부품
# cv2.rectangle(사진, 왼쪽위(x, y), 오른쪽아래(x, y), 색, 두께): 사각형을 그린다. 두께 -1은 속을 채운다
cv2.rectangle(img, (5, 100), (28, 150), (0, 140, 255), -1)                    # 벨트 밖 주황 공구함

# cv2.inRange(사진, 아래값, 위값): 범위 안 픽셀은 255, 밖은 0인 마스크를 돌려준다
# cv2.cvtColor(사진, 변환 방식): 색 표현(BGR, 흑백, HSV 등)을 바꾼 새 사진을 돌려준다
orange = cv2.inRange(cv2.cvtColor(img, cv2.COLOR_BGR2HSV), (5, 150, 150), (20, 255, 255))
# np.zeros(모양, dtype): 모든 칸이 0인 배열을 만들어 돌려준다
area = np.zeros(img.shape[:2], dtype=np.uint8)
cv2.fillPoly(area, [belt], 255)
# cv2.bitwise_and(a, b, mask=마스크): 두 사진이 모두 켜진 곳만 남긴 사진을 돌려준다
inside = cv2.bitwise_and(orange, area)
# cv2.connectedComponents(흑백 사진): (덩어리 수, 덩어리 번호 사진)을 돌려준다(배경도 1개로 센다)
print("주황 덩어리 전체:", cv2.connectedComponents(orange)[0] - 1, " 벨트 안:", cv2.connectedComponents(inside)[0] - 1)
# 주황 덩어리 전체: 4  벨트 안: 3
