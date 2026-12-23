def check_label(lines, n_classes):                      # 라벨 줄 목록을 검사해 오류 문장 목록을 돌려준다
    errors = []
    for i, line in enumerate(lines, 1):                 # i: 1부터 세는 줄 번호
        vals = line.split()
        if len(vals) != 5:                              # 숫자가 5개가 아니면
            errors.append(f"{i}번째 줄: 값이 {len(vals)}개(5개여야 함)")
            continue                                    # 나머지 검사는 건너뛴다
        cls = vals[0]
        if not cls.isdigit() or int(cls) >= n_classes:  # 종류 번호가 정수가 아니거나 범위 밖이면
            errors.append(f"{i}번째 줄: 종류 번호({cls})가 범위 밖")
        nums = [float(v) for v in vals[1:]]             # 나머지 4개는 소수
        if any(v < 0 or v > 1 for v in nums):           # 0~1을 벗어난 값이 하나라도 있으면
            errors.append(f"{i}번째 줄: 0~1을 벗어난 값 {nums}")
        if nums[2] <= 0 or nums[3] <= 0:                # 가로나 세로가 0 이하면
            errors.append(f"{i}번째 줄: 크기가 0 이하")
    return errors

files = {                                               # 검사할 라벨 파일 세 개의 내용
    "a.txt": ["0 0.5 0.5 0.2 0.2", "2 0.3 0.3 0.1 0.1"],
    "b.txt": ["3 0.5 0.5 0.2 0.2", "1 0.5 0.5 0.2"],
    "c.txt": ["1 1.2 0.5 0.3 0.3", "0 0.4 0.4 0.0 0.1"],
}
for name, lines in files.items():
    errs = check_label(lines, n_classes=3)
    print(name + (" -> 이상 없음" if not errs else ""))
    for e in errs:
        print("   ", e)
# a.txt -> 이상 없음
# b.txt
#     1번째 줄: 종류 번호(3)가 범위 밖
#     2번째 줄: 값이 4개(5개여야 함)
# c.txt
#     1번째 줄: 0~1을 벗어난 값 [1.2, 0.5, 0.3, 0.3]
#     2번째 줄: 크기가 0 이하
