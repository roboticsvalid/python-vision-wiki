import numpy as np

def average_precision(tp, conf, n_gt):                         # 1-5와 같다
    order = np.argsort(-conf)
    # np.asarray(값): NumPy 배열로 바꿔 돌려준다
    t = np.asarray(tp)[order]
    tpc, fpc = np.cumsum(t), np.cumsum(1 - t)
    # np.concatenate([배열들]): 배열들을 이어 붙여 돌려준다
    mrec = np.concatenate([[0.0], tpc / n_gt, [1.0]])
    mpre = np.concatenate([[1.0], tpc / (tpc + fpc), [0.0]])
    mpre = np.maximum.accumulate(mpre[::-1])[::-1]
    # np.linspace(시작, 끝, 개수): 시작~끝을 같은 간격으로 나눈 숫자 배열을 돌려준다
    x = np.linspace(0, 1, 101)
    return np.trapezoid(np.interp(x, mrec, mpre), x)

# np.random.default_rng(씨앗): 난수 생성기를 돌려준다. 씨앗이 같으면 매번 같은 난수가 나온다
rng = np.random.default_rng(2)
classes = {"bolt": (300, 0.95), "nut": (250, 0.90), "crack": (20, 0.55)}   # 종류: (정답 수, 찾는 능력)
aps = {}
for name, (n_gt, skill) in classes.items():
    n_pred = int(n_gt * 1.2)                                   # 예측 수
    conf = rng.uniform(0, 1, n_pred)                           # 예측 신뢰도
    tp = (rng.uniform(0, 1, n_pred) < skill * (0.4 + 0.6 * conf)).astype(int)   # 신뢰도 높을수록, 능력 좋을수록 맞음
    order = np.argsort(-conf)
    tp[order[np.cumsum(tp[order]) > n_gt]] = 0                 # 정답 수보다 많이 맞힐 수는 없다
    aps[name] = average_precision(tp, conf, n_gt)
    print(f"{name:6s}: 정답 {n_gt:3d}개, AP50 {aps[name]:.3f}")
# np.mean(배열): 평균을 돌려준다
print(f"mAP50 (종류별 단순 평균): {np.mean(list(aps.values())):.3f}")
# np.array(목록): 파이썬 목록을 NumPy 배열로 바꿔 돌려준다
weights = np.array([v[0] for v in classes.values()])
print(f"정답 수로 가중 평균했다면: {np.average(list(aps.values()), weights=weights):.3f}")
# bolt  : 정답 300개, AP50 0.698
# nut   : 정답 250개, AP50 0.710
# crack : 정답  20개, AP50 0.426
# mAP50 (종류별 단순 평균): 0.611
# 정답 수로 가중 평균했다면: 0.693
