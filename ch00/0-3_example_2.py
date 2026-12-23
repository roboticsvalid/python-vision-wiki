import numpy as np

a = np.full((2, 3), 9, dtype=np.uint8)   # 2x3 표를 모두 9로 채운다
b = a[0:1, 0:2]                          # 잘라 보기: 원본과 이어져 있다
b[:] = 0                                 # 잘라 낸 부분을 0으로 바꾸면
print(a)                                 # 원본 a도 바뀐다
c = a[1:2, :].copy()                     # copy()로 떼어 내면
c[:] = 1                                 # c를 바꿔도
print(a)                                 # a는 그대로다
# [[0 0 9]
#  [9 9 9]]
# [[0 0 9]
#  [9 9 9]]
