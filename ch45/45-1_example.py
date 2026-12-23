import cv2
import torch
import torch.nn.functional as F
from ultralytics import YOLO

net = YOLO("yolo26n.pt").model.eval()                        # 검출 모델의 몸통만 빌려 쓴다
caught = {}
net.model[4].register_forward_hook(lambda layer, x, out: caught.update(f=out))   # 4번 층의 출력을 복사한다

def features(path):
    """사진을 (칸 수, 특징 수) 표로 바꾼다. 256x256 사진이면 32x32 = 1024칸이다."""
    image = cv2.cvtColor(cv2.imread(path), cv2.COLOR_BGR2RGB)
    x = torch.from_numpy(image).permute(2, 0, 1)[None].float() / 255
    with torch.no_grad():
        net(x)
    f = F.avg_pool2d(caught["f"], 3, 1, 1)                   # 이웃 칸과 섞어 조금 밀려도 비슷하게 만든다
    return F.normalize(f, dim=1)[0].flatten(1).T             # 길이를 1로 맞춘다

if __name__ == "__main__":
    f = features("samples/nuts/ok_00.jpg")
    print("칸", f.shape[0], "개, 칸마다 숫자", f.shape[1], "개")
# 칸 1024 개, 칸마다 숫자 128 개
