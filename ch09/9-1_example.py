import cv2
import numpy as np

# np.full(모양, 값, dtype): 모든 칸이 같은 값인 배열을 만들어 돌려준다
gray = np.full((200, 300), 220, dtype=np.uint8)          # 흰 트레이
for cx in [60, 150, 240]:
    # cv2.circle(사진, 중심(x, y), 반지름, 색, 두께): 원을 그린다. 두께 -1은 속을 채운다
    cv2.circle(gray, (cx, 100), 30, 70, -1)              # 어두운 쿠키 3개

# cv2.threshold(흑백 사진, 기준값, 최댓값, 방식): (실제 기준값, 0·255로 나눈 사진)을 돌려준다
_, b1 = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
_, b2 = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
# cv2.findContours(흑백 사진, 찾는 방식, 저장 방식): (윤곽선 목록, 계층 정보)를 돌려준다
c1, _ = cv2.findContours(b1, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
c2, _ = cv2.findContours(b2, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
print("반전 안 함:", len(c1), "개 / 반전함:", len(c2), "개")
# 반전 안 함: 1 개 / 반전함: 3 개
