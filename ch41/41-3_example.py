from ultralytics import YOLO

model = YOLO("yolo26n.pt")                              # 사전학습 모델에서 출발한다
model.train(data="parts_data/data.yaml", epochs=4, imgsz=512, batch=8,
            flipud=0.5, close_mosaic=3, name="parts")
# 예: 검증 mAP50 1.000, mAP50-95 0.966   (컴퓨터와 버전에 따라 다름)
