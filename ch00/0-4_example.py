import numpy as np
import matplotlib.pyplot as plt

plt.rcParams["font.family"] = "Malgun Gothic"   # 한글 글꼴 (Mac은 "AppleGothic")
plt.rcParams["axes.unicode_minus"] = False       # 마이너스 기호 깨짐 방지

img = np.zeros((60, 80), dtype=np.uint8)         # 세로 60, 가로 80 검은 사진
img[20:40, 30:50] = 255                          # 가운데에 흰 사각형
plt.imshow(img, cmap="gray")                     # 흑백으로 그린다
plt.title("가운데 흰 사각형")
plt.savefig("square.png")                        # 파일로 저장한다
print("square.png 저장")
# square.png 저장
