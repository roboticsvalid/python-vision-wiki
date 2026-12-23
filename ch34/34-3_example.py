import cv2
import numpy as np

label = cv2.imread("samples/label.png")                       # 똑바로 찍은 라벨 견본
scene = cv2.imread("samples/boxes.png")                       # 창고에서 찍은 사진
orb = cv2.ORB_create(3000)                                    # 특징점을 3000개까지 뽑는다
kp1, des1 = orb.detectAndCompute(label, None)
kp2, des2 = orb.detectAndCompute(scene, None)

pairs = cv2.BFMatcher(cv2.NORM_HAMMING).knnMatch(des1, des2, k=2)   # 점마다 가장 닮은 두 후보
good = [a for a, b in pairs if a.distance < 0.75 * b.distance]      # 1등이 2등보다 확실히 닮은 것만
src = np.float32([kp1[m.queryIdx].pt for m in good])
dst = np.float32([kp2[m.trainIdx].pt for m in good])
H, ok = cv2.findHomography(src, dst, cv2.RANSAC, 5.0)         # 견본 → 사진 변환
print(f"짝 {len(good)}개 중 {int(ok.sum())}개가 같은 변환을 따른다")

h, w = label.shape[:2]
corners = cv2.perspectiveTransform(np.float32([[[0, 0], [w, 0], [w, h], [0, h]]]), H)[0]
print("라벨의 네 꼭짓점:", corners.round().astype(int).tolist())
flat = cv2.warpPerspective(scene, np.linalg.inv(H), (w, h))   # 거꾸로 변환하면 똑바로 펴진다
cv2.imwrite("label_flat.png", flat)
# 짝 377개 중 342개가 같은 변환을 따른다
# 라벨의 네 꼭짓점: [[455, 530], [839, 500], [831, 736], [462, 778]]
