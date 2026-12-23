import os
import cv2
import numpy as np

img = np.zeros((200, 200), dtype=np.uint8)   # 200x200 검은 사진
# cv2.putText(사진, 글자, 왼쪽아래 위치(x, y), 글꼴, 크기, 색, 두께): 글자를 그린다
cv2.putText(img, "OK", (30, 130), cv2.FONT_HERSHEY_SIMPLEX, 3, 255, 6)

for q in [50, 95, 100]:                                        # JPG 품질 세 가지를 비교한다
    cv2.imwrite(f"q{q}.jpg", img, [cv2.IMWRITE_JPEG_QUALITY, q])   # 품질 q로 저장
    back = cv2.imread(f"q{q}.jpg", cv2.IMREAD_GRAYSCALE)       # 다시 흑백으로 읽는다
    diff = int((back != img).sum())                            # 원본과 값이 다른 픽셀 수
    print(f"품질 {q:3d}: 파일 {os.path.getsize(f'q{q}.jpg'):5d}바이트, 원본과 다른 픽셀 {diff}개")
cv2.imwrite("q.png", img)
print(f"PNG    : 파일 {os.path.getsize('q.png'):5d}바이트, 원본과 다른 픽셀 0개")
print("없는 파일 읽기:", cv2.imread("no_such_file.png"))   # 실패하면 오류 대신 None을 돌려준다
# 품질  50: 파일  2183바이트, 원본과 다른 픽셀 2806개
# 품질  95: 파일  4497바이트, 원본과 다른 픽셀 2023개
# 품질 100: 파일  6325바이트, 원본과 다른 픽셀 201개
# PNG    : 파일  2225바이트, 원본과 다른 픽셀 0개
# 없는 파일 읽기: None
