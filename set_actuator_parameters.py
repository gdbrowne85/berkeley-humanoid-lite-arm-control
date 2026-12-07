import berkeley_humanoid_lite_lowlevel.recoil as recoil
import time
KP = 0.5
KI = 0.00000
KD = 0.002



the_bus = recoil.Bus("can0",1000000)

time.sleep(0.1)
the_bus.write_position_kp(2, KP)
the_bus.write_position_ki(2, KI)
the_bus.write_position_kd(2, KD)
the_bus.set_torque_bandwidth(2, 2000)
the_bus.set_encoder_velocity_bandwidth(2, 4000)
time.sleep(0.1)

the_bus.write_position_kp(4, KP)
the_bus.write_position_ki(4, KI)
the_bus.write_position_kd(4, KD)
the_bus.set_torque_bandwidth(4, 2000)
the_bus.set_encoder_velocity_bandwidth(4, 4000)

time.sleep(0.1)
the_bus.write_position_kp(6, KP)
the_bus.write_position_ki(6, KI)
the_bus.write_position_kd(6, KD)
the_bus.set_torque_bandwidth(6, 2000)
the_bus.set_encoder_velocity_bandwidth(6, 4000)
time.sleep(0.1)

the_bus.write_position_kp(8, KP)
the_bus.write_position_ki(8, KI)
the_bus.write_position_kd(8, KD)
the_bus.set_torque_bandwidth(8, 2000)
the_bus.set_encoder_velocity_bandwidth(8, 4000)
time.sleep(0.1)

the_bus.write_position_kp(10, KP)
the_bus.write_position_ki(10, KI)
the_bus.write_position_kd(10, KD)
the_bus.set_torque_bandwidth(10, 2000)
the_bus.set_encoder_velocity_bandwidth(10, 4000)


the_bus.write_torque_limit(2, 1.0)