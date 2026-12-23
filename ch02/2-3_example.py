import cv2
import numpy as np

W, H, FPS = 320, 240, 20
# cv2.VideoWriter(파일, 코덱, FPS, (너비, 높이)): 동영상 저장기를 돌려준다. write(사진)으로 한 장씩 넣는다
# cv2.VideoWriter_fourcc(*"mp4v"): 동영상 코덱 번호를 돌려준다
writer = cv2.VideoWriter("demo.mp4", cv2.VideoWriter_fourcc(*"mp4v"), FPS, (W, H))
for t in range(60):                                      # 3초 분량: 공이 오른쪽으로 이동
    # np.zeros(모양, dtype): 모든 칸이 0인 배열을 만들어 돌려준다
    frame = np.zeros((H, W, 3), dtype=np.uint8)
    # cv2.circle(사진, 중심(x, y), 반지름, 색, 두께): 원을 그린다. 두께 -1은 속을 채운다
    cv2.circle(frame, (20 + t * 4, 120), 15, (0, 200, 255), -1)
    writer.write(frame)
writer.release()

cap = cv2.VideoCapture("demo.mp4")
print("FPS:", cap.get(cv2.CAP_PROP_FPS), " 전체 프레임:", int(cap.get(cv2.CAP_PROP_FRAME_COUNT)))
count = 0
while True:
    ok, frame = cap.read()
    if not ok:                                           # 파일 끝
        break
    count += 1
cap.release()
print("실제로 읽은 프레임:", count)
# FPS: 20.0  전체 프레임: 60
# 실제로 읽은 프레임: 60
