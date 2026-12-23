speed = 800                # 벨트 속도 mm/s
sensor_to_cam = 150        # 센서에서 카메라 시야 중심까지 mm
print(f"센서 감지 후 {sensor_to_cam / speed * 1000:.0f}ms 뒤 촬영")

for name, jitter_ms in [("영상 트리거 30FPS", 33.3), ("영상 트리거 60FPS", 16.7), ("하드웨어 트리거", 0.1)]:
    print(f"{name}: 위치 흔들림 최대 {speed * jitter_ms / 1000:5.1f}mm")
# 센서 감지 후 188ms 뒤 촬영
# 영상 트리거 30FPS: 위치 흔들림 최대  26.6mm
# 영상 트리거 60FPS: 위치 흔들림 최대  13.4mm
# 하드웨어 트리거: 위치 흔들림 최대   0.1mm
