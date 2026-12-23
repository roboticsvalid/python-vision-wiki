import cv2
import numpy as np

# 위, 오른쪽 위, 오른쪽 아래, 아래, 왼쪽 아래, 왼쪽 위, 가운데 (1이면 켜짐)
DIGITS = {"1111110": 0, "0110000": 1, "1101101": 2, "1111001": 3, "0110011": 4,
          "1011011": 5, "1011111": 6, "1110000": 7, "1111111": 8, "1111011": 9}
SPOTS = [(.5, .07), (.9, .27), (.9, .73), (.5, .93), (.1, .73), (.1, .27), (.5, .5)]   # 막대 자리(가로, 세로 비율)

def read_digit(cell):
    """숫자 한 칸의 이진 사진을 받아 숫자를 돌려준다. 모르는 모양이면 None이다."""
    h, w = cell.shape
    bits = ""
    for sx, sy in SPOTS:
        x, y = int(sx * w), int(sy * h)
        spot = cell[max(y - 8, 0):y + 9, max(x - 8, 0):x + 9]
        bits += "1" if spot.mean() > 127 else "0"         # 절반 넘게 밝으면 켜진 막대
    return DIGITS.get(bits)

image = cv2.imread("samples/meter.png")
corners = np.float32([[248, 41], [1155, 231], [1103, 593], [126, 371]])   # 표시창 네 꼭짓점
m = cv2.getPerspectiveTransform(corners, np.float32([[0, 0], [1400, 0], [1400, 560], [0, 560]]))
panel = cv2.warpPerspective(image, m, (1400, 560))        # 정면에서 본 표시창
skew = np.float32([[1, 0.08, -36.8], [0, 1, 0]])          # 오른쪽으로 누운 숫자를 세운다
panel = cv2.warpAffine(panel, skew, (1400, 560))
lit = (panel[:, :, 2] > 150).astype(np.uint8) * 255       # 빨간 불이 켜진 곳

digits = [read_digit(lit[100:460, 110 + i * 300:300 + i * 300]) for i in range(4)]
print("읽은 숫자:", digits)
print("온도:", (digits[0] * 100 + digits[1] * 10 + digits[2]) + digits[3] / 10, "도")
# 읽은 숫자: [0, 7, 2, 4]
# 온도: 72.4 도
