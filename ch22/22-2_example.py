import cv2
import numpy as np
from ultralytics import YOLO

model = YOLO("yolo26n-seg.pt")                                           # 세그멘테이션 모델 (처음엔 내려받는다)
STREET = "https://raw.githubusercontent.com/roboticsvalid/python-vision-wiki/main/street.jpg"    # 가상으로 만든 거리 사진
r = model(STREET, verbose=False)[0]    # 예시 사진에서 찾는다
h, w = r.orig_shape                                                      # 원래 사진 세로, 가로 크기

cls = r.boxes.cls.cpu().numpy().astype(int)                              # 종류 번호
conf = r.boxes.conf.cpu().numpy()                                        # 신뢰도
for poly, c, p in zip(r.masks.xy, cls, conf):                            # 물체마다 (다각형, 번호, 신뢰도)
    # np.zeros(모양, dtype): 모든 칸이 0인 배열을 만들어 돌려준다
    mask = np.zeros((h, w), dtype=np.uint8)                              # 원래 크기 빈 마스크
    # cv2.fillPoly(사진, [점들], 색): 다각형 안을 색으로 채운다
    cv2.fillPoly(mask, [poly.astype(np.int32)], 255)                     # 다각형 안을 칠한다 (정수로 바꿔서)
    print(f"{r.names[c]:8s} 신뢰도 {p:.2f}  마스크 넓이 {np.count_nonzero(mask):7d}px  윤곽 점 {len(poly)}개")
# cv2.imwrite(파일 이름, 사진): 사진을 파일로 저장하고 성공 여부를 돌려준다
cv2.imwrite("street_seg.jpg", r.plot())                                     # 마스크를 칠한 사진을 저장
print("street_seg.jpg 저장")
# 예: person   신뢰도 0.88  마스크 넓이   22991px  윤곽 점 566개
# 예: person   신뢰도 0.87  마스크 넓이   26972px  윤곽 점 442개
# 예: person   신뢰도 0.78  마스크 넓이   15986px  윤곽 점 257개
# 예: person   신뢰도 0.77  마스크 넓이    7729px  윤곽 점 139개
# 예: bus      신뢰도 0.66  마스크 넓이  167780px  윤곽 점 990개
# street_seg.jpg 저장   (숫자는 모델 버전에 따라 조금씩 다름)
