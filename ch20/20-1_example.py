from collections import deque

loop_ms = [42, 38, 95, 40, 41, 39, 120, 40, 38, 41]      # 한 바퀴마다 걸린 시간(ms)
recent = deque(maxlen=5)                                 # 최근 5개만 기억하는 목록 (넘치면 가장 오래된 값을 버린다)

for i, ms in enumerate(loop_ms, 1):                      # 1번째부터 차례로
    recent.append(ms)                                    # 이번 시간을 기억한다
    fps_now = 1000 / ms                                  # 이번 장의 FPS
    fps_avg = 1000 / (sum(recent) / len(recent))         # 최근 5장 평균 시간으로 계산한 FPS
    print(f"{i:2d}번째: {ms:3d}ms  지금 FPS {fps_now:5.1f}  평균 FPS {fps_avg:5.1f}")
#  1번째:  42ms  지금 FPS  23.8  평균 FPS  23.8
#  2번째:  38ms  지금 FPS  26.3  평균 FPS  25.0
#  3번째:  95ms  지금 FPS  10.5  평균 FPS  17.1
#  4번째:  40ms  지금 FPS  25.0  평균 FPS  18.6
#  5번째:  41ms  지금 FPS  24.4  평균 FPS  19.5
#  6번째:  39ms  지금 FPS  25.6  평균 FPS  19.8
#  7번째: 120ms  지금 FPS   8.3  평균 FPS  14.9
#  8번째:  40ms  지금 FPS  25.0  평균 FPS  17.9
#  9번째:  38ms  지금 FPS  26.3  평균 FPS  18.0
# 10번째:  41ms  지금 FPS  24.4  평균 FPS  18.0
