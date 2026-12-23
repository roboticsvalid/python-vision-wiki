fov_mm, defect_mm = 300, 0.3            # 화면에 담을 폭, 가장 작은 결함
speed_mm_s, obj_mm = 500, 120           # 벨트 속도, 물체 길이

for width_px in [640, 1280, 1920]:
    px_mm = fov_mm / width_px
    print(f"가로 {width_px}px: 1px={px_mm:.3f}mm, 결함 {defect_mm / px_mm:.1f}px")

for fps in [15, 30, 60]:
    move = speed_mm_s / fps
    print(f"{fps}FPS: 프레임당 {move:.1f}mm 이동, 물체가 {obj_mm / move:.1f}프레임에 걸쳐 찍힘")

px_mm = fov_mm / 1920
for exp_ms in [10, 2, 0.2]:
    blur = speed_mm_s * exp_ms / 1000
    print(f"노출 {exp_ms}ms: 번짐 {blur:.2f}mm = {blur / px_mm:.1f}px")
# 가로 640px: 1px=0.469mm, 결함 0.6px
# 가로 1280px: 1px=0.234mm, 결함 1.3px
# 가로 1920px: 1px=0.156mm, 결함 1.9px
# 15FPS: 프레임당 33.3mm 이동, 물체가 3.6프레임에 걸쳐 찍힘
# 30FPS: 프레임당 16.7mm 이동, 물체가 7.2프레임에 걸쳐 찍힘
# 60FPS: 프레임당 8.3mm 이동, 물체가 14.4프레임에 걸쳐 찍힘
# 노출 10ms: 번짐 5.00mm = 32.0px
# 노출 2ms: 번짐 1.00mm = 6.4px
# 노출 0.2ms: 번짐 0.10mm = 0.6px
