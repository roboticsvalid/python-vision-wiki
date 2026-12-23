import numpy as np
import pandas as pd

def fake(kind, epochs=50, seed=0):                             # 네 가지 상태의 가짜 결과 (필요한 열만)
    # np.random.default_rng(씨앗): 난수 생성기를 돌려준다. 씨앗이 같으면 매번 같은 난수가 나온다
    rng = np.random.default_rng(seed)
    # np.arange(시작, 끝, 간격): 일정 간격의 숫자 배열을 돌려준다(끝은 포함 안 함)
    e = np.arange(1, epochs + 1)
    # np.clip(배열, 최소, 최대): 범위를 벗어난 값을 최소·최대로 자른 배열을 돌려준다
    late = np.clip(e - 25, 0, None) if kind == "overfit" else 0   # 과적합: 25번째부터 나빠짐
    speed = 25 if kind == "undertrained" else 10              # 덜 학습됨: 천천히 오름
    m = 0.58 * (1 - np.exp(-e / speed)) - late * 0.003 + rng.normal(0, 0.008, epochs)    # mAP50-95
    v = 1.6 * np.exp(-e / speed) + 0.65 + late * 0.012 + rng.normal(0, 0.03, epochs)     # 검증 손실
    if kind == "broken":
        # np.abs(배열): 각 칸의 절댓값을 돌려준다
        m = np.abs(rng.normal(0, 0.003, epochs))              # 데이터 문제: 점수가 0 근처
    return pd.DataFrame({"epoch": e, "val/box_loss": v, "metrics/mAP50-95(B)": m})

def diagnose(df):                                              # 3-1 표의 순서대로 진단한다
    m = df["metrics/mAP50-95(B)"].rolling(5, min_periods=1).mean()   # 흔들림을 줄인 점수
    v = df["val/box_loss"].rolling(5, min_periods=1).mean()          # 흔들림을 줄인 검증 손실
    if m.max() < 0.05:                                         # 1. 점수가 0 근처
        return "점수가 거의 0이다. 데이터 경로와 라벨을 점검한다."
    if v.iloc[-1] > v.min() * 1.10:                            # 2. 마지막 검증 손실이 최저보다 10% 이상 높다
        return f"과적합이다. {int(df.loc[v.idxmin(), 'epoch'])}번째 근처에서 멈추거나 데이터를 늘린다."
    if m.iloc[-1] - m.iloc[-11] > 0.02:                        # 3. 마지막 10번 동안 아직 오른다
        return "아직 오르는 중이다. epochs를 늘린다."
    return "정상이다. 시험용 데이터로 평가를 진행한다."

for kind in ["normal", "overfit", "undertrained", "broken"]:
    print(f"{kind:12s}: {diagnose(fake(kind))}")
# normal      : 정상이다. 시험용 데이터로 평가를 진행한다.
# overfit     : 과적합이다. 28번째 근처에서 멈추거나 데이터를 늘린다.
# undertrained: 아직 오르는 중이다. epochs를 늘린다.
# broken      : 점수가 거의 0이다. 데이터 경로와 라벨을 점검한다.
