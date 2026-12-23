import cv2

gray = cv2.imread("samples/surface.png", cv2.IMREAD_GRAYSCALE)
clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8, 8))   # 늘리는 한계 3, 8x8칸
results = {"원본": gray, "평활화": cv2.equalizeHist(gray), "CLAHE": clahe.apply(gray)}

dents = {"밝은 쪽 찍힘": (160, 640), "가운데 찍힘": (690, 420), "어두운 쪽 찍힘": (1010, 460)}
for name, img in results.items():
    diffs = []
    for x, y in dents.values():
        inside = img[y - 4:y + 5, x - 4:x + 5].mean()         # 찍힌 자리
        around = img[y - 40:y - 20, x - 40:x + 41].mean()     # 바로 위쪽 바탕
        diffs.append(round(float(around - inside)))
    print(f"{name}: 바탕과의 밝기 차이", dict(zip(dents, diffs)))
# 원본: 바탕과의 밝기 차이 {'밝은 쪽 찍힘': 35, '가운데 찍힘': 65, '어두운 쪽 찍힘': 38}
# 평활화: 바탕과의 밝기 차이 {'밝은 쪽 찍힘': 49, '가운데 찍힘': 94, '어두운 쪽 찍힘': 51}
# CLAHE: 바탕과의 밝기 차이 {'밝은 쪽 찍힘': 69, '가운데 찍힘': 103, '어두운 쪽 찍힘': 77}
