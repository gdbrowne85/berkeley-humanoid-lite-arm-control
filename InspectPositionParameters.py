
import berkeley_humanoid_lite_lowlevel.recoil as recoil

actuator_ids = (2, 4, 6, 8, 10)

the_bus = recoil.Bus("can0", 1000000)

parameters = {
    "Position measured": "read_position_measured",
    "Position target": "read_position_target",
    "Velocity measured": "read_velocity_measured",
    "Velocity target": "read_velocity_target",
}

for actuator_id in actuator_ids:
    print(f"\n{'=' * 50}")
    print(f"Motor Controller CAN ID: {actuator_id}")
    print(f"{'=' * 50}")

    for parameter_name, method_name in parameters.items():
        try:
            method = getattr(the_bus, method_name)
            value = method(actuator_id)

            if value is None:
                print(f"{parameter_name:<25}: No response")
            else:
                print(f"{parameter_name:<25}: {value:.6f}")

        except Exception as e:
            print(f"{parameter_name:<25}: ERROR - {e}")

print("\nFinished reading motor controllers.")
