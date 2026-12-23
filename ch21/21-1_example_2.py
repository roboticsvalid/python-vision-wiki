from ultralytics import YOLO

model = YOLO("yolo26n-cls.pt")                                          # 분류 모델 (처음엔 내려받는다)
STREET = "https://raw.githubusercontent.com/roboticsvalid/python-vision-wiki/main/street.jpg"    # 가상으로 만든 거리 사진
r = model(STREET, verbose=False)[0]   # 예시 사진을 분류한다

print("top-1:", r.names[r.probs.top1], f"{float(r.probs.top1conf):.2f}")          # 1등 이름과 확률
for i, p in zip(r.probs.top5, r.probs.top5conf.cpu().numpy()):                    # 상위 5개를 차례로
    print(f"  {r.names[i]:15s} {p:.2f}")
# 예: top-1: minivan 0.23
# 예:   minivan         0.23
# 예:   cash_machine    0.10
# 예:   moving_van      0.07
# 예:   mobile_home     0.05
# 예:   streetcar       0.05
