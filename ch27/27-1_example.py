import cv2
import numpy as np

# np.full(모양, 값, dtype): 모든 칸이 같은 값인 배열을 만들어 돌려준다
img = np.full((240, 320, 3), 60, np.uint8)                     # 어두운 회색 사진 (세로 240, 가로 320)
# cv2.rectangle(사진, 왼쪽위(x, y), 오른쪽아래(x, y), 색, 두께): 사각형을 그린다. 두께 -1은 속을 채운다
cv2.rectangle(img, (40, 60), (120, 140), (0, 0, 255), -1)      # 빨간 물체: x 40~120, y 60~140
box = [0, 80 / 320, 100 / 240, 80 / 320, 80 / 240]             # YOLO 라벨: 종류, 중심 x, 중심 y, 가로, 세로 (비율)

flipped = cv2.flip(img, 1)                                     # 1이면 좌우, 0이면 상하로 뒤집는다
c, cx, cy, w, h = box
new_box = [c, 1 - cx, cy, w, h]                                # 좌우로 뒤집으면 중심 x만 바뀐다

def red_center(image):                                         # 사진에서 빨간 픽셀의 평균 위치(비율)를 찾는다
    # np.where(조건, 참일 때 값, 거짓일 때 값): 칸마다 조건에 따라 값을 골라 돌려준다(값을 안 주면 조건이 참인 위치를 돌려준다)
    ys, xs = np.where((image[:, :, 2] > 200) & (image[:, :, 0] < 50))   # 빨강이 크고 파랑이 작은 픽셀
    return round(float(xs.mean()) / image.shape[1], 3), round(float(ys.mean()) / image.shape[0], 3)

print("원본 박스 중심:", [round(v, 3) for v in box[1:3]], " 실제 물체 중심:", red_center(img))
print("뒤집은 박스 중심:", [round(v, 3) for v in new_box[1:3]], " 실제 물체 중심:", red_center(flipped))
# 원본 박스 중심: [0.25, 0.417]  실제 물체 중심: (0.25, 0.417)
# 뒤집은 박스 중심: [0.75, 0.417]  실제 물체 중심: (0.747, 0.417)
