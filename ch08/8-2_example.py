import cv2
import numpy as np

# np.full(모양, 값, dtype): 모든 칸이 같은 값인 배열을 만들어 돌려준다
gray = np.full((200, 200), 40, dtype=np.uint8)                   # 어두운 패널
# cv2.circle(사진, 중심(x, y), 반지름, 색, 두께): 원을 그린다. 두께 -1은 속을 채운다
cv2.circle(gray, (100, 100), 60, 200, -1)                        # 켜진 램프
cv2.circle(gray, (80, 80), 10, 255, -1)                          # 천장 조명 반사점

rect = gray[40:160, 40:160].mean()
# np.zeros_like(배열): 같은 모양·자료형의 0 배열을 돌려준다
m = np.zeros_like(gray)
cv2.circle(m, (100, 100), 55, 255, -1)
# cv2.mean(사진, mask=마스크): 채널별 평균을 돌려준다
circle = cv2.mean(gray, mask=m)[0]
glare = np.zeros_like(gray)
cv2.circle(glare, (80, 80), 14, 255, -1)
# cv2.bitwise_and(a, b, mask=마스크): 두 사진이 모두 켜진 곳만 남긴 사진을 돌려준다
# cv2.bitwise_not(사진): 흑백을 뒤집은 사진을 돌려준다
clean = cv2.mean(gray, mask=cv2.bitwise_and(m, cv2.bitwise_not(glare)))[0]
print(f"사각형 ROI {rect:.1f} | 원형 마스크 {circle:.1f} | 반사 뺀 원형 {clean:.1f} (램프 실제 밝기 200)")
# 사각형 ROI 166.6 | 원형 마스크 201.8 | 반사 뺀 원형 200.0 (램프 실제 밝기 200)
