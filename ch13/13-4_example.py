import cv2
import numpy as np

h, w = 200, 400
yy, xx = np.mgrid[0:h, 0:w]
light = 1.0 - 0.6 * (((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (h / 2)) ** 2) / 2  # 가운데 밝고 가장자리 어두움
bg = (200 * light).astype(np.uint8)                                   # 물체 없이 찍어 둔 배경
# np.full(모양, 값, dtype): 모든 칸이 같은 값인 배열을 만들어 돌려준다
scene = np.full((h, w), 200, np.float32)
for x in [80, 200, 330]:
    # cv2.circle(사진, 중심(x, y), 반지름, 색, 두께): 원을 그린다. 두께 -1은 속을 채운다
    cv2.circle(scene, (x, 100), 12, 150, -1)                          # 얼룩 3개 (배경보다 25% 어두움)
img = (scene * light).astype(np.uint8)

# cv2.threshold(흑백 사진, 기준값, 최댓값, 방식): (실제 기준값, 0·255로 나눈 사진)을 돌려준다
_, raw = cv2.threshold(img, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
# np.clip(배열, 최소, 최대): 범위를 벗어난 값을 최소·최대로 자른 배열을 돌려준다
# np.maximum(a, b): 칸마다 둘 중 큰 값을 골라 돌려준다
flat = np.clip(img.astype(np.float32) / np.maximum(bg, 1) * 200, 0, 255).astype(np.uint8)
_, fixed = cv2.threshold(flat, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
# cv2.findContours(흑백 사진, 찾는 방식, 저장 방식): (윤곽선 목록, 계층 정보)를 돌려준다
# cv2.contourArea(윤곽선): 윤곽선이 둘러싼 넓이(픽셀)를 돌려준다
count = lambda b: sum(1 for c in cv2.findContours(b, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)[0] if 100 < cv2.contourArea(c) < 2000)
print("보정 전 얼룩 수:", count(raw), " 보정 후:", count(fixed), " (정답 3)")
# 보정 전 얼룩 수: 0  보정 후: 3  (정답 3)
