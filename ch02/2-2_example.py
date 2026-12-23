import time
import cv2
import numpy as np

FPS = 30
budget_ms = 1000 / FPS
# np.random.default_rng(씨앗): 난수 생성기를 돌려준다. 씨앗이 같으면 매번 같은 난수가 나온다
rng = np.random.default_rng(0)
frame = rng.integers(0, 256, (720, 1280), dtype=np.uint8)

# cv2.GaussianBlur(사진, (커널 가로, 세로), 0): 가운데에 무게를 더 둔 평균으로 흐리게 한 사진을 돌려준다
for name, work in [("블러 하나", lambda f: cv2.GaussianBlur(f, (5, 5), 0)),
                   ("큰 블러 10번", lambda f: [cv2.GaussianBlur(f, (31, 31), 0) for _ in range(10)])]:
    # time.perf_counter(): 시간 재기용 현재 시각(초)을 돌려준다. 두 번 재서 빼면 걸린 시간
    t0 = time.perf_counter()
    work(frame)
    ms = (time.perf_counter() - t0) * 1000
    print(f"{name}: {ms:.1f}ms (예산 {budget_ms:.1f}ms) -> {'여유 있음' if ms < budget_ms else '카메라를 못 따라감'}")
# 예: 블러 하나: 2.1ms (예산 33.3ms) -> 여유 있음
# 예: 큰 블러 10번: 120.4ms (예산 33.3ms) -> 카메라를 못 따라감  (컴퓨터마다 다름)
