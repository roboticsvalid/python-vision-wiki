import os
import cv2
import numpy as np
from ultralytics import YOLO

best_path = os.path.join("runs_ft", "shapes", "weights", "best.pt")   # 2-5의 결과
if not os.path.exists(best_path):
    print("best.pt가 없다. 2-5의 학습을 먼저 실행한다.")
    raise SystemExit

# np.full(모양, 값, dtype): 모든 칸이 같은 값인 배열을 만들어 돌려준다
img = np.full((320, 320, 3), 128, np.uint8)                    # 새 시험 사진
# cv2.rectangle(사진, 왼쪽위(x, y), 오른쪽아래(x, y), 색, 두께): 사각형을 그린다. 두께 -1은 속을 채운다
cv2.rectangle(img, (40, 60), (110, 130), (0, 0, 200), -1)      # 빨간 사각형
# cv2.circle(사진, 중심(x, y), 반지름, 색, 두께): 원을 그린다. 두께 -1은 속을 채운다
cv2.circle(img, (220, 200), 40, (200, 0, 0), -1)               # 파란 원

for name, path in [("미세조정 모델", best_path), ("사전학습 모델", "yolo26n.pt")]:
    model = YOLO(path)
    r = model(img, conf=0.25, verbose=False)[0]                # 검출
    found = [(model.names[int(c)], round(float(s), 2)) for c, s in zip(r.boxes.cls.cpu().numpy(), r.boxes.conf.cpu().numpy())]   # (이름, 신뢰도) 목록
    print(f"{name}: 종류 {len(model.names)}개, 검출 {found}")
# 예: 미세조정 모델: 종류 2개, 검출 [('circle', 0.82)]
# 예: 사전학습 모델: 종류 80개, 검출 [('orange', 0.25)]
