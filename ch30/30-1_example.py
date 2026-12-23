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

path = os.path.join(tempfile.mkdtemp(), "results.csv")
make_results(path)                                            # 가짜 results.csv 저장

df = pd.read_csv(path)                                        # 표로 읽는다
df.columns = df.columns.str.strip()                           # 버전에 따라 열 이름 앞에 공백이 있을 수 있어 지운다
print("행 수:", len(df), " 열 이름:", list(df.columns))
cols = ["epoch", "train/box_loss", "val/box_loss", "metrics/mAP50-95(B)"]
print(df[cols].head(3).to_string(index=False))                # 처음 3줄
print(df[cols].tail(3).to_string(index=False))                # 마지막 3줄
# 행 수: 50  열 이름: ['epoch', 'train/box_loss', 'val/box_loss', 'metrics/precision(B)', 'metrics/recall(B)', 'metrics/mAP50(B)', 'metrics/mAP50-95(B)']
#  epoch  train/box_loss  val/box_loss  metrics/mAP50-95(B)
#      1         1.90578       2.13279              0.04799
#      2         1.81012       1.96812              0.08873
#      3         1.74090       1.89595              0.13683
#  epoch  train/box_loss  val/box_loss  metrics/mAP50-95(B)
#     48         0.60035       0.66174              0.57179
#     49         0.59323       0.63673              0.56014
#     50         0.57981       0.63276              0.57767
