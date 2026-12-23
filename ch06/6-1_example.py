import cv2
import numpy as np

# np.zeros(모양, dtype): 모든 칸이 0인 배열을 만들어 돌려준다
b = np.zeros((100, 200), dtype=np.uint8)
# cv2.circle(사진, 중심(x, y), 반지름, 색, 두께): 원을 그린다. 두께 -1은 속을 채운다
cv2.circle(b, (70, 50), 30, 255, -1)
cv2.circle(b, (128, 50), 30, 255, -1)                 # 살짝 겹쳐 닿은 두 알약

# cv2.getStructuringElement(모양, (가로, 세로)): 모폴로지에 쓸 커널(도장 모양)을 돌려준다
k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
for n in [0, 2, 4]:
    # cv2.erode(사진, 커널): 흰 영역을 깎아 낸 사진을 돌려준다(침식)
    e = b if n == 0 else cv2.erode(b, k, iterations=n)
    # cv2.connectedComponents(흑백 사진): (덩어리 수, 덩어리 번호 사진)을 돌려준다(배경도 1개로 센다)
    blobs = cv2.connectedComponents(e)[0] - 1
    # cv2.countNonZero(흑백 사진): 0이 아닌 픽셀 수를 돌려준다
    print(f"침식 {n}번: 덩어리 {blobs}개, 넓이 {cv2.countNonZero(e)}")
# 침식 0번: 덩어리 1개, 넓이 5625
# 침식 2번: 덩어리 1개, 넓이 4255
# 침식 4번: 덩어리 2개, 넓이 2992
