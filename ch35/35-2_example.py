import cv2
import numpy as np

frame = cv2.imread("samples/agv.png")
yellow = cv2.inRange(cv2.cvtColor(frame, cv2.COLOR_BGR2HSV), (18, 90, 80), (35, 255, 255))
h, w = yellow.shape

def center_at(y):
    """y 근처 10줄에서 노란 선의 가운데 x를 돌려준다. 선이 안 보이면 None이다."""
    xs = np.where(yellow[y - 5:y + 5].any(axis=0))[0]
    return None if len(xs) < 5 else float(xs.mean())

near, far = center_at(h - 40), center_at(h - 330)         # 로봇 바로 앞, 조금 먼 앞
now, soon = near - w / 2, far - w / 2                     # +면 선이 화면 가운데보다 오른쪽에 있다
steer = 0.002 * now + 0.004 * soon                        # 먼 곳을 더 크게 보고 핸들을 정한다
print(f"지금 벗어난 정도 {now:+.0f}px, 곧 벗어날 정도 {soon:+.0f}px")
print(f"조향 {steer:+.2f} ({'오른쪽' if steer > 0 else '왼쪽'}으로 돌린다)")
# 지금 벗어난 정도 +22px, 곧 벗어날 정도 +170px
# 조향 +0.72 (오른쪽으로 돌린다)
