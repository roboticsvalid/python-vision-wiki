import cv2

cap = cv2.VideoCapture("samples/conveyor.mp4")
empty = cap.read()[1]                                     # 첫 프레임은 빈 벨트다
mog = cv2.createBackgroundSubtractorMOG2(history=200, varThreshold=40, detectShadows=True)

prev = empty
for i in range(1, 161):
    ok, frame = cap.read()
    learned = mog.apply(frame)                            # 0 배경, 127 그림자, 255 움직이는 것
    if i == 160:
        by_empty = cv2.absdiff(frame, empty).max(axis=2) > 40
        by_prev = cv2.absdiff(frame, prev).max(axis=2) > 40
        by_mog = learned == 255
    prev = frame
for name, mask in [("빈 화면과 빼기", by_empty), ("앞 프레임과 빼기", by_prev), ("배경 학습", by_mog)]:
    print(f"{name}: 달라진 픽셀 {int(mask.sum()):6d}개")
# 빈 화면과 빼기: 달라진 픽셀  17926개
# 앞 프레임과 빼기: 달라진 픽셀   9502개
# 배경 학습: 달라진 픽셀  20756개
