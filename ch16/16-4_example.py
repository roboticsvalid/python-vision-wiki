import time
import cv2
import numpy as np

# np.random.default_rng(씨앗): 난수 생성기를 돌려준다. 씨앗이 같으면 매번 같은 난수가 나온다
rng = np.random.default_rng(0)
frame = rng.integers(0, 255, (1080, 1920, 3), dtype=np.uint8)
times = {"전처리": [], "검출": [], "전체": []}
for _ in range(20):
    # time.perf_counter(): 시간 재기용 현재 시각(초)을 돌려준다. 두 번 재서 빼면 걸린 시간
    t0 = time.perf_counter()
    # cv2.GaussianBlur(사진, (커널 가로, 세로), 0): 가운데에 무게를 더 둔 평균으로 흐리게 한 사진을 돌려준다
    # cv2.cvtColor(사진, 변환 방식): 색 표현(BGR, 흑백, HSV 등)을 바꾼 새 사진을 돌려준다
    gray = cv2.GaussianBlur(cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY), (5, 5), 0)
    # cv2.threshold(흑백 사진, 기준값, 최댓값, 방식): (실제 기준값, 0·255로 나눈 사진)을 돌려준다
    binary = cv2.threshold(gray, 128, 255, cv2.THRESH_BINARY)[1]
    t1 = time.perf_counter()
    # cv2.findContours(흑백 사진, 찾는 방식, 저장 방식): (윤곽선 목록, 계층 정보)를 돌려준다
    cs = cv2.findContours(binary, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)[0]
    t2 = time.perf_counter()
    times["전처리"].append((t1 - t0) * 1000)
    times["검출"].append((t2 - t1) * 1000)
    times["전체"].append((t2 - t0) * 1000)
for k, v in times.items():
    # np.mean(배열): 평균을 돌려준다
    # np.max(배열): 가장 큰 값을 돌려준다
    print(f"{k}: 평균 {np.mean(v):.1f}ms, 최대 {np.max(v):.1f}ms")
print("33ms 안에 들어오는가:", np.max(times["전체"]) < 33)
# 예: 전처리: 평균 2.3ms, 최대 4.5ms   (컴퓨터마다 다름)
# 예: 검출: 평균 32.1ms, 최대 34.2ms
# 예: 전체: 평균 34.4ms, 최대 37.9ms
# 예: 33ms 안에 들어오는가: False
