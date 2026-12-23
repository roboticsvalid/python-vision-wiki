import cv2
import numpy as np

def order_corners(pts):
    pts = pts.reshape(4, 2).astype(np.float32)
    # np.diff(배열): 이웃한 값끼리의 차이를 돌려준다
    s, d = pts.sum(axis=1), np.diff(pts, axis=1).ravel()           # x+y, y-x
    return np.float32([pts[s.argmin()], pts[d.argmin()], pts[s.argmax()], pts[d.argmax()]])

# np.full(모양, 값, dtype): 모든 칸이 같은 값인 배열을 만들어 돌려준다
img = np.full((300, 400), 40, dtype=np.uint8)
# cv2.boxPoints(기울어진 사각형): 그 사각형의 네 꼭짓점을 돌려준다
card = cv2.boxPoints(((200, 150), (220, 140), 20)).astype(np.int32)    # 220x140 카드, 20도
# cv2.fillPoly(사진, [점들], 색): 다각형 안을 색으로 채운다
cv2.fillPoly(img, [card], 220)

# cv2.threshold(흑백 사진, 기준값, 최댓값, 방식): (실제 기준값, 0·255로 나눈 사진)을 돌려준다
_, b = cv2.threshold(img, 128, 255, cv2.THRESH_BINARY)
# cv2.findContours(흑백 사진, 찾는 방식, 저장 방식): (윤곽선 목록, 계층 정보)를 돌려준다
c = max(cv2.findContours(b, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)[0], key=cv2.contourArea)
# cv2.approxPolyDP(윤곽선, 허용 오차, 닫힘 여부): 꼭짓점 수를 줄인 다각형을 돌려준다
# cv2.arcLength(윤곽선, 닫힘 여부): 윤곽선 둘레 길이(픽셀)를 돌려준다
quad = cv2.approxPolyDP(c, 0.02 * cv2.arcLength(c, True), True)
print("꼭짓점 수:", len(quad))
src = order_corners(quad)
# cv2.getPerspectiveTransform(원래 네 점, 옮길 네 점): 원근 변환 3x3 행렬을 돌려준다
M = cv2.getPerspectiveTransform(src, np.float32([[0, 0], [219, 0], [219, 139], [0, 139]]))
# cv2.warpPerspective(사진, 3x3 행렬, (너비, 높이)): 원근 변환을 적용한 사진을 돌려준다
flat = cv2.warpPerspective(img, M, (220, 140))
print("편 사진 크기:", flat.shape, " 평균 밝기:", round(float(flat.mean())))
# 꼭짓점 수: 4
# 편 사진 크기: (140, 220)  평균 밝기: 219
