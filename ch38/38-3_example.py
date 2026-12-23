import cv2
import numpy as np

good = cv2.imread("samples/board_ok.png", cv2.IMREAD_GRAYSCALE).astype(np.float32)
rng = np.random.default_rng(0)
shots = []                                                # 정상 제품을 10번 찍은 셈으로 만든다
for _ in range(10):
    m = cv2.getRotationMatrix2D((640, 480), rng.uniform(-0.05, 0.05), 1)
    m[:, 2] += rng.uniform(-0.7, 0.7, 2)                  # 1픽셀 안쪽의 위치 흔들림
    light = rng.uniform(0.93, 1.07)                       # 밝기 흔들림
    shots.append(cv2.warpAffine(good, m, (1280, 960), borderMode=cv2.BORDER_REPLICATE) * light)
mean, std = np.mean(shots, axis=0), np.std(shots, axis=0)
limit = 4 * std + 12                                      # 자리마다 다른 허용 차이
for name, (x, y) in {"칩 윗면": (320, 330), "칩 다리": (255, 226), "콘덴서 테두리": (930, 300)}.items():
    print(f"{name}: 보통 밝기 {mean[y, x]:.0f}, 허용 차이 ±{limit[y, x]:.0f}")
np.savez("golden.npz", mean=mean, limit=limit)            # 다음부터는 이 파일만 읽는다
# 칩 윗면: 보통 밝기 67, 허용 차이 ±24
# 칩 다리: 보통 밝기 246, 허용 차이 ±54
# 콘덴서 테두리: 보통 밝기 64, 허용 차이 ±37
