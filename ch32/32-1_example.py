import numpy as np

# np.array(목록): 파이썬 목록을 NumPy 배열로 바꿔 돌려준다
conf = np.array([0.95, 0.91, 0.88, 0.80, 0.72, 0.65, 0.55, 0.42, 0.30, 0.21])   # 예측 10개의 신뢰도
tp = np.array([1, 1, 0, 1, 1, 0, 1, 0, 0, 1])                  # 맞았으면 1, 틀렸으면 0
n_gt = 6                                                       # 정답 수

order = np.argsort(-conf)                                      # 1. 신뢰도 높은 순서
tp = tp[order]
tpc, fpc = np.cumsum(tp), np.cumsum(1 - tp)                    # 2. 누적 TP, 누적 FP
recall = tpc / n_gt
precision = tpc / (tpc + fpc)
print("순서 | 신뢰도 | TP | 누적 정밀도 | 누적 재현율")
for i in range(len(tp)):
    print(f"{i + 1:4d} |  {conf[order][i]:.2f}  | {tp[i]:2d} |    {precision[i]:.2f}    |    {recall[i]:.2f}")

# np.concatenate([배열들]): 배열들을 이어 붙여 돌려준다
mrec = np.concatenate([[0.0], recall, [1.0]])                  # 곡선 양 끝에 점 추가
mpre = np.concatenate([[1.0], precision, [0.0]])
mpre = np.maximum.accumulate(mpre[::-1])[::-1]                 # 3. 오른쪽의 가장 큰 정밀도로 바꾼다 (곡선 펴기)
# np.linspace(시작, 끝, 개수): 시작~끝을 같은 간격으로 나눈 숫자 배열을 돌려준다
x = np.linspace(0, 1, 101)                                     # 4. 재현율 0~1을 101개 지점으로
ap = np.trapezoid(np.interp(x, mrec, mpre), x)                 # 각 지점의 정밀도를 읽어 넓이 계산
print(f"AP = {ap:.3f}")
# 순서 | 신뢰도 | TP | 누적 정밀도 | 누적 재현율
#    1 |  0.95  |  1 |    1.00    |    0.17
#    2 |  0.91  |  1 |    1.00    |    0.33
#    3 |  0.88  |  0 |    0.67    |    0.33
#    4 |  0.80  |  1 |    0.75    |    0.50
#    5 |  0.72  |  1 |    0.80    |    0.67
#    6 |  0.65  |  0 |    0.67    |    0.67
#    7 |  0.55  |  1 |    0.71    |    0.83
#    8 |  0.42  |  0 |    0.62    |    0.83
#    9 |  0.30  |  0 |    0.56    |    0.83
#   10 |  0.21  |  1 |    0.60    |    1.00
# AP = 0.816
