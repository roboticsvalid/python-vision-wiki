import cv2
import numpy as np

def long_axis_angle(binary):
    # cv2.findContours(흑백 사진, 찾는 방식, 저장 방식): (윤곽선 목록, 계층 정보)를 돌려준다
    c = max(cv2.findContours(binary, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)[0], key=cv2.contourArea)
    # cv2.boxPoints(기울어진 사각형): 그 사각형의 네 꼭짓점을 돌려준다
    # cv2.minAreaRect(윤곽선): 기울어진 최소 사각형 ((중심x, 중심y), (너비, 높이), 각도)를 돌려준다
    p = cv2.boxPoints(cv2.minAreaRect(c))
    e1, e2 = p[1] - p[0], p[2] - p[1]
    v = e1 if np.linalg.norm(e1) >= np.linalg.norm(e2) else e2
    # np.degrees(라디안): 각도를 도(°) 단위로 바꿔 돌려준다
    return (np.degrees(np.arctan2(v[1], v[0])) + 90) % 180 - 90   # 시계 방향이 +

# np.zeros(모양, dtype): 모든 칸이 0인 배열을 만들어 돌려준다
img = np.zeros((300, 300), dtype=np.uint8)
# cv2.fillPoly(사진, [점들], 색): 다각형 안을 색으로 채운다
cv2.fillPoly(img, [cv2.boxPoints(((150, 150), (180, 60), 25)).astype(np.int32)], 255)

before = long_axis_angle(img)
# cv2.getRotationMatrix2D(중심, 각도, 배율): 회전용 2x3 행렬을 돌려준다
M = cv2.getRotationMatrix2D((150, 150), before, 1.0)          # 반시계 +이므로 그대로 넣으면 되돌아감
# cv2.warpAffine(사진, 2x3 변환 행렬, (너비, 높이)): 옮기기·돌리기·크기 바꾸기를 적용한 사진을 돌려준다
fixed = cv2.warpAffine(img, M, (300, 300), flags=cv2.INTER_NEAREST)
print(f"보정 전 {before:.1f}도 -> 보정 후 {long_axis_angle(fixed):.1f}도")
# 보정 전 25.0도 -> 보정 후 0.0도
