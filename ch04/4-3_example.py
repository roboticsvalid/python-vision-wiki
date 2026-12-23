import cv2
import numpy as np

h, w = 120, 400
# np.tile(배열, 반복 수): 배열을 바둑판처럼 반복해 붙여 돌려준다
# np.linspace(시작, 끝, 개수): 시작~끝을 같은 간격으로 나눈 숫자 배열을 돌려준다
light = np.tile(np.linspace(230, 70, w), (h, 1))                   # 왼쪽 밝고 오른쪽 어두움
# np.zeros(모양, dtype): 모든 칸이 0인 배열을 만들어 돌려준다
text = np.zeros((h, w), dtype=np.uint8)
# cv2.putText(사진, 글자, 왼쪽아래(x, y), 글꼴, 크기, 색, 두께): 글자를 그린다(한글은 안 된다)
cv2.putText(text, "LOT 2611 A", (10, 80), cv2.FONT_HERSHEY_SIMPLEX, 1.6, 255, 4)
# np.clip(배열, 최소, 최대): 범위를 벗어난 값을 최소·최대로 자른 배열을 돌려준다
img = np.clip(light - (text > 0) * 60, 0, 255).astype(np.uint8)    # 글자는 주변보다 60 어두움

# cv2.threshold(흑백 사진, 기준값, 최댓값, 방식): (실제 기준값, 0·255로 나눈 사진)을 돌려준다
_, otsu = cv2.threshold(img, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
# cv2.adaptiveThreshold(흑백 사진, 최댓값, 방식, 종류, 칸 크기, 빼는 값): 동네마다 기준값을 따로 정해 이진화한 사진을 돌려준다
adap = cv2.adaptiveThreshold(img, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY_INV, 31, 15)
truth = text > 0
for name, b in [("오츠", otsu), ("적응형", adap)]:
    hit = (b > 0) & truth
    false = (b > 0) & ~truth
    print(f"{name:3s}: 글자 픽셀 찾은 비율 {hit.sum() / truth.sum():4.0%}, 글자 아닌데 흰색 {false.sum():6d}픽셀")
# 오츠 : 글자 픽셀 찾은 비율  82%, 글자 아닌데 흰색  22474픽셀
# 적응형: 글자 픽셀 찾은 비율 100%, 글자 아닌데 흰색      0픽셀
