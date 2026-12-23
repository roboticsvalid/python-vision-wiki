import numpy as np

def joint_angle(a, b, c):
    """b를 꼭짓점으로 하는 a-b-c 각도(도)"""
    # np.asarray(값): NumPy 배열로 바꿔 돌려준다
    v1 = np.asarray(a, float) - b              # 꼭짓점 b에서 a로 가는 방향
    v2 = np.asarray(c, float) - b              # 꼭짓점 b에서 c로 가는 방향
    cos = np.dot(v1, v2) / (np.linalg.norm(v1) * np.linalg.norm(v2) + 1e-9)   # 두 방향이 얼마나 같은 쪽인지 (-1~1)
    # np.degrees(라디안): 각도를 도(°) 단위로 바꿔 돌려준다
    # np.clip(배열, 최소, 최대): 범위를 벗어난 값을 최소·최대로 자른 배열을 돌려준다
    return float(np.degrees(np.arccos(np.clip(cos, -1, 1))))                 # 그 값을 각도(도)로 바꾼다

shoulder, elbow = (300, 150), (300, 250)       # 어깨, 팔꿈치 위치 (팔꿈치가 어깨 바로 아래)
for name, wrist in [("쭉 폄", (300, 350)),      # 손목이 팔꿈치 바로 아래: 일직선
                    ("직각", (400, 250)),       # 손목이 팔꿈치 옆: 직각
                    ("많이 접음", (330, 170))]: # 손목이 어깨 쪽으로 올라옴
    print(f"{name:6s}: 팔꿈치 각도 {joint_angle(shoulder, elbow, wrist):6.1f}도")
# 쭉 폄   : 팔꿈치 각도  180.0도
# 직각    : 팔꿈치 각도   90.0도
# 많이 접음 : 팔꿈치 각도   20.6도
