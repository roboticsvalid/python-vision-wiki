from collections import Counter
from ultralytics import YOLOE

model = YOLOE("yoloe-26s-seg.pt")
jobs = {
    "samples/bottles.png": ["bottle", "red bottle cap"],
    "samples/boxes.png": ["cardboard box", "shipping label"],
    "samples/test_1.png": ["bolt", "nut", "washer"],
}
for path, words in jobs.items():
    model.set_classes(words)                                   # 찾을 말을 정한다
    r = model.predict(path, conf=0.2, verbose=False)[0]
    found = Counter(r.names[int(c)] for c in r.boxes.cls)
    print(path.split("/")[1], {w: found[w] for w in words})
    r.save(path.split("/")[1].replace(".png", "_words.jpg"))
# bottles.png {'bottle': 6, 'red bottle cap': 5}
# boxes.png {'cardboard box': 4, 'shipping label': 1}
# test_1.png {'bolt': 0, 'nut': 0, 'washer': 0}
