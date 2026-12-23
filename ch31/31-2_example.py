import numpy as np

def iou(a, b):                                       # 두 박스의 IoU (20장)
    iw = max(0, min(a[2], b[2]) - max(a[0], b[0]))   # 겹친 가로
    ih = max(0, min(a[3], b[3]) - max(a[1], b[1]))   # 겹친 세로
    inter = iw * ih
    return inter / ((a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - inter)

gts = [(0, (10, 10, 60, 60)), (0, (100, 20, 150, 70)), (1, (30, 120, 80, 170)), (1, (200, 200, 240, 240))]   # 정답: (종류, 박스)
preds = [(0, (12, 12, 62, 61), 0.95), (0, (14, 10, 63, 58), 0.80), (1, (32, 118, 83, 168), 0.75),
         (0, (101, 40, 150, 95), 0.60), (1, (300, 10, 340, 50), 0.40)]   # 예측: (종류, 박스, 신뢰도)

def match(gts, preds, thr=0.5):
    used, result = set(), []                         # used: 이미 짝이 있는 정답 번호
    for c, box, conf in sorted(preds, key=lambda p: -p[2]):   # 1. 신뢰도 높은 순서로
        cands = [(iou(box, g), j) for j, (gc, g) in enumerate(gts) if gc == c and j not in used]   # 2. 같은 종류, 짝 없는 정답
        best = max(cands, default=(0.0, None))       # IoU가 가장 큰 정답 (없으면 0)
        if best[0] >= thr:                           # 3. 0.5 이상이면 TP
            used.add(best[1])
            result.append(("TP", c, conf, round(best[0], 2)))
        else:
            result.append(("FP", c, conf, round(best[0], 2)))
    missed = [j for j in range(len(gts)) if j not in used]   # 4. 짝 없는 정답 = FN
    return result, missed

result, missed = match(gts, preds)
for kind, c, conf, v in result:
    print(f"예측(종류 {c}, 신뢰도 {conf:.2f}): {kind}, 짝이 없는 정답과의 가장 큰 IoU {v}")
print("놓친 정답(FN):", [gts[j] for j in missed])
tp = sum(r[0] == "TP" for r in result)
print(f"TP {tp}, FP {len(result) - tp}, FN {len(missed)} -> 정밀도 {tp / len(result):.2f}, 재현율 {tp / len(gts):.2f}")
# 예측(종류 0, 신뢰도 0.95): TP, 짝이 없는 정답과의 가장 큰 IoU 0.87
# 예측(종류 0, 신뢰도 0.80): FP, 짝이 없는 정답과의 가장 큰 IoU 0.0
# 예측(종류 1, 신뢰도 0.75): TP, 짝이 없는 정답과의 가장 큰 IoU 0.84
# 예측(종류 0, 신뢰도 0.60): FP, 짝이 없는 정답과의 가장 큰 IoU 0.39
# 예측(종류 1, 신뢰도 0.40): FP, 짝이 없는 정답과의 가장 큰 IoU 0.0
# 놓친 정답(FN): [(0, (100, 20, 150, 70)), (1, (200, 200, 240, 240))]
# TP 2, FP 3, FN 2 -> 정밀도 0.40, 재현율 0.50
