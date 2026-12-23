NUM_CLASSES = 3                                              # 종류 0, 1, 2
label_text = """0 0.50 0.50 0.20 0.30
1 0.30 0.40 0.10
2 0.95 0.50 0.20 0.20
3 0.40 0.40 0.10 0.10
1 0.60 abc 0.10 0.10
0 320 240 64 48
2 0.20 0.70 0.002 0.003"""                                   # 검사할 라벨 7줄

def check_line(line, min_size=0.005):                        # 문제가 있으면 이유를, 없으면 None을 돌려준다
    parts = line.split()
    if len(parts) != 5:                                      # 1. 개수
        return f"숫자가 {len(parts)}개다(5개여야 한다)"
    try:
        c, cx, cy, w, h = int(parts[0]), *map(float, parts[1:])   # 2. 숫자로 바꿔 본다
    except ValueError:                                       # 바꾸다 실패하면
        return "숫자로 읽을 수 없는 값이 있다"
    if not 0 <= c < NUM_CLASSES:                             # 3. 종류 번호
        return f"종류 번호({c})가 범위(0~{NUM_CLASSES - 1})를 벗어난다"
    if not all(0 <= v <= 1 for v in (cx, cy, w, h)):         # 4. 0~1 범위
        return "좌표가 0~1을 벗어난다(픽셀 좌표로 저장된 것 같다)"
    if cx - w / 2 < 0 or cx + w / 2 > 1 or cy - h / 2 < 0 or cy + h / 2 > 1:   # 5. 박스 끝이 사진 밖
        return "박스가 사진 밖으로 나간다"
    if w < min_size or h < min_size:                         # 6. 너무 작음
        return "박스가 너무 작다"
    return None

for i, line in enumerate(label_text.splitlines(), start=1):
    problem = check_line(line)
    print(f"{i}번 줄: {problem or '정상'}")
# 1번 줄: 정상
# 2번 줄: 숫자가 4개다(5개여야 한다)
# 3번 줄: 박스가 사진 밖으로 나간다
# 4번 줄: 종류 번호(3)가 범위(0~2)를 벗어난다
# 5번 줄: 숫자로 읽을 수 없는 값이 있다
# 6번 줄: 좌표가 0~1을 벗어난다(픽셀 좌표로 저장된 것 같다)
# 7번 줄: 박스가 너무 작다
