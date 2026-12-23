import cv2

good = cv2.imread("samples/board_ok.png")                 # 정상 기판
test = cv2.imread("samples/board_ng.png")                 # 검사할 기판
diff = cv2.absdiff(good, test).max(axis=2)                # 세 채널 중 가장 큰 차이
print(f"차이가 40을 넘는 픽셀: {(diff > 40).mean():.1%}")
# 차이가 40을 넘는 픽셀: 17.3%
