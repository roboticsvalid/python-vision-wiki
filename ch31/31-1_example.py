import numpy as np

# np.array(목록): 파이썬 목록을 NumPy 배열로 바꿔 돌려준다
actual = np.array([1, 0, 0, 1, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0])   # 실제 상태 (불량 5개)
pred   = np.array([1, 0, 1, 0, 0, 0, 0, 1, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0])   # 모델 판정

tp = int(((actual == 1) & (pred == 1)).sum())   # 실제 불량, 판정 불량
fp = int(((actual == 0) & (pred == 1)).sum())   # 실제 정상, 판정 불량
fn = int(((actual == 1) & (pred == 0)).sum())   # 실제 불량, 판정 정상
tn = int(((actual == 0) & (pred == 0)).sum())   # 실제 정상, 판정 정상
precision = tp / (tp + fp)
recall = tp / (tp + fn)
f1 = 2 * precision * recall / (precision + recall)
accuracy = (tp + tn) / len(actual)
print(f"TP {tp}, FP {fp}, FN {fn}, TN {tn}")
print(f"정밀도 {precision:.2f}, 재현율 {recall:.2f}, F1 {f1:.2f}, 정확도 {accuracy:.2f}")
# np.where(조건, 참일 때 값, 거짓일 때 값): 칸마다 조건에 따라 값을 골라 돌려준다(값을 안 주면 조건이 참인 위치를 돌려준다)
print("놓친 불량의 번호:", np.where((actual == 1) & (pred == 0))[0].tolist())    # 다시 볼 사진 번호
print("헛것으로 찾은 번호:", np.where((actual == 0) & (pred == 1))[0].tolist())
# TP 3, FP 2, FN 2, TN 13
# 정밀도 0.60, 재현율 0.60, F1 0.60, 정확도 0.80
# 놓친 불량의 번호: [3, 14]
# 헛것으로 찾은 번호: [2, 12]
