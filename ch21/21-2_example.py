import numpy as np

def crop_with_margin(img, box, margin=0.1):            # 사진, 박스(xyxy), 여유 비율
    h, w = img.shape[:2]                               # 화면 세로, 가로 크기
    x1, y1, x2, y2 = box
    mx, my = (x2 - x1) * margin, (y2 - y1) * margin    # 가로 여유, 세로 여유 (박스 크기의 10%)
    x1, y1 = max(0, int(x1 - mx)), max(0, int(y1 - my))   # 왼쪽 위: 0보다 작아지지 않게
    x2, y2 = min(w, int(x2 + mx)), min(h, int(y2 + my))   # 오른쪽 아래: 화면 크기를 넘지 않게
    return img[y1:y2, x1:x2], (x1, y1, x2, y2)         # 자른 사진과 실제로 쓴 범위 (세로가 먼저!)

# np.zeros(모양, dtype): 모든 칸이 0인 배열을 만들어 돌려준다
img = np.zeros((480, 640, 3), dtype=np.uint8)          # 640x480 빈 화면
for box in [[200, 150, 300, 250],                      # 가운데 박스
            [5, 3, 105, 103],                          # 왼쪽 위 가장자리에 걸친 박스
            [580, 400, 640, 480]]:                     # 오른쪽 아래 끝에 붙은 박스
    crop, used = crop_with_margin(img, box)
    print(f"박스 {box} -> 자른 범위 {used}, 크기(세로, 가로) {crop.shape[:2]}")
# 박스 [200, 150, 300, 250] -> 자른 범위 (190, 140, 310, 260), 크기(세로, 가로) (120, 120)
# 박스 [5, 3, 105, 103] -> 자른 범위 (0, 0, 115, 113), 크기(세로, 가로) (113, 115)
# 박스 [580, 400, 640, 480] -> 자른 범위 (574, 392, 640, 480), 크기(세로, 가로) (88, 66)
