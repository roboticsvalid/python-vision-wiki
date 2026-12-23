from ultralytics import YOLO

model = YOLO("best.pt")                                        # 학습한 가중치 경로 (29장)
metrics = model.val(data="data.yaml", split="test", imgsz=640, conf=0.001, iou=0.7, plots=True, verbose=False)   # 3-2 표의 설정
print(f"mAP50 {metrics.box.map50:.3f}, mAP50-95 {metrics.box.map:.3f}")   # 전체 점수
print(f"정밀도 {metrics.box.mp:.3f}, 재현율 {metrics.box.mr:.3f}")          # 전체 평균 정밀도, 재현율
for i, ap in enumerate(metrics.box.maps):                      # 종류별 mAP50-95
    print(f"  {model.names[i]}: mAP50-95 {ap:.3f}")
print("그림과 결과 폴더:", metrics.save_dir)
# 예: mAP50 0.861, mAP50-95 0.574
# 예: 정밀도 0.874, 재현율 0.812
# 예:   bolt: mAP50-95 0.642
# 예:   nut: mAP50-95 0.571
# 예:   washer: mAP50-95 0.509
# 예: 그림과 결과 폴더: runs/detect/val   (모델과 데이터에 따라 다름)
