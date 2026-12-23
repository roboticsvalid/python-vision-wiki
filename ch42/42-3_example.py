import os
import cv2
import numpy as np
from onnxruntime.quantization import CalibrationDataReader, QuantFormat, QuantType, quantize_static
from onnxruntime.quantization.shape_inference import quant_pre_process
from detector import Detector
from make_data import make_one                                              # 41-2절에서 만든 함수

class Samples(CalibrationDataReader):
    """보정에 쓸 사진을 한 장씩 내준다."""
    def __init__(self, count):
        self.items = iter([{"images": cv2.dnn.blobFromImage(make_one(s)[0], 1 / 255, (512, 512), swapRB=True)}
                           for s in range(20000, 20000 + count)])
    def get_next(self):
        return next(self.items, None)

quant_pre_process("samples/parts.onnx", "ready.onnx")                       # 계산 순서를 정리한다
quantize_static("ready.onnx", "parts_int8.onnx", Samples(24), quant_format=QuantFormat.QDQ, per_channel=True,
                activation_type=QuantType.QUInt8, weight_type=QuantType.QInt8,
                op_types_to_quantize=["Conv"])                              # 합성곱만 바꾼다. 나머지는 정밀하게 둔다
for f in ["samples/parts.onnx", "parts_int8.onnx"]:
    print(f"{f}: {os.path.getsize(f) / 1e6:.1f} MB")

names = ["bolt", "nut", "washer"]
fp32, int8 = Detector("samples/parts.onnx", names), Detector("parts_int8.onnx", names)
for i in [1, 2, 3]:
    image = cv2.imread(f"samples/test_{i}.png")
    a, b = fp32(image), int8(image)
    gap = np.mean([d[1] for d in a]) - np.mean([d[1] for d in b])
    print(f"test_{i}: FP32 {len(a)}개, INT8 {len(b)}개, 평균 점수 차이 {gap:+.3f}")
# samples/parts.onnx: 9.8 MB
# parts_int8.onnx: 2.9 MB
# test_1: FP32 12개, INT8 12개, 평균 점수 차이 -0.012
# test_2: FP32 14개, INT8 14개, 평균 점수 차이 -0.003
# test_3: FP32 13개, INT8 13개, 평균 점수 차이 -0.006
