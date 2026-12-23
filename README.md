# 로보틱스 실무에 바로 쓰는 Python Vision (온라인 요약판) — 예제 코드

위키독스 [『로보틱스 실무에 바로 쓰는 Python Vision』](https://wikidocs.net/book/22702)(은지원 지음)의 예제 저장소입니다. 종이책 예제는 아래 "함께 보기"의 저장소에 따로 있습니다.

## 받아서 실행하기

1. 이 화면의 초록색 **Code 버튼 → Download ZIP**을 누르고 압축을 푼다. 또는 `git clone https://github.com/roboticsvalid/python-vision-wiki.git`
2. 압축을 푼 폴더를 **통째로** VS Code에서 연다.
3. 라이브러리를 설치한다: `pip install ultralytics opencv-python numpy matplotlib`
4. 예제를 실행한다: `python ch35/35-1_example.py`

## 폴더

| 이름 | 내용 |
| --- | --- |
| `ch00` ~ `ch48` | 장별 예제. 폴더 번호가 온라인판의 장 번호이고, 파일 이름은 절 번호를 따른다 |
| `samples/` | 연습 사진과 영상, 미리 학습한 부품 검출 모델 (33장부터 쓴다) |
| `images/` | 온라인판 본문에 나오는 그림 |
| `camtools.py`, `street.jpg` | 예제가 불러 쓰는 카메라 도구와 거리 사진 |

## 함께 보기

- 종이책 『로보틱스 실무에 바로 쓰는 파이썬 OpenCV』: [opencv-book](https://github.com/roboticsvalid/opencv-book)
- 종이책 『로보틱스 실무에 바로 쓰는 파이썬 YOLO』: [yolo-book](https://github.com/roboticsvalid/yolo-book)
- 종이책 『로보틱스 실무에 바로 쓰는 ROS2』: [ros2-book](https://github.com/roboticsvalid/ros2-book)

## 저작권

- 저자: 은지원 (로보틱스밸리드) · [roboticsvalid.com](https://roboticsvalid.com)
- 글과 그림은 CC BY-NC-ND를 따른다.
- `samples`와 `street.jpg`는 3D로 만든 가상 장면이며 실제 사람이나 장소가 아니다. 예제 실습에 자유롭게 써도 된다. 거리 사진의 인체 모델은 MakeHuman(CC0)이다.
- `samples`의 `.pt`, `.onnx` 모델은 Ultralytics YOLO26으로 학습해 AGPL-3.0을 따른다.
