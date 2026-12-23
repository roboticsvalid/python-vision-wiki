import cv2
import numpy as np

# np.zeros(모양, dtype): 모든 칸이 0인 배열을 만들어 돌려준다
binary = np.zeros((240, 400), dtype=np.uint8)
# cv2.circle(사진, 중심(x, y), 반지름, 색, 두께): 원을 그린다. 두께 -1은 속을 채운다
cv2.circle(binary, (60, 120), 40, 255, -1)                 # 기준 원: 실제 지름 20mm
# cv2.rectangle(사진, 왼쪽위(x, y), 오른쪽아래(x, y), 색, 두께): 사각형을 그린다. 두께 -1은 속을 채운다
cv2.rectangle(binary, (150, 90), (370, 150), 255, -1)      # 측정할 부품

# cv2.findContours(흑백 사진, 찾는 방식, 저장 방식): (윤곽선 목록, 계층 정보)를 돌려준다
cs = cv2.findContours(binary, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)[0]
# cv2.boundingRect(윤곽선): 감싸는 반듯한 사각형 (x, y, 너비, 높이)를 돌려준다
cs = sorted(cs, key=lambda c: cv2.boundingRect(c)[0])
# cv2.minEnclosingCircle(윤곽선): 감싸는 가장 작은 원 ((중심x, 중심y), 반지름)을 돌려준다
ref_px = cv2.minEnclosingCircle(cs[0])[1] * 2
mm_per_px = 20.0 / ref_px
# cv2.minAreaRect(윤곽선): 기울어진 최소 사각형 ((중심x, 중심y), (너비, 높이), 각도)를 돌려준다
L, S = sorted(cv2.minAreaRect(cs[1])[1], reverse=True)
print(f"기준 지름 {ref_px:.1f}px -> 1px = {mm_per_px:.4f}mm")
print(f"부품 {L * mm_per_px:.1f} x {S * mm_per_px:.1f} mm")
# 기준 지름 80.0px -> 1px = 0.2500mm
# 부품 55.0 x 15.0 mm
