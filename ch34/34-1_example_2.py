import cv2
import numpy as np

def find_all(image, part, min_score=0.8):
    """견본과 닮은 곳을 모두 찾아 [(x, y, 점수), ...]를 돌려준다."""
    h, w = part.shape[:2]
    score = cv2.matchTemplate(image, part, cv2.TM_CCOEFF_NORMED)
    ys, xs = np.where(score > min_score)
    boxes = [[int(x), int(y), w, h] for x, y in zip(xs, ys)]
    points = [float(score[y, x]) for x, y in zip(xs, ys)]
    keep = cv2.dnn.NMSBoxes(boxes, points, min_score, 0.3)      # 30% 넘게 겹치면 하나만 남긴다
    return [(boxes[i][0], boxes[i][1], points[i]) for i in keep]

board = cv2.imread("samples/board_ok.png")
part = cv2.imread("samples/resistor.png")
found = find_all(board, part)
for x, y, s in sorted(found, key=lambda f: (f[1] // 50, f[0])):
    print(f"({x}, {y})  점수 {s:.2f}")
print("저항", len(found), "개")
# (554, 590)  점수 1.00
# (654, 590)  점수 0.97
# (754, 590)  점수 0.99
# (554, 697)  점수 0.97
# (654, 697)  점수 0.96
# (754, 697)  점수 0.98
# 저항 6 개
