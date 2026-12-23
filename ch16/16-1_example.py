import cv2
import numpy as np

def preprocess(frame):
    # cv2.GaussianBlur(사진, (커널 가로, 세로), 0): 가운데에 무게를 더 둔 평균으로 흐리게 한 사진을 돌려준다
    # cv2.cvtColor(사진, 변환 방식): 색 표현(BGR, 흑백, HSV 등)을 바꾼 새 사진을 돌려준다
    gray = cv2.GaussianBlur(cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY), (5, 5), 0)
    # cv2.threshold(흑백 사진, 기준값, 최댓값, 방식): (실제 기준값, 0·255로 나눈 사진)을 돌려준다
    return cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)[1]

def detect(binary, min_area=300):
    # cv2.findContours(흑백 사진, 찾는 방식, 저장 방식): (윤곽선 목록, 계층 정보)를 돌려준다
    cs = cv2.findContours(binary, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)[0]
    # cv2.contourArea(윤곽선): 윤곽선이 둘러싼 넓이(픽셀)를 돌려준다
    # cv2.boundingRect(윤곽선): 감싸는 반듯한 사각형 (x, y, 너비, 높이)를 돌려준다
    return sorted([c for c in cs if cv2.contourArea(c) >= min_area], key=lambda c: cv2.boundingRect(c)[0])

def measure(c):
    # cv2.minEnclosingCircle(윤곽선): 감싸는 가장 작은 원 ((중심x, 중심y), 반지름)을 돌려준다
    (cx, cy), r = cv2.minEnclosingCircle(c)
    return {"x": round(cx), "diameter": round(2 * r)}

# np.full(모양, 값, dtype): 모든 칸이 같은 값인 배열을 만들어 돌려준다
frame = np.full((200, 500, 3), 230, np.uint8)
for x, r in [(70, 30), (190, 30), (310, 22), (430, 30)]:                  # 세 번째가 작음
    # cv2.circle(사진, 중심(x, y), 반지름, 색, 두께): 원을 그린다. 두께 -1은 속을 채운다
    cv2.circle(frame, (x, 100), r, (40, 40, 40), -1)
binary = preprocess(frame)
objs = detect(binary)
print("검출 개수:", len(objs))
for m in map(measure, objs):
    print(m)
# 검출 개수: 4
# {'x': 70, 'diameter': 60}
# {'x': 190, 'diameter': 60}
# {'x': 310, 'diameter': 44}
# {'x': 430, 'diameter': 60}
