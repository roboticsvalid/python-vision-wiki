import glob
import cv2
from ultralytics import YOLO
from make_data import make_one

model = YOLO("samples/parts.pt")

def doubt(image, low=0.25, high=0.7):
    """자신 없는 박스 수를 돌려준다."""
    conf = model.predict(image, imgsz=512, conf=low, verbose=False)[0].boxes.conf
    return int((conf < high).sum())

def evening(image):
    """어둡고 초점이 덜 맞은 저녁 사진을 흉내 낸다."""
    return cv2.GaussianBlur(cv2.convertScaleAbs(image, alpha=0.35), (0, 0), 3.5)

photos = {f"cam_{s}": evening(make_one(s)[0]) for s in range(31000, 31060)}    # 저녁에 들어온 사진 60장
ranked = sorted(((doubt(img), name) for name, img in photos.items()), reverse=True)
print("헷갈린 박스가 많은 순서:", ranked[:5])
print("라벨링할 사진:", sum(d > 0 for d, _ in ranked), "/", len(ranked), "장")
cv2.imwrite("hard_example.jpg", photos[ranked[0][1]])
# 헷갈린 박스가 많은 순서: [(6, 'cam_31048'), (4, 'cam_31021'), (3, 'cam_31024'), (2, 'cam_31019'), (1, 'cam_31058')]
# 라벨링할 사진: 11 / 60 장
