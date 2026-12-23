import cv2
import numpy as np

# np.zeros(모양, dtype): 모든 칸이 0인 배열을 만들어 돌려준다
mask = np.zeros((200, 200), dtype=np.uint8)
# cv2.circle(사진, 중심(x, y), 반지름, 색, 두께): 원을 그린다. 두께 -1은 속을 채운다
cv2.circle(mask, (100, 100), 60, 255, -1)                  # 0과 255만 있는 마스크

# cv2.resize(사진, (너비, 높이)): 크기를 바꾼 새 사진을 돌려준다
lin = cv2.resize(mask, (63, 63), interpolation=cv2.INTER_LINEAR)
near = cv2.resize(mask, (63, 63), interpolation=cv2.INTER_NEAREST)
# np.unique(배열): 겹치지 않는 값만 골라 정렬해 돌려준다
print("LINEAR 값 종류:", len(np.unique(lin)), "개 / NEAREST 값 종류:", len(np.unique(near)), "개")
print("원본 크기", mask.shape, "-> 줄인 크기", near.shape, " (resize는 (너비, 높이)로 줌)")
# LINEAR 값 종류: 24 개 / NEAREST 값 종류: 2 개
# 원본 크기 (200, 200) -> 줄인 크기 (63, 63)  (resize는 (너비, 높이)로 줌)
