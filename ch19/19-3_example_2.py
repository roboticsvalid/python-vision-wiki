from ultralytics import YOLO

model = YOLO("yolo26n.pt")                                   # 모델을 불러온다
STREET = "https://raw.githubusercontent.com/roboticsvalid/python-vision-wiki/main/street.jpg"    # 가상으로 만든 거리 사진
r = model(STREET,          # 같은 예시 사진에서
          conf=0.5,                                          # 신뢰도 0.5 미만은 버리고
          iou=0.5,                                           # IoU 0.5 넘게 겹치면 하나만 남기고
          classes=[0],                                       # 0번(사람)만 찾고
          imgsz=320,                                         # 입력 크기를 320으로 줄여서 (빨라진다)
          verbose=False)[0]                                  # 진행 메시지는 끈다
print("찾은 사람 수:", len(r.boxes), " 신뢰도:", [round(float(v), 2) for v in r.boxes.conf.cpu().numpy()])
# 예: 찾은 사람 수: 4  신뢰도: [0.84, 0.81, 0.77, 0.7]
