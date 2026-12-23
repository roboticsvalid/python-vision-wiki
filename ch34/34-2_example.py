import cv2

board = cv2.imread("samples/board_ng.png")                 # 살짝 돌아가 놓인 다른 기판
part = cv2.imread("samples/board_ok.png")[180:460, 190:450]   # 왼쪽 위 칩(U1)을 견본으로 쓴다
h, w = part.shape[:2]

best = (0, 0, None)                                        # (점수, 각도, 자리)
for angle in range(-10, 11):                               # -10도부터 10도까지 1도씩
    m = cv2.getRotationMatrix2D((w / 2, h / 2), angle, 1.0)
    turned = cv2.warpAffine(part, m, (w, h), borderMode=cv2.BORDER_REPLICATE)
    score = cv2.matchTemplate(board, turned[20:-20, 20:-20], cv2.TM_CCOEFF_NORMED)
    _, s, _, pos = cv2.minMaxLoc(score)
    if angle % 5 == 0:
        print(f"{angle:4d}도: 점수 {s:.2f}")
    if s > best[0]:
        best = (s, angle, pos)
print(f"가장 닮은 각도 {best[1]}도, 점수 {best[0]:.2f}")
#  -10도: 점수 0.47
#   -5도: 점수 0.53
#    0도: 점수 0.55
#    5도: 점수 0.59
#   10도: 점수 0.54
# 가장 닮은 각도 3도, 점수 0.95
