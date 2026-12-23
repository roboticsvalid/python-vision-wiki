import numpy as np

# 반사형 적외선 근접센서의 출력 기록: 물체가 앞에 있으면 0, 없으면 1이다.
# np.arange(시작, 끝, 간격): 일정 간격의 숫자 배열을 돌려준다(끝은 포함 안 함)
t_ms = np.arange(0, 1000, 5)                                  # 5ms마다 읽은 시각
# np.ones_like(배열): 같은 모양·자료형의 1 배열을 돌려준다
out = np.ones_like(t_ms)
for start, end in [(120, 260), (480, 610), (800, 905)]:       # 물체 세 개가 지나간 구간
    out[(t_ms >= start) & (t_ms < end)] = 0

# np.where(조건, 참일 때 값, 거짓일 때 값): 칸마다 조건에 따라 값을 골라 돌려준다(값을 안 주면 조건이 참인 위치를 돌려준다)
arrive = np.where((out[:-1] == 1) & (out[1:] == 0))[0] + 1    # 1에서 0으로 바뀐 순간 = 물체 도착
belt_mm_s, sensor_to_cam_mm = 200, 30                         # 벨트 속도, 센서에서 화면 중앙까지 거리
delay_ms = sensor_to_cam_mm / belt_mm_s * 1000
for i in arrive:
    print(f"물체 감지 {t_ms[i]}ms -> 촬영 {t_ms[i] + delay_ms:.0f}ms")
print("감지 상태(0)인 기록 수:", int((out == 0).sum()), "/ 물체 수:", len(arrive))
# 물체 감지 120ms -> 촬영 270ms
# 물체 감지 480ms -> 촬영 630ms
# 물체 감지 800ms -> 촬영 950ms
# 감지 상태(0)인 기록 수: 75 / 물체 수: 3
