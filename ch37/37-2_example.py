import cv2
import numpy as np

class Tracker:
    """가운데가 가까운 것끼리 짝지어 번호를 이어 붙인다."""
    def __init__(self, max_dist=80, patience=5):
        self.max_dist, self.patience = max_dist, patience
        self.items, self.next_id = {}, 1                  # 번호: [가운데, 못 본 횟수]

    def update(self, centers):
        """이번 프레임의 가운데 목록을 받아 {번호: 가운데}를 돌려준다."""
        seen, left = {}, list(centers)
        for tid, (old, _) in list(self.items.items()):
            if left:
                d = [np.hypot(c[0] - old[0], c[1] - old[1]) for c in left]
                k = int(np.argmin(d))
                if d[k] < self.max_dist:
                    seen[tid] = left.pop(k)
        for c in left:                                    # 짝이 없는 것은 새 번호
            seen[self.next_id] = c
            self.next_id += 1
        for tid in list(self.items):                      # 못 본 것은 기다렸다 지운다
            if tid not in seen:
                self.items[tid][1] += 1
                if self.items[tid][1] > self.patience:
                    del self.items[tid]
        self.items.update({tid: [c, 0] for tid, c in seen.items()})
        return seen

def find_parts(frame, empty):
    """빈 벨트와 비교해 부품의 (윤곽선, 가운데) 목록을 돌려준다."""
    mask = (cv2.absdiff(frame, empty).max(axis=2) > 30).astype(np.uint8)
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((7, 7), np.uint8))     # 이음매를 지운다
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8))
    cs = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)[0]
    return [(c, cv2.minAreaRect(c)[0]) for c in cs if cv2.contourArea(c) > 1000]

if __name__ == "__main__":
    cap = cv2.VideoCapture("samples/conveyor.mp4")
    empty, tracker, paths = cap.read()[1], Tracker(), {}
    while True:
        ok, frame = cap.read()
        if not ok:
            break
        parts = find_parts(frame, empty)
        for tid, c in tracker.update([p[1] for p in parts]).items():
            paths.setdefault(tid, []).append(c)           # 번호마다 지나온 길
    for tid, p in paths.items():
        print(f"{tid}번: {len(p)}프레임 동안 보임, x {p[0][0]:.0f} -> {p[-1][0]:.0f}")
# 1번: 136프레임 동안 보임, x 25 -> 941
# 2번: 135프레임 동안 보임, x 12 -> 946
# 3번: 139프레임 동안 보임, x 10 -> 948
# 4번: 136프레임 동안 보임, x 25 -> 941
# 5번: 127프레임 동안 보임, x 16 -> 935
# 6번: 135프레임 동안 보임, x 12 -> 946
# 7번: 139프레임 동안 보임, x 10 -> 948
# 8번: 112프레임 동안 보임, x 26 -> 814
