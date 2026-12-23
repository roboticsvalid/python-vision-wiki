import cv2
import numpy as np

# np.random.default_rng(씨앗): 난수 생성기를 돌려준다. 씨앗이 같으면 매번 같은 난수가 나온다
rng = np.random.default_rng(2)
# np.full(모양, 값, dtype): 모든 칸이 같은 값인 배열을 만들어 돌려준다
clean = np.full((100, 200), 60, dtype=np.uint8)
clean[:, 100:] = 190                                                 # x=100에 수직 경계
# np.clip(배열, 최소, 최대): 범위를 벗어난 값을 최소·최대로 자른 배열을 돌려준다
noisy = np.clip(clean + rng.normal(0, 12, clean.shape), 0, 255).astype(np.uint8)

def edge_width(g):
    row = g[30:70].mean(axis=0)                                      # 여러 줄 평균한 밝기 단면
    return int(((row > 80) & (row < 170)).sum())                     # 중간 밝기 구간 폭 = 경계가 흐린 정도

# cv2.GaussianBlur(사진, (커널 가로, 세로), 0): 가운데에 무게를 더 둔 평균으로 흐리게 한 사진을 돌려준다
for name, g in [("원본", noisy), ("가우시안 9", cv2.GaussianBlur(noisy, (9, 9), 0)),
                # cv2.bilateralFilter(사진, 지름, 색 차이 기준, 거리 기준): 경계는 살리고 평평한 곳만 흐리게 한 사진을 돌려준다
                ("양방향", cv2.bilateralFilter(noisy, 9, 50, 9))]:
    flat = g[30:70, 20:80].std()                                     # 면 안의 흔들림 = 남은 잡티
    print(f"{name:6s}: 면 안 잡티 {flat:5.1f}, 경계 흐린 폭 {edge_width(g)}px")
# 원본    : 면 안 잡티  12.0, 경계 흐린 폭 0px
# 가우시안 9: 면 안 잡티   2.0, 경계 흐린 폭 4px
# 양방향   : 면 안 잡티   1.9, 경계 흐린 폭 0px
