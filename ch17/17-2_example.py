import numpy as np

# np.random.default_rng(씨앗): 난수 생성기를 돌려준다. 씨앗이 같으면 매번 같은 난수가 나온다
rng = np.random.default_rng(0)                         # 무작위 값을 매번 같게 만든다

def sample(kind, light, n):                            # 종류, 조명 밝기, 개수를 받아 가짜 사진 색을 만든다
    # np.array(목록): 파이썬 목록을 NumPy 배열로 바꿔 돌려준다
    base = np.array([60, 60, 140]) if kind == "부품" else np.array([200, 200, 200])   # BGR 평균색
    # np.clip(배열, 최소, 최대): 범위를 벗어난 값을 최소·최대로 자른 배열을 돌려준다
    return np.clip(base * light + rng.normal(0, 8, (n, 3)), 0, 255)   # 조명을 곱하고 작은 흔들림을 더한다

def red_ratio(x):                                      # 빨강 비율 = 빨강 ÷ (파랑+초록+빨강)
    return x[2] / x.sum()

# 학습: 밝은 조명(1.0)과 어두운 조명(0.5) 예시를 30개씩 모아 빨강 비율 평균을 구한다
# np.vstack([배열들]): 배열들을 세로로 이어 붙여 돌려준다
train = {k: np.vstack([sample(k, 1.0, 30), sample(k, 0.5, 30)]) for k in ("부품", "빈칸")}
# np.mean(배열): 평균을 돌려준다
center = {k: np.mean([red_ratio(x) for x in v]) for k, v in train.items()}
print("학습으로 구한 빨강 비율 평균:", {k: round(float(v), 2) for k, v in center.items()})

def rule(x):                                           # 규칙: 사람이 정한 밝기 기준
    return "부품" if x.mean() < 100 else "빈칸"

def learned(x):                                        # 학습: 빨강 비율이 더 가까운 쪽
    r = red_ratio(x)
    return min(center, key=lambda k: abs(r - center[k]))

for light in [1.0, 0.5]:                               # 밝은 조명과 어두운 조명에서 시험한다
    test = [(k, x) for k in ("부품", "빈칸") for x in sample(k, light, 50)]   # 종류마다 50개씩
    acc_rule = np.mean([rule(x) == k for k, x in test])                       # 규칙의 정답률
    acc_learn = np.mean([learned(x) == k for k, x in test])                   # 학습의 정답률
    print(f"조명 {light}: 규칙 정답률 {acc_rule:.0%}, 학습 정답률 {acc_learn:.0%}")
# 학습으로 구한 빨강 비율 평균: {'부품': 0.55, '빈칸': 0.33}
# 조명 1.0: 규칙 정답률 100%, 학습 정답률 100%
# 조명 0.5: 규칙 정답률 74%, 학습 정답률 99%
