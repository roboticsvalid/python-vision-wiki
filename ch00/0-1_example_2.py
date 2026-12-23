import cv2

cap = cv2.VideoCapture(0)          # 0번 카메라를 연다. 노트북이면 보통 내장 웹캠이 0번이다
if cap.isOpened():                 # 열렸으면 True
    ok, frame = cap.read()         # 사진 한 장을 읽는다. ok는 성공 여부, frame은 사진
    print("카메라 열림, 사진 크기:", frame.shape if ok else "읽기 실패")
else:
    print("카메라를 열 수 없다. 번호를 1로 바꿔 보거나, 카메라 없이 진행한다.")
cap.release()                      # 카메라를 놓아 준다. 안 하면 다른 프로그램이 카메라를 못 쓴다
