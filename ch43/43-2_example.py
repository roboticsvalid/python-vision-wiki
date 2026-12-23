import cv2
import numpy as np
from ultralytics import YOLO

def starts(length, tile, overlap):
    """0부터 끝까지 덮는 조각의 시작 위치 목록을 돌려준다."""
    count = max(1, int(np.ceil((length - overlap) / (tile - overlap))))
    return np.linspace(0, max(length - tile, 0), count).astype(int).tolist()

def detect_tiles(model, image, tile=640, overlap=200, conf=0.4, imgsz=320):
    """조각마다 찾아 합친 (박스, 점수, 종류) 배열을 돌려준다. 박스는 x1, y1, x2, y2다."""
    H, W = image.shape[:2]
    boxes, scores, kinds = [], [], []
    for y in starts(H, tile, overlap):
        for x in starts(W, tile, overlap):
            r = model.predict(image[y:y + tile, x:x + tile], imgsz=imgsz, conf=conf, verbose=False)[0].boxes
            for (x1, y1, x2, y2), s, k in zip(r.xyxy.tolist(), r.conf.tolist(), r.cls.tolist()):
                cut = (x1 < 3 and x > 0) or (y1 < 3 and y > 0) or \
                      (x2 > tile - 3 and x + tile < W) or (y2 > tile - 3 and y + tile < H)
                if not cut:                                             # 조각 경계에서 잘린 박스는 버린다
                    boxes.append([x1 + x, y1 + y, x2 + x, y2 + y])      # 원래 사진의 좌표로 옮긴다
                    scores.append(s)
                    kinds.append(int(k))
    xywh = [[a, b, c - a, d - b] for a, b, c, d in boxes]
    keep = np.ravel(cv2.dnn.NMSBoxesBatched(xywh, scores, kinds, conf, 0.5)).astype(int)
    return np.array(boxes)[keep], np.array(scores)[keep], np.array(kinds)[keep]

if __name__ == "__main__":
    image, model = cv2.imread("samples/big_tray.png"), YOLO("samples/parts.pt")
    tiles = len(starts(image.shape[0], 640, 200)) * len(starts(image.shape[1], 640, 200))
    boxes, scores, kinds = detect_tiles(model, image)
    print(f"조각 {tiles}개, 찾은 수 {len(boxes)}/90")
    print({model.names[k]: int((kinds == k).sum()) for k in range(3)}, " 정답 {'bolt': 23, 'nut': 32, 'washer': 35}")
# 조각 24개, 찾은 수 90/90
# {'bolt': 23, 'nut': 32, 'washer': 35}  정답 {'bolt': 23, 'nut': 32, 'washer': 35}
