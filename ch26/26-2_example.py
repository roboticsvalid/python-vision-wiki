import numpy as np

files = [f"img_{i:03d}.jpg" for i in range(100)]          # 사진 이름 100개
# np.random.default_rng(씨앗): 난수 생성기를 돌려준다. 씨앗이 같으면 매번 같은 난수가 나온다
rng = np.random.default_rng(42)                            # seed 고정: 매번 같은 순서로 섞인다
idx = rng.permutation(len(files))                          # 0~99를 무작위 순서로 섞은 번호
n_train, n_val = int(len(files) * 0.7), int(len(files) * 0.2)   # 70장, 20장
splits = {
    "train": [files[i] for i in idx[:n_train]],                  # 앞 70개
    "val": [files[i] for i in idx[n_train:n_train + n_val]],     # 다음 20개
    "test": [files[i] for i in idx[n_train + n_val:]],           # 나머지 10개
}
for k, v in splits.items():
    print(f"{k:5s}: {len(v)}장, 앞 3개 {sorted(v)[:3]}")
print("겹치는 사진:", len(set(splits["train"]) & set(splits["val"]) | set(splits["train"]) & set(splits["test"])))   # 학습-검증, 학습-시험 사이 겹침
# train: 70장, 앞 3개 ['img_000.jpg', 'img_001.jpg', 'img_002.jpg']
# val  : 20장, 앞 3개 ['img_006.jpg', 'img_011.jpg', 'img_019.jpg']
# test : 10장, 앞 3개 ['img_008.jpg', 'img_012.jpg', 'img_013.jpg']
# 겹치는 사진: 0
