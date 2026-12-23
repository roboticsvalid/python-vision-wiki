from ultralytics import YOLOE

model = YOLOE("yoloe-26s-seg.pt")
for words in [["cap"], ["bottle cap"], ["red bottle cap"], ["label"], ["green label on a bottle"]]:
    model.set_classes(words)
    scores = model.predict("samples/bottles.png", conf=0.1, verbose=False)[0].boxes.conf.tolist()
    print(f"{words[0]:24s} {len(scores)}개, 점수 {[round(s, 2) for s in sorted(scores, reverse=True)]}")
# cap                      5개, 점수 [0.43, 0.42, 0.42, 0.41, 0.39]
# bottle cap               5개, 점수 [0.74, 0.69, 0.66, 0.65, 0.57]
# red bottle cap           5개, 점수 [0.79, 0.75, 0.73, 0.7, 0.66]
# label                    0개, 점수 []
# green label on a bottle  6개, 점수 [0.45, 0.41, 0.38, 0.38, 0.35, 0.31]
