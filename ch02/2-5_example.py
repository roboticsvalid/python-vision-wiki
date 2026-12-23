import cv2
import numpy as np

points = []

def on_mouse(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:          # 왼쪽 버튼을 누른 순간
        points.append((x, y))

# np.full(모양, 값, dtype): 모든 칸이 같은 값인 배열을 만들어 돌려준다
img = np.full((240, 320, 3), 50, dtype=np.uint8)
# cv2.namedWindow(창 이름): 창을 미리 만든다(슬라이더·마우스를 붙일 때)
cv2.namedWindow("click")
# cv2.setMouseCallback(창, 함수): 그 창에서 마우스를 쓸 때마다 함수를 부르게 한다
cv2.setMouseCallback("click", on_mouse)
while True:
    view = img.copy()
    for p in points:
        # cv2.circle(사진, 중심(x, y), 반지름, 색, 두께): 원을 그린다. 두께 -1은 속을 채운다
        cv2.circle(view, p, 5, (0, 0, 255), -1)
    if len(points) >= 2:
        # cv2.rectangle(사진, 왼쪽위(x, y), 오른쪽아래(x, y), 색, 두께): 사각형을 그린다. 두께 -1은 속을 채운다
        cv2.rectangle(view, points[0], points[1], (0, 255, 0), 2)
    # cv2.imshow(창 이름, 사진): 창에 사진을 띄운다
    cv2.imshow("click", view)
    # cv2.waitKey(ms): 그 시간 동안 키를 기다려 누른 키 번호를 돌려준다. 이게 있어야 창이 그려진다
    key = cv2.waitKey(20) & 0xFF
    if key == ord("c"):
        points.clear()
    elif key == ord("q"):
        break
# cv2.destroyAllWindows(): 열어 둔 창을 모두 닫는다
cv2.destroyAllWindows()
print("찍은 점:", points[:2], "-> 이 두 점이 검사 영역의 모서리가 된다")
