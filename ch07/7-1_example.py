import cv2
import numpy as np

# np.random.default_rng(씨앗): 난수 생성기를 돌려준다. 씨앗이 같으면 매번 같은 난수가 나온다
rng = np.random.default_rng(1)
h, w = 150, 300
# np.arange(시작, 끝, 간격): 일정 간격의 숫자 배열을 돌려준다(끝은 포함 안 함)
x = np.arange(w)
# np.tile(배열, 반복 수): 배열을 바둑판처럼 반복해 붙여 돌려준다
# np.sin(각도 라디안): 사인 값을 돌려준다(여기서는 값을 부드럽게 오르내리게 하는 데 쓴다)
img = np.tile(120 + 40 * np.sin(x / 2.0), (h, 1)) + rng.normal(0, 3, (h, w))   # 세로로 선 가공 결
img[74:77, 60:240] -= 60                                                         # 가로로 누운 긁힘
# np.clip(배열, 최소, 최대): 범위를 벗어난 값을 최소·최대로 자른 배열을 돌려준다
gray = np.clip(img, 0, 255).astype(np.uint8)

# np.abs(배열): 각 칸의 절댓값을 돌려준다
# cv2.Sobel(사진, 자료형, x방향 차수, y방향 차수, ksize): 가로·세로 밝기 변화량(기울기) 사진을 돌려준다
sx = np.abs(cv2.Sobel(gray, cv2.CV_64F, 1, 0))
sy = np.abs(cv2.Sobel(gray, cv2.CV_64F, 0, 1))
# cv2.magnitude(x 변화량, y 변화량): 두 방향 변화량을 합친 크기를 돌려준다
for name, s in [("방향 무시(두 방향 합)", cv2.magnitude(sx, sy)), ("세로 방향 변화만", sy)]:
    hit = s > 150
    on = int(hit[70:81, 60:240].sum())
    print(f"{name}: 긁힘 부근 {on}픽셀, 그 밖 {int(hit.sum()) - on}픽셀")
# 방향 무시(두 방향 합): 긁힘 부근 899픽셀, 그 밖 5990픽셀
# 세로 방향 변화만: 긁힘 부근 720픽셀, 그 밖 0픽셀
