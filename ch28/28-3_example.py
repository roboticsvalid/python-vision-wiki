def iou(a, b):                               # 박스 (cx, cy, w, h) 두 개의 IoU
    ax1, ay1, ax2, ay2 = a[0] - a[2] / 2, a[1] - a[3] / 2, a[0] + a[2] / 2, a[1] + a[3] / 2
    bx1, by1, bx2, by2 = b[0] - b[2] / 2, b[1] - b[3] / 2, b[0] + b[2] / 2, b[1] + b[3] / 2
    inter = max(0.0, min(ax2, bx2) - max(ax1, bx1)) * max(0.0, min(ay2, by2) - max(ay1, by1))
    return inter / (a[2] * a[3] + b[2] * b[3] - inter)

NAMES = {0: "bolt", 1: "nut"}
labels = {                                   # 사진: [(종류, 박스)]  사람이 붙인 정답
    "a.jpg": [(0, (0.3, 0.3, 0.1, 0.1)), (1, (0.7, 0.7, 0.1, 0.1))],
    "b.jpg": [(0, (0.5, 0.5, 0.1, 0.1))],
    "c.jpg": [(0, (0.2, 0.6, 0.1, 0.1)), (0, (0.8, 0.2, 0.1, 0.1))],
}
preds = {                                    # 사진: [(종류, 박스, 신뢰도)]  모델 예측
    "a.jpg": [(0, (0.3, 0.31, 0.1, 0.1), 0.95), (1, (0.7, 0.7, 0.1, 0.1), 0.91), (1, (0.5, 0.2, 0.1, 0.1), 0.88)],
    "b.jpg": [(1, (0.5, 0.5, 0.1, 0.11), 0.93)],
    "c.jpg": [(0, (0.2, 0.6, 0.1, 0.1), 0.90)],
}

suspects = []
for img in labels:
    for pc, pbox, conf in preds[img]:                            # 예측 하나씩
        if conf < 0.8:
            continue                                             # 확신하는 예측만 본다
        best = max(labels[img], key=lambda l: iou(pbox, l[1]))   # 이 예측과 가장 많이 겹치는 라벨
        v = iou(pbox, best[1])
        if v < 0.3:                                              # 겹치는 라벨이 없다
            suspects.append((img, "라벨 누락 의심", f"{NAMES[pc]} {conf:.2f}, 위치 {pbox[:2]}"))
        elif best[0] != pc:                                      # 겹치는데 종류가 다르다
            suspects.append((img, "종류 오류 의심", f"라벨 {NAMES[best[0]]}, 예측 {NAMES[pc]} {conf:.2f}"))
    for lc, lbox in labels[img]:                                 # 라벨 하나씩
        if all(iou(lbox, p[1]) < 0.3 for p in preds[img]):       # 근처에 예측이 하나도 없다
            suspects.append((img, "잘못된 라벨 의심", f"라벨 {NAMES[lc]}, 위치 {lbox[:2]} 근처에 예측 없음"))

for s in suspects:
    print(f"{s[0]}  {s[1]:9s}  {s[2]}")
# a.jpg  라벨 누락 의심   nut 0.88, 위치 (0.5, 0.2)
# b.jpg  종류 오류 의심   라벨 bolt, 예측 nut 0.93
# c.jpg  잘못된 라벨 의심  라벨 bolt, 위치 (0.8, 0.2) 근처에 예측 없음
