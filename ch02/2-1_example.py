import cv2
import numpy as np

# ===== 웹캠 있음·없음 선택 (0장 0-5 참고) =====
USE_CAMERA = True    # 웹캠이 없으면 False로 바꾼다
FAKE_IMAGE = None    # 웹캠이 없을 때 쓸 사진 경로. None이면 코드로 그린 컨베이어 장면을 쓴다

class FakeCamera:
    """웹캠 대신 쓰는 가짜 카메라. cv2.VideoCapture처럼 read, isOpened, get, set, release를 쓸 수 있다."""
    def __init__(self, image_path=None):
        self.t = 0                                                  # 지금까지 만든 프레임 수
        self.base = cv2.imread(str(image_path)) if image_path else None   # 쓸 사진이 있으면 읽어 둔다
    def isOpened(self):
        """항상 True(열림)를 돌려준다."""
        return True
    def read(self):
        """(True, 컬러 사진)을 돌려준다. 부를 때마다 장면이 조금씩 움직인다."""
        import time
        time.sleep(1 / 30)                                          # 실제 카메라처럼 1초에 30장 정도
        self.t += 1
        if self.base is not None:                                   # 사진을 쓰면 조금씩 돌리고 흔든다
            h, w = self.base.shape[:2]
            m = cv2.getRotationMatrix2D((w / 2, h / 2), 4 * np.sin(self.t / 20), 1 + 0.04 * np.sin(self.t / 13))
            m[0, 2] += 8 * np.sin(self.t / 15)                      # 좌우로도 살짝 움직인다
            return True, cv2.warpAffine(self.base, m, (w, h), borderMode=cv2.BORDER_REPLICATE)
        f = np.full((480, 640, 3), 110, np.uint8)                   # 회색 바닥
        cv2.rectangle(f, (0, 150), (640, 330), (70, 70, 70), -1)    # 어두운 컨베이어 벨트
        x = (self.t * 4) % 1040 - 100                               # 물체가 왼쪽에서 오른쪽으로 흐른다
        cv2.circle(f, (x, 240), 35, (40, 40, 220), -1)                         # 빨간 원
        cv2.rectangle(f, (x - 230, 210), (x - 170, 270), (220, 120, 30), -1)   # 파란 사각형
        cv2.rectangle(f, (x - 380, 215), (x - 330, 265), (60, 200, 60), -1)    # 초록 사각형
        noise = np.random.default_rng(self.t).integers(-6, 7, f.shape)         # 카메라 같은 약한 잡티
        return True, np.clip(f.astype(np.int16) + noise, 0, 255).astype(np.uint8)
    def get(self, prop):
        """해상도·FPS를 물으면 가짜 값을, 그 밖에는 0을 돌려준다."""
        h, w = (480, 640) if self.base is None else self.base.shape[:2]
        return {cv2.CAP_PROP_FRAME_WIDTH: w, cv2.CAP_PROP_FRAME_HEIGHT: h, cv2.CAP_PROP_FPS: 30}.get(prop, 0)
    def set(self, prop, value):
        """설정은 바꾸지 않고 False(적용 안 됨)를 돌려준다."""
        return False
    def release(self):
        """놓아 줄 것이 없어서 아무 일도 하지 않는다."""

def open_camera(index=0):
    """웹캠을 열어 돌려준다. USE_CAMERA가 False이거나 웹캠이 안 열리면 FakeCamera를 돌려준다."""
    if USE_CAMERA:
        cap = cv2.VideoCapture(index)
        if cap.isOpened():
            return cap
        print("웹캠을 열 수 없어 가짜 영상으로 진행한다.")
    return FakeCamera(FAKE_IMAGE)
# ===== 여기까지는 모든 웹캠 예제에 같은 코드다 =====

cap = open_camera(0)
if not cap.isOpened():
    print("카메라를 열 수 없다. 번호를 1로 바꿔 보거나 연결을 확인한다.")
    raise SystemExit

frames = 0
while True:
    ok, frame = cap.read()
    if not ok:                                     # 케이블 빠짐, 카메라 오류
        print("프레임을 읽지 못했다.")
        break
    # cv2.cvtColor(사진, 변환 방식): 색 표현(BGR, 흑백, HSV 등)을 바꾼 새 사진을 돌려준다
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)  # ← 이 자리에 검사 처리가 들어간다
    # cv2.imshow(창 이름, 사진): 창에 사진을 띄운다
    cv2.imshow("camera", frame)
    frames += 1
    # cv2.waitKey(ms): 그 시간 동안 키를 기다려 누른 키 번호를 돌려준다. 이게 있어야 창이 그려진다
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

print("처리한 프레임:", frames, " 마지막 평균 밝기:", round(float(gray.mean()), 1) if frames else None)
cap.release()
# cv2.destroyAllWindows(): 열어 둔 창을 모두 닫는다
cv2.destroyAllWindows()
