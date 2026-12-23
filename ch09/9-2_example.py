import cv2
import numpy as np

# np.random.default_rng(씨앗): 난수 생성기를 돌려준다. 씨앗이 같으면 매번 같은 난수가 나온다
rng = np.random.default_rng(3)
# np.zeros(모양, dtype): 모든 칸이 0인 배열을 만들어 돌려준다
binary = np.zeros((200, 400), dtype=np.uint8)
for cx, r in [(320, 22), (60, 20), (190, 24), (120, 21)]:            # 순서 섞인 알약 4개
    # cv2.circle(사진, 중심(x, y), 반지름, 색, 두께): 원을 그린다. 두께 -1은 속을 채운다
    cv2.circle(binary, (cx, 100), r, 255, -1)
for x, y in rng.integers(5, 195, (12, 2)) * [2, 1]:                  # 먼지 12개
    cv2.circle(binary, (int(x), int(y)), 2, 255, -1)

# cv2.findContours(흑백 사진, 찾는 방식, 저장 방식): (윤곽선 목록, 계층 정보)를 돌려준다
contours, _ = cv2.findContours(binary, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
# cv2.contourArea(윤곽선): 윤곽선이 둘러싼 넓이(픽셀)를 돌려준다
good = [c for c in contours if 800 <= cv2.contourArea(c) <= 3000]
# cv2.boundingRect(윤곽선): 감싸는 반듯한 사각형 (x, y, 너비, 높이)를 돌려준다
good.sort(key=lambda c: cv2.boundingRect(c)[0])                      # x 기준 정렬
print("전체 윤곽선(먼지 포함):", len(contours), " 면적 필터 후:", len(good))
for i, c in enumerate(good, 1):
    x, y, w, h = cv2.boundingRect(c)
    print(f"{i}번  x={x:3d}  면적={cv2.contourArea(c):6.0f}")
# 전체 윤곽선(먼지 포함): 13  면적 필터 후: 4
# 1번  x= 40  면적=  1200
# 2번  x= 99  면적=  1318
# 3번  x=166  면적=  1730
# 4번  x=298  면적=  1454
