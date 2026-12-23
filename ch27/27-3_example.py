from collections import Counter
import numpy as np

PIPELINE = [("좌우 뒤집기", 0.5), ("회전 ±10도", 0.3), ("밝기 ±30", 0.5), ("흐림", 0.1), ("노이즈", 0.1)]   # (증강 이름, 적용 확률)
# np.random.default_rng(씨앗): 난수 생성기를 돌려준다. 씨앗이 같으면 매번 같은 난수가 나온다
rng = np.random.default_rng(42)

count, combos = Counter(), Counter()                  # 증강별 적용 횟수, 한 장에 적용된 증강 수별 사진 수
for _ in range(1000):                                 # 사진 1000장
    applied = tuple(name for name, p in PIPELINE if rng.random() < p)   # 증강마다 따로 주사위(0~1)를 던져 p보다 작으면 적용
    count.update(applied)
    combos[len(applied)] += 1

for name, p in PIPELINE:
    print(f"{name:8s}: 확률 {p:.0%}, 실제 적용 {count[name]}회")
print("한 장에 적용된 증강 수별 사진 수:", dict(sorted(combos.items())))
# 좌우 뒤집기  : 확률 50%, 실제 적용 512회
# 회전 ±10도 : 확률 30%, 실제 적용 297회
# 밝기 ±30  : 확률 50%, 실제 적용 502회
# 흐림      : 확률 10%, 실제 적용 94회
# 노이즈     : 확률 10%, 실제 적용 95회
# 한 장에 적용된 증강 수별 사진 수: {0: 159, 1: 352, 2: 338, 3: 132, 4: 19}
