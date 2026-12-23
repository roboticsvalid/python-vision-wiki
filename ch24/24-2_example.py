import cv2
import numpy as np

frames = []                                                   # 가짜 영상 60장
x = 40                                                        # 원의 가로 위치
for i in range(60):
    if 20 <= i < 40:                                          # 20~39번째: 멈춤 (위치 그대로)
        pass
    else:
        x += 4                                                # 나머지: 4픽셀씩 오른쪽으로
    # np.full(모양, 값, dtype): 모든 칸이 같은 값인 배열을 만들어 돌려준다
    f = np.full((120, 240), 60, np.uint8)                     # 어두운 배경
    # cv2.circle(사진, 중심(x, y), 반지름, 색, 두께): 원을 그린다. 두께 -1은 속을 채운다
    cv2.circle(f, (x, 60), 15, 220, -1)                       # 밝은 원
    frames.append(f)

def changed(a, b, th=2.0):                                    # 두 사진이 달라졌는지
    return cv2.absdiff(a, b).mean() > th                      # 같은 자리끼리 뺀 차이의 평균이 기준보다 크면 달라졌다

kept, last = [], None                                         # 남긴 장 번호, 마지막으로 남긴 사진
for i, f in enumerate(frames):
    # cv2.resize(사진, (너비, 높이)): 크기를 바꾼 새 사진을 돌려준다
    small = cv2.resize(f, (60, 30))                           # 작게 줄여 비교 (빠르고 잡티에 덜 민감)
    if last is None or changed(small, last):                  # 첫 장이거나 달라졌으면
        kept.append(i)                                        # 남긴다
        last = small                                          # 비교 기준을 이 사진으로 바꾼다
print("남긴 장 수:", len(kept), "/", len(frames))
print("멈춘 구간(20~39)에서 남긴 장:", [i for i in kept if 20 <= i < 40])
# 남긴 장 수: 20 / 60
# 멈춘 구간(20~39)에서 남긴 장: []
