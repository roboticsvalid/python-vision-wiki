import cv2
import numpy as np

def long_axis_angle(rect):
    """긴 변의 각도(도). 오른쪽 수평이 0, 시계 방향이 +, 범위 -90~90."""
    # cv2.boxPoints(기울어진 사각형): 그 사각형의 네 꼭짓점을 돌려준다
    p = cv2.boxPoints(rect)
    e1, e2 = p[1] - p[0], p[2] - p[1]
    v = e1 if np.linalg.norm(e1) >= np.linalg.norm(e2) else e2
    # np.degrees(라디안): 각도를 도(°) 단위로 바꿔 돌려준다
    a = np.degrees(np.arctan2(v[1], v[0]))
    return (a + 90) % 180 - 90

# np.zeros(모양, dtype): 모든 칸이 0인 배열을 만들어 돌려준다
binary = np.zeros((300, 300), dtype=np.uint8)
box = cv2.boxPoints(((150, 150), (160, 50), 30)).astype(np.int32)   # 160x50 부품, 30도
# cv2.fillPoly(사진, [점들], 색): 다각형 안을 색으로 채운다
cv2.fillPoly(binary, [box], 255)

# cv2.findContours(흑백 사진, 찾는 방식, 저장 방식): (윤곽선 목록, 계층 정보)를 돌려준다
c = cv2.findContours(binary, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)[0][0]
# cv2.boundingRect(윤곽선): 감싸는 반듯한 사각형 (x, y, 너비, 높이)를 돌려준다
x, y, w, h = cv2.boundingRect(c)
# cv2.minAreaRect(윤곽선): 기울어진 최소 사각형 ((중심x, 중심y), (너비, 높이), 각도)를 돌려준다
rect = cv2.minAreaRect(c)
L, S = max(rect[1]), min(rect[1])
print("boundingRect:", w, "x", h)
print(f"minAreaRect: {L:.0f} x {S:.0f}, 긴 축 각도 {long_axis_angle(rect):.0f}도")
# boundingRect: 164 x 124
# minAreaRect: 160 x 51, 긴 축 각도 30도
