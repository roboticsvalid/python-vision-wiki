names = {0: "person", 2: "car", 39: "bottle", 41: "cup", 67: "cell phone"}   # 번호와 이름 짝(일부)

detections = [(0, 0.91), (0, 0.88), (2, 0.75), (39, 0.42), (67, 0.30)]      # (종류 번호, 신뢰도) 목록
for cls_id, conf in detections:                                             # 결과 하나씩
    print(f"번호 {cls_id:2d} -> {names[cls_id]:10s} 신뢰도 {conf:.2f}")     # 번호로 이름을 찾아 출력
# 번호  0 -> person     신뢰도 0.91
# 번호  0 -> person     신뢰도 0.88
# 번호  2 -> car        신뢰도 0.75
# 번호 39 -> bottle     신뢰도 0.42
# 번호 67 -> cell phone 신뢰도 0.30
