import json
import cv2
from ultralytics import YOLO

model = YOLO("samples/parts.pt")
cap = cv2.VideoCapture("samples/conveyor.mp4")
fps, sent, frame_no = cap.get(cv2.CAP_PROP_FPS), set(), 0
while True:
    ok, frame = cap.read()
    if not ok:
        break
    frame_no += 1
    if frame_no % 3:                                          # 세 장에 한 번만 검출한다
        continue
    r = model.track(frame, persist=True, imgsz=512, conf=0.5, verbose=False)[0]
    if r.boxes.id is None:
        continue
    for tid, k, s, (x, y, w, h) in zip(r.boxes.id.int().tolist(), r.boxes.cls.int().tolist(),
                                       r.boxes.conf.tolist(), r.boxes.xywh.tolist()):
        if x > 480 and tid not in sent:                       # 가운데를 넘은 순간, 처음 한 번만
            sent.add(tid)
            message = {"time": round(frame_no / fps, 1), "camera": "belt-1", "model": "parts-v1",
                       "id": len(sent), "kind": model.names[k], "conf": round(s, 2), "x": round(x), "y": round(y)}
            print(json.dumps(message))
print("보낸 메시지:", len(sent))
# {"time": 2.8, "camera": "belt-1", "model": "parts-v1", "id": 1, "kind": "bolt", "conf": 0.96, "x": 491, "y": 276}
# {"time": 3.8, "camera": "belt-1", "model": "parts-v1", "id": 2, "kind": "nut", "conf": 0.93, "x": 503, "y": 299}
# {"time": 4.6, "camera": "belt-1", "model": "parts-v1", "id": 3, "kind": "washer", "conf": 0.99, "x": 488, "y": 235}
# {"time": 5.9, "camera": "belt-1", "model": "parts-v1", "id": 4, "kind": "bolt", "conf": 0.97, "x": 499, "y": 314}
# {"time": 7.1, "camera": "belt-1", "model": "parts-v1", "id": 5, "kind": "bolt", "conf": 0.83, "x": 500, "y": 279}
# {"time": 8.1, "camera": "belt-1", "model": "parts-v1", "id": 6, "kind": "nut", "conf": 0.93, "x": 494, "y": 239}
# {"time": 8.9, "camera": "belt-1", "model": "parts-v1", "id": 7, "kind": "washer", "conf": 0.99, "x": 482, "y": 297}
# {"time": 10.1, "camera": "belt-1", "model": "parts-v1", "id": 8, "kind": "bolt", "conf": 0.96, "x": 498, "y": 289}
# 보낸 메시지: 8
