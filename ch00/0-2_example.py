def judge(area):
    """면적(픽셀 수)을 받아서 'OK' 또는 'NG' 글자를 돌려준다."""
    if area >= 100:          # 면적이 100 이상이면
        return "OK"          # 정상
    return "NG"              # 아니면 불량

for a in [150, 80, 100]:     # 면적 세 개를 차례로 검사한다
    print(a, "->", judge(a))
# 150 -> OK
# 80 -> NG
# 100 -> OK
