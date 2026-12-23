import numpy as np

W, center = 640, 320
# np.arange(시작, 끝, 간격): 일정 간격의 숫자 배열을 돌려준다(끝은 포함 안 함)
xs = np.arange(-60, 700, 40)                       # 프레임마다 제품 중심 x (왼쪽→오른쪽 이동)
true_w = 120
# np.clip(배열, 최소, 최대): 범위를 벗어난 값을 최소·최대로 자른 배열을 돌려준다
left, right = np.clip(xs - true_w / 2, 0, W), np.clip(xs + true_w / 2, 0, W)
seen_w = right - left                              # 화면 가장자리에서 잘려 보이는 폭

visible = seen_w > 0
# np.argmin(배열): 가장 작은 값의 위치(번호)를 돌려준다
# np.where(조건, 참일 때 값, 거짓일 때 값): 칸마다 조건에 따라 값을 골라 돌려준다(값을 안 주면 조건이 참인 위치를 돌려준다)
best = np.argmin(np.where(visible, abs(xs - center), 1e9))
print("보이는 프레임의 측정 폭:", seen_w[visible].astype(int).tolist())
print(f"베스트 프레임: 중심 x={xs[best]}, 폭 {seen_w[best]:.0f} (실제 {true_w})")
# np.sum(배열): 합계를 돌려준다
print("폭 110 미만을 NG로 할 때, 매 프레임 판정 NG 횟수:", int(np.sum(seen_w[visible] < 110)), "/ 베스트 프레임 판정:", "NG" if seen_w[best] < 110 else "OK")
# 보이는 프레임의 측정 폭: [40, 80, 120, 120, 120, 120, 120, 120, 120, 120, 120, 120, 120, 120, 120, 120, 80, 40]
# 베스트 프레임: 중심 x=300, 폭 120 (실제 120)
# 폭 110 미만을 NG로 할 때, 매 프레임 판정 NG 횟수: 4 / 베스트 프레임 판정: OK
