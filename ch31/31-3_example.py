import numpy as np

names = ["bolt", "nut", "washer"]
# np.random.default_rng(씨앗): 난수 생성기를 돌려준다. 씨앗이 같으면 매번 같은 난수가 나온다
rng = np.random.default_rng(0)
actual = np.repeat([0, 1, 2], [50, 40, 30])                    # 실제: bolt 50, nut 40, washer 30
pred = actual.copy()                                           # 처음에는 모두 맞게
flip = rng.random(len(actual))                                 # 0~1 무작위 값
pred[(actual == 1) & (flip < 0.20)] = 2                        # nut의 20%를 washer로 잘못 봄
pred[(actual == 2) & (flip < 0.10)] = 1                        # washer의 10%를 nut으로 잘못 봄
pred[(actual == 0) & (flip < 0.04)] = 1                        # bolt의 4%를 nut으로 잘못 봄

# np.zeros(모양, dtype): 모든 칸이 0인 배열을 만들어 돌려준다
cm = np.zeros((3, 3), int)                                     # 3x3 빈 표
for a, p in zip(actual, pred):
    cm[a, p] += 1                                              # 행: 실제, 열: 예측 칸에 1 더하기

print("실제\\예측  " + "".join(f"{n:>8s}" for n in names))
for i, n in enumerate(names):
    print(f"{n:9s} " + "".join(f"{v:8d}" for v in cm[i]))
for i, n in enumerate(names):
    recall = cm[i, i] / cm[i].sum()                            # 대각선 / 행 합
    precision = cm[i, i] / cm[:, i].sum()                      # 대각선 / 열 합
    print(f"{n:7s}: 정밀도 {precision:.2f}, 재현율 {recall:.2f}")
print(f"전체 정확도: {np.trace(cm) / cm.sum():.2f}")            # trace: 대각선 합
# 실제\예측      bolt     nut  washer
# bolt            46       4       0
# nut              0      32       8
# washer           0       6      24
# bolt   : 정밀도 1.00, 재현율 0.92
# nut    : 정밀도 0.76, 재현율 0.80
# washer : 정밀도 0.75, 재현율 0.80
# 전체 정확도: 0.85
