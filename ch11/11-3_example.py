import cv2
import numpy as np

# 위에서 본 4x2 트레이(칸 100x100)를 만들고, 비스듬히 본 사진으로 바꿔 둔다
# np.full(모양, 값, dtype): 모든 칸이 같은 값인 배열을 만들어 돌려준다
top = np.full((200, 400), 60, dtype=np.uint8)
for r in range(2):
    for c in range(4):
        # cv2.circle(사진, 중심(x, y), 반지름, 색, 두께): 원을 그린다. 두께 -1은 속을 채운다
        cv2.circle(top, (c * 100 + 50, r * 100 + 50), 30, 230, -1)
rect = np.float32([[0, 0], [399, 0], [399, 199], [0, 199]])
view_pts = np.float32([[120, 30], [300, 30], [400, 230], [20, 230]])            # 사진 속 꼭짓점
# cv2.warpPerspective(사진, 3x3 행렬, (너비, 높이)): 원근 변환을 적용한 사진을 돌려준다
# cv2.getPerspectiveTransform(원래 네 점, 옮길 네 점): 원근 변환 3x3 행렬을 돌려준다
seen = cv2.warpPerspective(top, cv2.getPerspectiveTransform(rect, view_pts), (420, 260))

def row_widths(gray):
    # cv2.threshold(흑백 사진, 기준값, 최댓값, 방식): (실제 기준값, 0·255로 나눈 사진)을 돌려준다
    _, b = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY)
    # cv2.boundingRect(윤곽선): 감싸는 반듯한 사각형 (x, y, 너비, 높이)를 돌려준다
    # cv2.findContours(흑백 사진, 찾는 방식, 저장 방식): (윤곽선 목록, 계층 정보)를 돌려준다
    boxes = sorted(cv2.boundingRect(c) for c in cv2.findContours(b, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)[0])
    # np.median(배열): 가운데 값(중앙값)을 돌려준다
    mid = np.median([y for x, y, w, h in boxes])
    return [w for x, y, w, h in boxes if y < mid], [w for x, y, w, h in boxes if y >= mid]

flat = cv2.warpPerspective(seen, cv2.getPerspectiveTransform(view_pts, rect), (400, 200))
print("비스듬한 사진 (먼 줄, 가까운 줄) 폭:", row_widths(seen))
print("편 사진 (먼 줄, 가까운 줄) 폭:", row_widths(flat))
# 비스듬한 사진 (먼 줄, 가까운 줄) 폭: ([34, 31, 32, 35], [55, 46, 46, 55])
# 편 사진 (먼 줄, 가까운 줄) 폭: ([59, 59, 59, 59], [61, 61, 61, 61])
