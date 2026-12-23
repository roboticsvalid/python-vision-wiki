import cv2
import numpy as np

# np.random.default_rng(씨앗): 난수 생성기를 돌려준다. 씨앗이 같으면 매번 같은 난수가 나온다
rng = np.random.default_rng(2)
# np.zeros(모양, dtype): 모든 칸이 0인 배열을 만들어 돌려준다
truth = np.zeros((200, 300), dtype=np.uint8)
truth[50:150, 80:220] = 255
img = truth.copy()
r = rng.random(truth.shape)
img[(r < 0.05) & (truth == 0)] = 255                             # 배경 잡점
img[(r < 0.05) & (truth > 0)] = 0                                # 물체 구멍

# cv2.getStructuringElement(모양, (가로, 세로)): 모폴로지에 쓸 커널(도장 모양)을 돌려준다
k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
# cv2.morphologyEx(사진, 연산 종류, 커널): 열기·닫기 같은 모폴로지 연산을 한 사진을 돌려준다
oc = cv2.morphologyEx(cv2.morphologyEx(img, cv2.MORPH_OPEN, k), cv2.MORPH_CLOSE, k)
co = cv2.morphologyEx(cv2.morphologyEx(img, cv2.MORPH_CLOSE, k), cv2.MORPH_OPEN, k)
for name, out in [("열기→닫기", oc), ("닫기→열기", co)]:
    # cv2.connectedComponents(흑백 사진): (덩어리 수, 덩어리 번호 사진)을 돌려준다(배경도 1개로 센다)
    # cv2.countNonZero(흑백 사진): 0이 아닌 픽셀 수를 돌려준다
    # cv2.bitwise_xor(a, b): 둘이 서로 다른 곳만 켠 사진을 돌려준다
    print(f"{name}: 덩어리 {cv2.connectedComponents(out)[0] - 1}개, 정답과 다른 픽셀 {cv2.countNonZero(cv2.bitwise_xor(out, truth))}")
# 열기→닫기: 덩어리 1개, 정답과 다른 픽셀 510
# 닫기→열기: 덩어리 19개, 정답과 다른 픽셀 1071
