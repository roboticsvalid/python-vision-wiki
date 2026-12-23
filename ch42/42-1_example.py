import os
import onnxruntime as ort
from ultralytics import YOLO

path = YOLO("samples/parts.pt").export(format="onnx", imgsz=512, verbose=False)   # 같은 폴더에 parts.onnx가 생긴다
session = ort.InferenceSession(path, providers=["CPUExecutionProvider"])
print("크기:", round(os.path.getsize("samples/parts.pt") / 1e6, 1), "MB ->", round(os.path.getsize(path) / 1e6, 1), "MB")
for tensor in session.get_inputs() + session.get_outputs():
    print(tensor.name, tensor.shape)
# 크기: 5.4 MB -> 9.8 MB
# images [1, 3, 512, 512]
# output0 [1, 7, 5376]
