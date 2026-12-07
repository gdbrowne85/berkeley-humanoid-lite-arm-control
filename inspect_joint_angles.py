import berkeley_humanoid_lite_lowlevel.recoil as recoil

the_bus = recoil.Bus("can0", 1000000)
enc2_reading = the_bus.read_position_measured(2)
enc4_reading = the_bus.read_position_measured(4)
enc6_reading = the_bus.read_position_measured(6)
enc8_reading = the_bus.read_position_measured(8)
enc10_reading = the_bus.read_position_measured(10)

print(f"\r enc2: {enc2_reading}, enc4: {enc4_reading}, enc6: {enc6_reading}, enc8: {enc8_reading}, enc1enc2: {enc2_reading}0: {enc10_reading} ")