import cv2
import numpy as np

def shot(width, light, seed):
    # np.random.default_rng(씨앗): 난수 생성기를 돌려준다. 씨앗이 같으면 매번 같은 난수가 나온다
    rng = np.random.default_rng(seed)
    # np.full(모양, 값, dtype): 모든 칸이 같은 값인 배열을 만들어 돌려준다
    img = np.full((120, 400), 60.0)
    img[:, 200 - width // 2:200 + width // 2] = 170               # 세워 둔 샤프트(밝음)
    # cv2.GaussianBlur(사진, (커널 가로, 세로), 0): 가운데에 무게를 더 둔 평균으로 흐리게 한 사진을 돌려준다
    img = cv2.GaussianBlur(img, (0, 0), 2.0) * light + rng.normal(0, 4, img.shape)
    # np.clip(배열, 최소, 최대): 범위를 벗어난 값을 최소·최대로 자른 배열을 돌려준다
    return np.clip(img, 0, 255).astype(np.uint8)

def width_threshold(g, t=115):
    # np.where(조건, 참일 때 값, 거짓일 때 값): 칸마다 조건에 따라 값을 골라 돌려준다(값을 안 주면 조건이 참인 위치를 돌려준다)
    xs = np.where(g[50:70].mean(axis=0) > t)[0]
    return int(xs[-1] - xs[0] + 1) if len(xs) else 0

def width_edge(g):
    # cv2.Sobel(사진, 자료형, x방향 차수, y방향 차수, ksize): 가로·세로 밝기 변화량(기울기) 사진을 돌려준다
    p = cv2.Sobel(cv2.GaussianBlur(g, (5, 5), 0), cv2.CV_64F, 1, 0)[50:70].mean(axis=0)
    # np.argmin(배열): 가장 작은 값의 위치(번호)를 돌려준다
    # np.argmax(배열): 가장 큰 값의 위치(번호)를 돌려준다
    return int(np.argmin(p)) - int(np.argmax(p))                   # 어두워지는 곳 - 밝아지는 곳

for light in [1.0, 0.65, 1.3]:
    g = shot(120, light, 1)
    print(f"조명 {light:.2f}: 이진화 폭 {width_threshold(g):3d}, 엣지 폭 {width_edge(g):3d} (실제 120)")
# 조명 1.00: 이진화 폭 120, 엣지 폭 120 (실제 120)
# 조명 0.65: 이진화 폭   0, 엣지 폭 120 (실제 120)
# 조명 1.30: 이진화 폭 122, 엣지 폭 120 (실제 120)
