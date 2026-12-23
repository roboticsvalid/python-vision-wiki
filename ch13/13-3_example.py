import cv2
import numpy as np

# np.random.default_rng(씨앗): 난수 생성기를 돌려준다. 씨앗이 같으면 매번 같은 난수가 나온다
rng = np.random.default_rng(2)
# np.zeros(모양, dtype): 모든 칸이 0인 배열을 만들어 돌려준다
part = np.zeros((200, 300), dtype=np.uint8)
# cv2.rectangle(사진, 왼쪽위(x, y), 오른쪽아래(x, y), 색, 두께): 사각형을 그린다. 두께 -1은 속을 채운다
cv2.rectangle(part, (60, 50), (240, 150), 255, -1)                   # 부품 모양
# cv2.circle(사진, 중심(x, y), 반지름, 색, 두께): 원을 그린다. 두께 -1은 속을 채운다
cv2.circle(part, (150, 100), 20, 0, -1)                              # 가운데 구멍

# np.full(모양, 값, dtype): 모든 칸이 같은 값인 배열을 만들어 돌려준다
front = np.full(part.shape, 70, np.uint8)                            # 앞 조명: 어두운 배경
front[part > 0] = 170
for _ in range(12):                                                  # 표면 인쇄·얼룩
    x, y = int(rng.integers(70, 230)), int(rng.integers(60, 140))
    # cv2.putText(사진, 글자, 왼쪽아래(x, y), 글꼴, 크기, 색, 두께): 글자를 그린다(한글은 안 된다)
    cv2.putText(front, "A", (x, y), cv2.FONT_HERSHEY_SIMPLEX, 0.8, 60, 2)
# np.clip(배열, 최소, 최대): 범위를 벗어난 값을 최소·최대로 자른 배열을 돌려준다
front = np.clip(front + rng.normal(0, 8, part.shape), 0, 255).astype(np.uint8)
# np.where(조건, 참일 때 값, 거짓일 때 값): 칸마다 조건에 따라 값을 골라 돌려준다(값을 안 주면 조건이 참인 위치를 돌려준다)
back = np.where(part > 0, 20, 240).astype(np.uint8)                  # 백라이트: 부품은 그림자
back = np.clip(back + rng.normal(0, 8, part.shape), 0, 255).astype(np.uint8)

for name, img, inv in [("앞 조명", front, False), ("백라이트", back, True)]:
    # cv2.threshold(흑백 사진, 기준값, 최댓값, 방식): (실제 기준값, 0·255로 나눈 사진)을 돌려준다
    _, b = cv2.threshold(img, 0, 255, (cv2.THRESH_BINARY_INV if inv else cv2.THRESH_BINARY) + cv2.THRESH_OTSU)
    # cv2.findContours(흑백 사진, 찾는 방식, 저장 방식): (윤곽선 목록, 계층 정보)를 돌려준다
    cs, hier = cv2.findContours(b, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_SIMPLE)
    # cv2.contourArea(윤곽선): 윤곽선이 둘러싼 넓이(픽셀)를 돌려준다
    holes = sum(1 for i in range(len(cs)) if hier[0][i][3] != -1 and cv2.contourArea(cs[i]) > 20)
    print(f"{name}: 덩어리 {sum(1 for h in hier[0] if h[3] == -1)}개, 구멍 {holes}개 (정답 1, 1)")
# 앞 조명: 덩어리 12개, 구멍 6개 (정답 1, 1)
# 백라이트: 덩어리 1개, 구멍 1개 (정답 1, 1)
