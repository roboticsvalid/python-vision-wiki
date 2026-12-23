from pathlib import Path
from ultralytics import YOLOE

WORDS = {"bottle": 0, "red bottle cap": 1}                    # 찾을 말: 내 데이터의 종류 번호
model = YOLOE("yoloe-26s-seg.pt")
model.set_classes(list(WORDS))
out = Path("auto_labels")
out.mkdir(exist_ok=True)

for path in [Path("samples/bottles.png")]:                    # 폴더의 사진 목록으로 바꿔 쓴다
    r = model.predict(str(path), conf=0.3, verbose=False)[0]
    lines, unsure = [], 0
    for (x, y, w, h), c, s in zip(r.boxes.xywhn.tolist(), r.boxes.cls.tolist(), r.boxes.conf.tolist()):
        lines.append(f"{WORDS[r.names[int(c)]]} {x:.5f} {y:.5f} {w:.5f} {h:.5f}")
        unsure += s < 0.5                                     # 자신 없는 박스가 있으면 사람이 본다
    (out / f"{path.stem}.txt").write_text("\n".join(lines))
    print(path.name, "박스", len(lines), "개,", "사람 확인 필요" if unsure else "자동 통과")
# bottles.png 박스 11 개, 자동 통과
