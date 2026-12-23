SPEC = {"diameter": (55, 65), "count": 4}

def judge(diameters, spec=SPEC):
    reasons = []
    if len(diameters) != spec["count"]:
        reasons.append(f"개수 {len(diameters)}/{spec['count']}")
    lo, hi = spec["diameter"]
    for i, d in enumerate(diameters, 1):
        if not lo <= d <= hi:
            reasons.append(f"{i}번 지름 {d}")
    return ("OK" if not reasons else "NG"), reasons

tests = [([60, 60, 60, 60], "OK"), ([60, 60, 44, 60], "NG"), ([60, 60, 60], "NG"),
         ([55, 65, 60, 60], "OK"), ([54, 60, 60, 66], "NG")]                # 경계값 포함
passed = 0
for d, expect in tests:
    result, why = judge(d)
    passed += result == expect
    print(f"{d} -> {result} {why}  {'통과' if result == expect else '실패'}")
print(f"테스트 {passed}/{len(tests)} 통과")
# [60, 60, 60, 60] -> OK []  통과
# [60, 60, 44, 60] -> NG ['3번 지름 44']  통과
# [60, 60, 60] -> NG ['개수 3/4']  통과
# [55, 65, 60, 60] -> OK []  통과
# [54, 60, 60, 66] -> NG ['1번 지름 54', '4번 지름 66']  통과
# 테스트 5/5 통과
