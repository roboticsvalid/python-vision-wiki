import glob
import cv2
import numpy as np
from anomaly import score, score_map

held = [score(f"samples/nuts/ok_{i}.jpg") for i in range(30, 40)]        # 기억에 넣지 않은 정상 10장
limit = np.mean(held) + 4 * np.std(held)
print(f"정상 평균 {np.mean(held):.2f}, 흔들림 {np.std(held):.2f} -> 기준 {limit:.2f}")

for kind in ["new", "ng"]:
    files = sorted(glob.glob(f"samples/nuts/{kind}_*.jpg"))
    print(kind, ":", len(files), "장 중 불량 판정", sum(score(p) > limit for p in files), "장")

def heat(path):
    """이상한 자리를 붉게 칠한 사진을 돌려준다."""
    image = cv2.imread(path)
    m = cv2.resize(score_map(path).numpy(), (256, 256), interpolation=cv2.INTER_CUBIC)
    m = np.clip((m - 0.5 * limit) / (0.9 * limit), 0, 1)                 # 모든 사진에 같은 눈금을 쓴다
    color = cv2.applyColorMap((m * 255).astype(np.uint8), cv2.COLORMAP_JET)
    return cv2.addWeighted(image, 0.5, color, 0.5, 0)

cv2.imwrite("heat.jpg", heat(sorted(glob.glob("samples/nuts/ng_*.jpg"))[0]))
# 정상 평균 0.41, 흔들림 0.02 -> 기준 0.49
# new : 10 장 중 불량 판정 0 장
# ng : 8 장 중 불량 판정 8 장
