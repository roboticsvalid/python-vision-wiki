import cv2
from ultralytics import YOLO

model = YOLO("yolo26n.pt")                                   # 1. 모델을 불러온다 (처음엔 내려받는다)
STREET = "https://raw.githubusercontent.com/roboticsvalid/python-vision-wiki/main/street.jpg"    # 가상으로 만든 거리 사진
results = model(STREET, verbose=False)   # 2. 사진에서 물체를 찾는다
r = results[0]                                               # 3. 첫 번째 사진의 결과

xyxy = r.boxes.xyxy.cpu().numpy()                            # 박스 좌표 표 (물체 수 x 4)
conf = r.boxes.conf.cpu().numpy()                            # 신뢰도 목록
cls = r.boxes.cls.cpu().numpy().astype(int)                  # 종류 번호 목록 (정수로 바꾼다)
print("사진 크기(세로, 가로):", r.orig_shape, " 찾은 물체 수:", len(cls))
for (x1, y1, x2, y2), p, c in zip(xyxy, conf, cls):          # 같은 줄끼리 묶어서 하나씩
    print(f"{r.names[c]:8s} 신뢰도 {p:.2f}  박스 ({x1:.0f}, {y1:.0f}) - ({x2:.0f}, {y2:.0f})")
# cv2.imwrite(파일 이름, 사진): 사진을 파일로 저장하고 성공 여부를 돌려준다
cv2.imwrite("street_result.jpg", r.plot())                      # 박스를 그린 사진을 저장한다
print("street_result.jpg 저장")
# 예: 사진 크기(세로, 가로): (1080, 810)  찾은 물체 수: 5
# 예: person   신뢰도 0.90  박스 (150, 474) - (361, 820)
# 예: bus      신뢰도 0.87  박스 (206, 279) - (774, 704)
# 예: person   신뢰도 0.86  박스 (0, 541) - (97, 834)
# 예: person   신뢰도 0.86  박스 (558, 463) - (716, 868)
# 예: person   신뢰도 0.77  박스 (762, 489) - (810, 716)
# street_result.jpg 저장   (숫자는 모델 버전에 따라 조금씩 다름)
