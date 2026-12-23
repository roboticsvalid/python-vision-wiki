LINE_Y = 200                                    # 기준선의 y 위치
centers = [                                     # 화면마다 {ID: 중심 y}
    {1: 150, 2: 260},
    {1: 180, 2: 240},
    {1: 205, 2: 215},
    {1: 230, 2: 195},
    {1: 260, 2: 170, 3: 120},
]
prev = {}                                       # ID별 이전 화면의 중심 y
counted = set()                                 # 이미 센 ID
count = 0                                       # 통과 수
for f, cur in enumerate(centers, 1):            # 화면마다
    for tid, y in cur.items():                  # 물체마다
        if tid in prev and tid not in counted and prev[tid] < LINE_Y <= y:   # 이전엔 선 위, 지금은 선 아래
            count += 1
            counted.add(tid)                    # 다시 세지 않도록 기록
            print(f"{f}번째 화면: ID {tid} 통과 (y {prev[tid]} -> {y})")
        prev[tid] = y                           # 다음 화면을 위해 지금 위치를 기억
print("위에서 아래로 통과한 수:", count)
# 3번째 화면: ID 1 통과 (y 180 -> 205)
# 위에서 아래로 통과한 수: 1
