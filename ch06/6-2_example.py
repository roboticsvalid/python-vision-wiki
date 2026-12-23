import cv2
import numpy as np

# np.random.default_rng(씨앗): 난수 생성기를 돌려준다. 씨앗이 같으면 매번 같은 난수가 나온다
rng = np.random.default_rng(0)
# np.zeros(모양, dtype): 모든 칸이 0인 배열을 만들어 돌려준다
truth = np.zeros((200, 300), dtype=np.uint8)
truth[50:150, 80:220] = 255                                      # 박스 하나
noisy = truth.copy()
noisy[rng.random(truth.shape) < 0.02] = 255                      # 벨트 얼룩 2%

# cv2.getStructuringElement(모양, (가로, 세로)): 모폴로지에 쓸 커널(도장 모양)을 돌려준다
k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
# cv2.erode(사진, 커널): 흰 영역을 깎아 낸 사진을 돌려준다(침식)
# cv2.morphologyEx(사진, 연산 종류, 커널): 열기·닫기 같은 모폴로지 연산을 한 사진을 돌려준다
for name, img in [("원본", noisy), ("침식만", cv2.erode(noisy, k)), ("열기", cv2.morphologyEx(noisy, cv2.MORPH_OPEN, k))]:
    # cv2.connectedComponents(흑백 사진): (덩어리 수, 덩어리 번호 사진)을 돌려준다(배경도 1개로 센다)
    blobs = cv2.connectedComponents(img)[0] - 1
    # cv2.countNonZero(흑백 사진): 0이 아닌 픽셀 수를 돌려준다
    print(f"{name:4s}: 덩어리 {blobs:4d}개, 넓이 {cv2.countNonZero(img):6d} (정답 넓이 {cv2.countNonZero(truth)})")
# 원본  : 덩어리  805개, 넓이  14887 (정답 넓이 14000)
# 침식만 : 덩어리    1개, 넓이  13061 (정답 넓이 14000)
# 열기  : 덩어리    1개, 넓이  13997 (정답 넓이 14000)
