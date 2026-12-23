import cv2
import numpy as np

# np.zeros(모양, dtype): 모든 칸이 0인 배열을 만들어 돌려준다
binary = np.zeros((200, 200), dtype=np.uint8)
# cv2.rectangle(사진, 왼쪽위(x, y), 오른쪽아래(x, y), 색, 두께): 사각형을 그린다. 두께 -1은 속을 채운다
cv2.rectangle(binary, (40, 40), (90, 160), 255, -1)       # L자 세로
cv2.rectangle(binary, (40, 110), (160, 160), 255, -1)     # L자 가로

# cv2.findContours(흑백 사진, 찾는 방식, 저장 방식): (윤곽선 목록, 계층 정보)를 돌려준다
c = cv2.findContours(binary, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)[0][0]
# cv2.boundingRect(윤곽선): 감싸는 반듯한 사각형 (x, y, 너비, 높이)를 돌려준다
x, y, w, h = cv2.boundingRect(c)
# cv2.moments(윤곽선 또는 사진): 넓이·무게중심 계산용 값 묶음(m00, m10, m01 등)을 돌려준다
M = cv2.moments(c)
print("사각형 중심:", (x + w // 2, y + h // 2))
cx, cy = M["m10"] / M["m00"], M["m01"] / M["m00"]
print(f"무게중심: ({cx:.1f}, {cy:.1f})")
print("각 점이 물체 위인가:", binary[y + h // 2, x + w // 2] > 0, binary[int(cy), int(cx)] > 0)
# 사각형 중심: (100, 100)
# 무게중심: (87.1, 112.9)
# 각 점이 물체 위인가: False True
