def iou(a, b):                                        # 두 박스 (x1, y1, x2, y2)의 IoU
    x1, y1 = max(a[0], b[0]), max(a[1], b[1])         # 겹친 영역의 왼쪽 위
    x2, y2 = min(a[2], b[2]), min(a[3], b[3])         # 겹친 영역의 오른쪽 아래
    inter = max(0, x2 - x1) * max(0, y2 - y1)         # 겹친 넓이 (안 겹치면 0)
    return inter / ((a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - inter)   # 겹친 넓이 / 합친 넓이

for size in [200, 20]:                                # 큰 물체와 작은 물체
    truth = (100, 100, 100 + size, 100 + size)        # 정답 박스
    row = []
    for pad in [2, 5, 10]:                            # 사방으로 2, 5, 10픽셀 크게 그린 경우
        drawn = (truth[0] - pad, truth[1] - pad, truth[2] + pad, truth[3] + pad)
        row.append(f"{pad}px 크게: {iou(truth, drawn):.2f}")
    print(f"{size}x{size} 물체 -> " + ", ".join(row))
# 200x200 물체 -> 2px 크게: 0.96, 5px 크게: 0.91, 10px 크게: 0.83
# 20x20 물체 -> 2px 크게: 0.69, 5px 크게: 0.44, 10px 크게: 0.25
