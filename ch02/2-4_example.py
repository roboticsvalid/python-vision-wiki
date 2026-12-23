import cv2
import numpy as np

# np.full(모양, 값, dtype): 모든 칸이 같은 값인 배열을 만들어 돌려준다
frame = np.full((240, 400, 3), 60, dtype=np.uint8)
parts = [((60, 120), True), ((200, 120), False), ((340, 120), True)]     # (위치, 정상 여부)
for (x, y), ok in parts:
    # cv2.circle(사진, 중심(x, y), 반지름, 색, 두께): 원을 그린다. 두께 -1은 속을 채운다
    cv2.circle(frame, (x, y), 30, (200, 200, 200), -1)
    color = (0, 200, 0) if ok else (0, 0, 255)
    # cv2.rectangle(사진, 왼쪽위(x, y), 오른쪽아래(x, y), 색, 두께): 사각형을 그린다. 두께 -1은 속을 채운다
    cv2.rectangle(frame, (x - 38, y - 38), (x + 38, y + 38), color, 2)
    # cv2.putText(사진, 글자, 왼쪽아래(x, y), 글꼴, 크기, 색, 두께): 글자를 그린다(한글은 안 된다)
    cv2.putText(frame, "OK" if ok else "NG", (x - 15, y - 45), cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)

ng = sum(1 for _, ok in parts if not ok)
cv2.putText(frame, f"total {len(parts)}  NG {ng}", (10, 230), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 0), 2)
# cv2.imwrite(파일 이름, 사진): 사진을 파일로 저장하고 성공 여부를 돌려준다
cv2.imwrite("result_view.png", frame)
print("저장: result_view.png, 불량", ng, "개 표시")
# 저장: result_view.png, 불량 1 개 표시
