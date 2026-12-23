import threading
import time
from camtools import Camera

class LatestCamera:
    """뒤에서 계속 읽으면서 가장 최근 화면 한 장만 갖고 있는다."""
    def __init__(self, camera):
        self.camera, self.frame, self.number, self.running = camera, None, 0, True
        self.lock = threading.Lock()                          # 쓰는 중에 읽지 않도록 하는 자물쇠
        threading.Thread(target=self._read, daemon=True).start()

    def _read(self):
        while self.running:
            frame = self.camera.read()
            with self.lock:
                self.frame, self.number = frame, self.number + 1

    def latest(self):
        """(화면 번호, 화면)을 돌려준다."""
        with self.lock:
            return self.number, self.frame

if __name__ == "__main__":
    cam = LatestCamera(Camera())
    time.sleep(0.5)
    for _ in range(4):
        number, frame = cam.latest()
        print(f"{number}번째 화면을 처리한다")
        time.sleep(0.2)                                       # 모델이 200ms 걸리는 상황을 흉내 낸다
    cam.running = False
# 웹캠이 없어 연습용 영상을 쓴다.
# 10번째 화면을 처리한다
# 15번째 화면을 처리한다
# 20번째 화면을 처리한다
# 25번째 화면을 처리한다
