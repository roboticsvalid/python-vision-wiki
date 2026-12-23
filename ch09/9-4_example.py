import cv2
import numpy as np

# np.zeros(모양, dtype): 모든 칸이 0인 배열을 만들어 돌려준다
binary = np.zeros((200, 400), dtype=np.uint8)
for cx, cy in [(60, 100), (150, 100), (190, 100), (285, 80), (325, 85), (305, 125)]:
    # cv2.circle(사진, 중심(x, y), 반지름, 색, 두께): 원을 그린다. 두께 -1은 속을 채운다
    cv2.circle(binary, (cx, cy), 25, 255, -1)          # 1개 / 2개 붙음 / 3개 붙음

# cv2.findContours(흑백 사진, 찾는 방식, 저장 방식): (윤곽선 목록, 계층 정보)를 돌려준다
contours, _ = cv2.findContours(binary, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
one = np.pi * 25 ** 2                                  # 한 개 면적(정상품에서 미리 측정)
# cv2.contourArea(윤곽선): 윤곽선이 둘러싼 넓이(픽셀)를 돌려준다
by_area = sum(max(1, round(cv2.contourArea(c) / one)) for c in contours)

# cv2.distanceTransform(흑백 사진, 거리 종류, 마스크 크기): 흰 픽셀마다 가장 가까운 검은 픽셀까지 거리를 적은 사진을 돌려준다
dist = cv2.distanceTransform(binary, cv2.DIST_L2, 5)
# cv2.threshold(흑백 사진, 기준값, 최댓값, 방식): (실제 기준값, 0·255로 나눈 사진)을 돌려준다
_, core = cv2.threshold(dist, 0.7 * dist.max(), 255, cv2.THRESH_BINARY)
# cv2.connectedComponents(흑백 사진): (덩어리 수, 덩어리 번호 사진)을 돌려준다(배경도 1개로 센다)
by_dist = cv2.connectedComponents(core.astype(np.uint8))[0] - 1
print("윤곽선:", len(contours), " 면적 추정:", by_area, " 거리 변환:", by_dist, " (실제 6)")
# 윤곽선: 3  면적 추정: 6  거리 변환: 6  (실제 6)
