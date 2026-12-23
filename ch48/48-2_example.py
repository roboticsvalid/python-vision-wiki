import numpy as np

rng = np.random.default_rng(3)
days = 0.86 + rng.normal(0, 0.008, 30)                        # 하루 평균 점수
days[19:] -= np.linspace(0.01, 0.07, 11)                      # 20일째부터 조명이 어두워지기 시작했다

base, spread = days[:14].mean(), days[:14].std()
low = base - 3 * spread                                       # 평소라면 거의 내려가지 않는 선
print(f"평소 {base:.3f}, 알림 기준 {low:.3f}")
run = 0
for day, value in enumerate(days, 1):
    run = run + 1 if value < low else 0
    if run == 3:
        print(f"{day}일째: 사흘 연속 기준 아래 ({value:.3f}). 점검이 필요하다")
        break
# 평소 0.859, 알림 기준 0.825
# 26일째: 사흘 연속 기준 아래 (0.818). 점검이 필요하다
