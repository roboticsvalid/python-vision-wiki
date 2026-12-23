from ultralytics import YOLO

YOLO("yolo26n-obb.pt").train(data="obb_data/data.yaml", epochs=5, imgsz=512, batch=8, name="parts_obb")
# 예: 검증 mAP50 1.000, mAP50-95 0.642
