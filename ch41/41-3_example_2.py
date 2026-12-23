from collections import Counter
from ultralytics import YOLO

ANSWER = {"test_1.png": {"bolt": 3, "nut": 6, "washer": 3},
          "test_2.png": {"bolt": 2, "nut": 5, "washer": 7},
          "test_3.png": {"bolt": 3, "nut": 4, "washer": 6}}
model = YOLO("samples/parts.pt")
for name, truth in ANSWER.items():
    result = model.predict(f"samples/{name}", imgsz=512, conf=0.4, verbose=False)[0]
    found = Counter(model.names[int(c)] for c in result.boxes.cls)
    print(name, "찾음", dict(sorted(found.items())), "/ 정답", truth, "->", "모두 맞음" if found == truth else "다름")
# test_1.png 찾음 {'bolt': 3, 'nut': 6, 'washer': 3} / 정답 {'bolt': 3, 'nut': 6, 'washer': 3} -> 모두 맞음
# test_2.png 찾음 {'bolt': 2, 'nut': 5, 'washer': 7} / 정답 {'bolt': 2, 'nut': 5, 'washer': 7} -> 모두 맞음
# test_3.png 찾음 {'bolt': 3, 'nut': 4, 'washer': 6} / 정답 {'bolt': 3, 'nut': 4, 'washer': 6} -> 모두 맞음
