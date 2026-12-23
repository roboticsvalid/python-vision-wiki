import cv2
import numpy as np

# np.array(목록): 파이썬 목록을 NumPy 배열로 바꿔 돌려준다
pixels = np.array([[200, 50]], dtype=np.uint8)                        # 밝은 픽셀 하나, 어두운 픽셀 하나
# cv2.threshold(흑백 사진, 기준값, 최댓값, 방식): (실제 기준값, 0·255로 나눈 사진)을 돌려준다
_, b = cv2.threshold(pixels, 128, 255, cv2.THRESH_BINARY)
_, inv = cv2.threshold(pixels, 128, 255, cv2.THRESH_BINARY_INV)
print("원래:", pixels.tolist(), " BINARY:", b.tolist(), " BINARY_INV:", inv.tolist())
# 원래: [[200, 50]]  BINARY: [[255, 0]]  BINARY_INV: [[0, 255]]
