import cv2
import numpy as np

gray = cv2.imread("samples/surface.png", cv2.IMREAD_GRAYSCALE)
for i, part in enumerate(np.hsplit(gray, 4), 1):         # 사진을 옆으로 네 등분한다
    hist = cv2.calcHist([part], [0], None, [256], [0, 256]).ravel()   # 밝기별 픽셀 수
    low, high = np.percentile(part, [5, 95])             # 어두운 쪽 5%, 밝은 쪽 5%를 뺀 범위
    print(f"{i}번째 토막: 가장 많은 밝기 {hist.argmax():3d}, 대부분 {low:.0f}~{high:.0f}")
# 1번째 토막: 가장 많은 밝기 221, 대부분 130~237
# 2번째 토막: 가장 많은 밝기 217, 대부분 126~232
# 3번째 토막: 가장 많은 밝기 141, 대부분 99~191
# 4번째 토막: 가장 많은 밝기  88, 대부분 68~129
