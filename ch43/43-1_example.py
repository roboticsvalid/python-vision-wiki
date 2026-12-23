import cv2
from ultralytics import YOLO

image = cv2.imread("samples/big_tray.png")
model = YOLO("samples/parts.pt")
print("사진 크기:", image.shape[1], "x", image.shape[0])
for size in [320, 512, 1280]:
    boxes = model.predict(image, imgsz=size, conf=0.4, max_det=300, verbose=False)[0].boxes
    print(f"입력 {size}: 너트가 약 {90 * size / image.shape[1]:.0f}px로 보임, 찾은 수 {len(boxes)}/90")
# 사진 크기: 2560 x 1920
# 입력 320: 너트가 약 11px로 보임, 찾은 수 15/90
# 입력 512: 너트가 약 18px로 보임, 찾은 수 86/90
# 입력 1280: 너트가 약 45px로 보임, 찾은 수 90/90
