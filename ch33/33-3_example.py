import cv2
import numpy as np

gray = cv2.imread("samples/surface.png", cv2.IMREAD_GRAYSCALE)
light = cv2.GaussianBlur(gray, (0, 0), 40)                    # 흠집은 사라지고 조명만 남을 만큼 흐린다
flat = cv2.divide(gray, light, scale=160)                     # 바탕이 어디나 160 근처가 된다
print("왼쪽·오른쪽 바탕:", round(gray[:, :300].mean()), round(gray[:, 900:].mean()),
      "->", round(flat[:, :300].mean()), round(flat[:, 900:].mean()))

kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (25, 25))   # 흠집 폭보다 큰 구조 요소
dark = cv2.morphologyEx(cv2.GaussianBlur(flat, (5, 5), 0), cv2.MORPH_BLACKHAT, kernel)
binary = (dark > 30).astype(np.uint8) * 255
print("후보 덩어리:", cv2.connectedComponents(binary)[0] - 1, "개")
# 왼쪽·오른쪽 바탕: 196 97 -> 160 159
# 후보 덩어리: 11 개
