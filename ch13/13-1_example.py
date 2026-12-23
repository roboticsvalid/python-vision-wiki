sensor_w_mm, width_px = 6.4, 1920       # 1/2인치급 센서 가로 폭, 가로 픽셀 수
wd_mm = 500                              # 작업 거리

for f_mm in [4, 8, 16, 25]:
    fov = sensor_w_mm * wd_mm / f_mm
    print(f"f={f_mm:2d}mm: 화면 가로 {fov:5.0f}mm, 1px={fov / width_px:.3f}mm")

need_fov = 300                           # 300mm 폭을 담고 싶다면
print(f"300mm를 담으려면 f ≈ {sensor_w_mm * wd_mm / need_fov:.1f}mm 이하")
# f= 4mm: 화면 가로   800mm, 1px=0.417mm
# f= 8mm: 화면 가로   400mm, 1px=0.208mm
# f=16mm: 화면 가로   200mm, 1px=0.104mm
# f=25mm: 화면 가로   128mm, 1px=0.067mm
# 300mm를 담으려면 f ≈ 10.7mm 이하
