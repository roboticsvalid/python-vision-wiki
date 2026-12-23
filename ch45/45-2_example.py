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

if __name__ == "__main__":
    for path in sorted(glob.glob("samples/nuts/new_*.jpg"))[:4] + sorted(glob.glob("samples/nuts/ng_*.jpg")):
        print(f"{os.path.basename(path):18s} {score(path):.2f}")
    torch.save(memory, "memory.pt")
# new_0.jpg          0.44
# new_1.jpg          0.41
# new_2.jpg          0.38
# new_3.jpg          0.35
# ng_0_chip.jpg      0.69
# ng_1_stain.jpg     0.73
# ng_2_scratch.jpg   0.72
# ng_3_fiber.jpg     0.70
# ng_4_chip.jpg      0.73
# ng_5_stain.jpg     0.80
# ng_6_scratch.jpg   0.67
# ng_7_fiber.jpg     0.68
