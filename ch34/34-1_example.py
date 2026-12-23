import cv2

board = cv2.imread("samples/board_ok.png")
part = cv2.imread("samples/resistor.png")                       # 저항 하나만 잘라 둔 견본
h, w = part.shape[:2]

score = cv2.matchTemplate(board, part, cv2.TM_CCOEFF_NORMED)    # 자리마다 닮은 정도
_, best, _, pos = cv2.minMaxLoc(score)                          # 가장 닮은 점수와 자리
print(f"가장 닮은 곳: {pos}, 점수 {best:.2f}")
print("0.8을 넘은 자리:", int((score > 0.8).sum()), "곳")
# 가장 닮은 곳: (554, 590), 점수 1.00
# 0.8을 넘은 자리: 96 곳
