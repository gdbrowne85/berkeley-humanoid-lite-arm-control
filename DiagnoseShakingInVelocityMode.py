import time
import berkeley_humanoid_lite_lowlevel.recoil as recoil

the_bus = recoil.Bus("can0", 1000000)

try:
    for i in range(20):
        velocity = the_bus._read_parameter_f32(
            2,
            recoil.Parameter.POSITION_CONTROLLER_VELOCITY_MEASURED,
            timeout=0.2
        )

        print(f"Sample {i:02d}: {velocity}")
        time.sleep(0.1)
finally:
    the_bus.stop()