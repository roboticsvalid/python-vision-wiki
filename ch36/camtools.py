"""camtools.py: 웹캠 화면을 한 장씩 꺼내 주는 도구. 예제 파일과 같은 폴더에 두고 쓴다.

    from camtools import Camera
    cam = Camera()
    for frame in cam:              # q를 누르면 끝난다
        cv2.imshow("camera", frame)

cam.key에는 방금 누른 키가 들어 있다. 웹캠이 없으면 부품이 지나가는 연습용 영상이 나온다."""
import os
import time
from urllib.request import urlretrieve

import cv2
import numpy as np

STREET = "https://raw.githubusercontent.com/roboticsvalid/python-vision-wiki/main/street.jpg"   # 가상으로 만든 거리 사진


class Camera:
    def __init__(self, index=0, photo=None):
        """index: 카메라 번호, photo: 웹캠이 없을 때 쓸 사진(street는 거리, board는 체커보드)"""
        self.key, self.t, self.photo = -1, 0, None
        self.cap = cv2.VideoCapture(index)
        self.real = self.cap.isOpened()
        if not self.real:
            print("웹캠이 없어 연습용 영상을 쓴다.")
            if photo == "street":
                photo = "street.jpg"
                if not os.path.exists(photo):
                    urlretrieve(STREET, photo)
            if photo == "board":
                self.photo = self._board()
            elif photo:
                self.photo = cv2.imread(photo)

    def read(self):
        """화면 한 장을 돌려준다. 카메라가 끊기면 None을 돌려준다."""
        if self.real:
            ok, frame = self.cap.read()
            return frame if ok else None
        time.sleep(1 / 30)
        self.t += 1
        return self._photo() if self.photo is not None else self._belt()

    def _photo(self):
        """사진을 조금씩 돌리고 흔들어 영상처럼 만든다."""
        h, w = self.photo.shape[:2]
        m = cv2.getRotationMatrix2D((w / 2, h / 2), 4 * np.sin(self.t / 20), 1 + 0.04 * np.sin(self.t / 13))
        m[0, 2] += 8 * np.sin(self.t / 15)
        return cv2.warpAffine(self.photo, m, (w, h), borderMode=cv2.BORDER_REPLICATE)

    def _board(self):
        """안쪽 코너가 가로 9개, 세로 6개인 체커보드를 그린다."""
        cells = np.indices((7, 10)).sum(axis=0) % 2 * 255
        board = np.kron(cells, np.ones((48, 48))).astype(np.uint8)
        return cv2.cvtColor(cv2.copyMakeBorder(board, 72, 72, 80, 80, cv2.BORDER_CONSTANT, value=255), cv2.COLOR_GRAY2BGR)

    def _belt(self):
        """컨베이어 위로 빨간 원, 파란 사각형, 초록 사각형이 지나가는 장면을 그린다."""
        f = np.full((480, 640, 3), 110, np.uint8)
        cv2.rectangle(f, (0, 150), (640, 330), (70, 70, 70), -1)
        x = (self.t * 4) % 1040 - 100
        cv2.circle(f, (x, 240), 35, (40, 40, 220), -1)
        cv2.rectangle(f, (x - 230, 210), (x - 170, 270), (220, 120, 30), -1)
        cv2.rectangle(f, (x - 380, 215), (x - 330, 265), (60, 200, 60), -1)
        noise = np.random.default_rng(self.t).integers(-6, 7, f.shape)
        return np.clip(f.astype(np.int16) + noise, 0, 255).astype(np.uint8)

    def __iter__(self):
        """화면을 한 장씩 넘겨준다. q를 누르거나 카메라가 끊기면 정리하고 끝낸다."""
        while True:
            self.key = cv2.waitKey(1) & 0xFF
            frame = self.read()
            if frame is None or self.key == ord("q"):
                break
            yield frame
        self.cap.release()
        cv2.destroyAllWindows()
