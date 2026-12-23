from collections import Counter

results = [("OK", []), ("OK", []), ("NG", ["지름 작음"]), ("OK", []), ("NG", ["개수 부족"]),
           ("NG", ["지름 작음"]), ("OK", []), ("OK", []), ("NG", ["지름 작음", "개수 부족"]), ("OK", [])]

total = len(results)
ok = sum(r == "OK" for r, _ in results)
causes = Counter(c for _, why in results for c in why)
streak = max_streak = 0
for r, _ in results:
    streak = streak + 1 if r == "NG" else 0
    max_streak = max(max_streak, streak)
print(f"총 {total}  OK {ok}  NG {total - ok}  양품률 {ok / total * 100:.0f}%")
print("불량 원인:", causes.most_common())
print("최대 연속 NG:", max_streak)
# 총 10  OK 6  NG 4  양품률 60%
# 불량 원인: [('지름 작음', 3), ('개수 부족', 2)]
# 최대 연속 NG: 2
