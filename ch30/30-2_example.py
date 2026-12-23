import os
import tempfile
import numpy as np
import pandas as pd

def make_results(path, epochs=50, overfit=False, seed=0):    # YOLO results.csv와 같은 열 이름의 가짜 결과
    # np.random.default_rng(씨앗): 난수 생성기를 돌려준다. 씨앗이 같으면 매번 같은 난수가 나온다
    rng = np.random.default_rng(seed)
    # np.arange(시작, 끝, 간격): 일정 간격의 숫자 배열을 돌려준다(끝은 포함 안 함)
    e = np.arange(1, epochs + 1)                              # 반복 번호 1, 2, ..., epochs
    # np.clip(배열, 최소, 최대): 범위를 벗어난 값을 최소·최대로 자른 배열을 돌려준다
    # np.zeros(모양, dtype): 모든 칸이 0인 배열을 만들어 돌려준다
    late = np.clip(e - 25, 0, None) if overfit else np.zeros(epochs)   # overfit이면 25번째부터 나빠지는 양
    n = lambda s: rng.normal(0, s, epochs)                    # 반복마다 생기는 작은 흔들림
    df = pd.DataFrame({
        "epoch": e,
        "train/box_loss": 1.5 * np.exp(-e / 15) + 0.5 - late * 0.004 + n(0.02),          # 학습 손실: 계속 내려간다
        "val/box_loss": 1.6 * np.exp(-e / 12) + 0.65 + late * 0.012 + n(0.03),           # 검증 손실: 과적합이면 다시 오른다
        "metrics/precision(B)": 0.85 * (1 - np.exp(-e / 8)) - late * 0.002 + n(0.02),
        "metrics/recall(B)": 0.78 * (1 - np.exp(-e / 10)) - late * 0.003 + n(0.02),
        "metrics/mAP50(B)": 0.82 * (1 - np.exp(-e / 9)) - late * 0.002 + n(0.01),
        "metrics/mAP50-95(B)": 0.58 * (1 - np.exp(-e / 12)) - late * 0.003 + n(0.008),
    }).round(5)
    df.to_csv(path, index=False)
    return df

df = make_results(os.path.join(tempfile.mkdtemp(), "results.csv"), overfit=True, seed=1)
df["fitness"] = 0.1 * df["metrics/mAP50(B)"] + 0.9 * df["metrics/mAP50-95(B)"]   # YOLO가 best.pt를 고르는 점수

for col in ["fitness", "metrics/mAP50(B)"]:
    row = df.loc[df[col].idxmax()]                            # 이 기준으로 가장 높은 줄
    print(f"{col:17s} 기준 최고: {int(row['epoch'])}번째, mAP50 {row['metrics/mAP50(B)']:.3f}, mAP50-95 {row['metrics/mAP50-95(B)']:.3f}")
last = df.iloc[-1]                                            # 마지막 줄 = last.pt
print(f"마지막 반복(last.pt): {int(last['epoch'])}번째, mAP50 {last['metrics/mAP50(B)']:.3f}, mAP50-95 {last['metrics/mAP50-95(B)']:.3f}")
# fitness           기준 최고: 31번째, mAP50 0.785, mAP50-95 0.525
# metrics/mAP50(B)  기준 최고: 45번째, mAP50 0.793, mAP50-95 0.507
# 마지막 반복(last.pt): 50번째, mAP50 0.770, mAP50-95 0.494
