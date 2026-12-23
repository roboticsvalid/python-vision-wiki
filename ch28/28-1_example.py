import cv2
import numpy as np

def make(seed):                                              # 회색 배경에 작은 사각형 15개가 있는 사진
    # np.random.default_rng(씨앗): 난수 생성기를 돌려준다. 씨앗이 같으면 매번 같은 난수가 나온다
    rng = np.random.default_rng(seed)
    # np.full(모양, 값, dtype): 모든 칸이 같은 값인 배열을 만들어 돌려준다
    img = np.full((240, 320), 120, np.uint8)
    for _ in range(15):
        x, y = int(rng.integers(0, 300)), int(rng.integers(0, 220))
        # cv2.rectangle(사진, 왼쪽위(x, y), 오른쪽아래(x, y), 색, 두께): 사각형을 그린다. 두께 -1은 속을 채운다
        cv2.rectangle(img, (x, y), (x + 20, y + 20), int(rng.integers(0, 255)), -1)
    return img

photos = {
    "normal.jpg": make(0),                                   # 정상
    "dark.jpg": (make(1) * 0.15).astype(np.uint8),           # 밝기를 15%로 줄인 사진
    "bright.jpg": cv2.add(make(2), 140),                     # 140을 더한 사진 (255에서 잘림)
    # cv2.GaussianBlur(사진, (커널 가로, 세로), 0): 가운데에 무게를 더 둔 평균으로 흐리게 한 사진을 돌려준다
    "blurry.jpg": cv2.GaussianBlur(make(3), (21, 21), 0),    # 많이 흐리게 한 사진
}

for name, gray in photos.items():
    mean = gray.mean()                                       # 평균 밝기
    # cv2.Laplacian(사진, 자료형): 밝기가 급하게 바뀌는 곳이 큰 값인 사진을 돌려준다(선명도 측정에 쓴다)
    sharp = cv2.Laplacian(gray, cv2.CV_64F).var()            # 흐림 점수: 클수록 경계가 또렷하다
    problems = []
    if mean < 30:
        problems.append("너무 어둡다")
    if mean > 225:
        problems.append("너무 밝다")
    if sharp < 50:
        problems.append("흐리다")
    print(f"{name:11s} 밝기 {mean:6.1f}, 흐림 점수 {sharp:8.1f} -> {', '.join(problems) or '통과'}")
# normal.jpg  밝기  117.7, 흐림 점수    290.2 -> 통과
# dark.jpg    밝기   18.1, 흐림 점수      2.8 -> 너무 어둡다, 흐리다
# bright.jpg  밝기  252.7, 흐림 점수     68.5 -> 너무 밝다
# blurry.jpg  밝기  121.4, 흐림 점수      0.7 -> 흐리다
