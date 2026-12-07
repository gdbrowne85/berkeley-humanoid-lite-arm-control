import math

GEAR_RATIO = 15.0
#edit limits here
JOINT_2_LIMITS = (-90, 45)
JOINT_4_LIMITS = (0,90)
JOINT_6_LIMITS = (-45,45)
JOINT_8_LIMITS = (0, 90)
JOINT_10_LIMITS = (-120,120)

#do not edit limits here
joint_limits = {2: (math.radians(JOINT_2_LIMITS[0]*GEAR_RATIO), math.radians(JOINT_2_LIMITS[1])*GEAR_RATIO),
                4: (math.radians(JOINT_4_LIMITS[0]*GEAR_RATIO), math.radians(JOINT_4_LIMITS[1])*GEAR_RATIO),
                6: (math.radians(JOINT_6_LIMITS[0]*GEAR_RATIO), math.radians(JOINT_6_LIMITS[1])*GEAR_RATIO),
                8: (math.radians(JOINT_8_LIMITS[0]*GEAR_RATIO), math.radians(JOINT_8_LIMITS[1])*GEAR_RATIO),
                10: (math.radians(JOINT_10_LIMITS[0]*GEAR_RATIO), math.radians(JOINT_10_LIMITS[1])*GEAR_RATIO)
                }