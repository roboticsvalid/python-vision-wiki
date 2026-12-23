import glob
import os
import torch
from feature import features

normal = [f"samples/nuts/ok_{i:02d}.jpg" for i in range(30)]
memory = torch.cat([features(p) for p in normal])            # 정상 기억: 30장 x 1024칸
pick = torch.randperm(len(memory), generator=torch.Generator().manual_seed(0))[:8000]
memory = memory[pick]                                        # 비슷한 칸이 많으니 8000개만 남긴다

def score_map(path):
    """칸마다 가장 닮은 정상 칸까지의 거리를 32x32 지도로 돌려준다."""
    return torch.cdist(features(path), memory).min(dim=1).values.reshape(32, 32)

def score(path):
    """사진의 이상 점수. 가장 이상한 5칸의 평균이라 한 칸의 잡티에 흔들리지 않는다."""
    return float(score_map(path).flatten().topk(5).values.mean())
