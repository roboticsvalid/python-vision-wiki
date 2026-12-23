import cv2

image = cv2.imread("samples/boxes.png")

ok, texts, points, _ = cv2.QRCodeDetector().detectAndDecodeMulti(image)
for text, p in zip(texts, points if ok else []):
    print("QR  ", tuple(p[0].astype(int).tolist()), text or "(찾았지만 읽지 못함)")

ok, codes, points, _ = cv2.barcode.BarcodeDetector().detectAndDecodeMulti(image)
for code, p in zip(codes, points if ok else []):
    print("EAN ", tuple(p[0].astype(int).tolist()), code or "(찾았지만 읽지 못함)")
# QR   (703, 589) LOT-2612-0457;PUMP-A3;QTY=24
# EAN  (473, 727) 8801234567893
# EAN  (953, 530) 8809876543213
