import numpy as np

# np.random.default_rng(씨앗): 난수 생성기를 돌려준다. 씨앗이 같으면 매번 같은 난수가 나온다
rng = np.random.default_rng(5)
def patch(bgr, n=500, sd=10):
    # np.clip(배열, 최소, 최대): 범위를 벗어난 값을 최소·최대로 자른 배열을 돌려준다
    return np.clip(rng.normal(bgr, sd, (n, 3)), 0, 255)

def sep(a, b):
    return abs(a.mean() - b.mean()) / (a.std() + b.std())

product = patch((40, 90, 150))                                     # 갈색 제품 (BGR)
for name, belt in [("회색", (95, 100, 105)), ("갈색", (50, 80, 120)), ("파란색", (170, 90, 40))]:
    bp = patch(belt)
    gray_sep = sep(product.mean(axis=1), bp.mean(axis=1))
    bminusr = sep(product[:, 0] - product[:, 2], bp[:, 0] - bp[:, 2])  # 파랑-빨강 차이 채널
    print(f"{name} 벨트: 밝기 분리도 {gray_sep:4.1f}, 파랑-빨강 분리도 {bminusr:4.1f}")
# 회색 벨트: 밝기 분리도  0.6, 파랑-빨강 분리도  3.5
# 갈색 벨트: 밝기 분리도  0.9, 파랑-빨강 분리도  1.4
# 파란색 벨트: 밝기 분리도  0.6, 파랑-빨강 분리도  8.4
