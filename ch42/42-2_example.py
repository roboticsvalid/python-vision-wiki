import cv2
import numpy as np
import onnxruntime as ort

class Detector:
    """ONNX 모델로 박스를 찾는다. 파이토치가 필요 없다."""
    def __init__(self, path, names, size=512):
        self.net = ort.InferenceSession(path, providers=["CPUExecutionProvider"])
        self.names, self.size, self.input = names, size, self.net.get_inputs()[0].name

    def __call__(self, image, conf=0.4, iou=0.5):
        """컬러 사진을 받아 [(이름, 점수, (x, y, 폭, 높이)), ...]를 돌려준다."""
        h, w = image.shape[:2]
        scale = self.size / max(h, w)
        nw, nh = round(w * scale), round(h * scale)
        px, py = (self.size - nw) // 2, (self.size - nh) // 2
        canvas = np.full((self.size, self.size, 3), 114, np.uint8)          # 남는 곳은 회색
        canvas[py:py + nh, px:px + nw] = cv2.resize(image, (nw, nh))
        x = canvas[:, :, ::-1].transpose(2, 0, 1)[None].astype(np.float32) / 255

        out = self.net.run(None, {self.input: x})[0][0].T                   # 후보마다 한 줄
        kind, score = out[:, 4:].argmax(axis=1), out[:, 4:].max(axis=1)
        keep = score > conf
        out, kind, score = out[keep], kind[keep], score[keep]
        boxes = [(int((cx - bw / 2 - px) / scale), int((cy - bh / 2 - py) / scale),
                  int(bw / scale), int(bh / scale)) for cx, cy, bw, bh in out[:, :4]]
        picked = cv2.dnn.NMSBoxesBatched(boxes, score.tolist(), kind.tolist(), conf, iou)   # 종류별 NMS
        return [(self.names[kind[i]], float(score[i]), boxes[i]) for i in np.ravel(picked).astype(int)]

if __name__ == "__main__":
    detect = Detector("samples/parts.onnx", ["bolt", "nut", "washer"])
    for name, score, box in sorted(detect(cv2.imread("samples/test_1.png")), key=lambda d: d[2])[:5]:
        print(f"{name:6s} {score:.2f} {box}")
# bolt   0.96 (9, 140, 193, 75)
# bolt   0.97 (78, 397, 188, 139)
# washer 0.98 (232, 252, 120, 117)
# washer 0.98 (259, 59, 119, 118)
# washer 0.99 (270, 540, 121, 119)
