
import berkeley_humanoid_lite_lowlevel.recoil as recoil

actuator_ids = (2, 4, 6, 8, 10)

parameters = {
    # Position controller
    "Position Kp": "read_position_kp",
    "Position Ki": "read_position_ki",
    "Position Kd": "read_position_kd",
    "Position lower limit": "read_position_limit_lower",
    "Position upper limit": "read_position_limit_upper",
    "Position offset": "read_position_offset",

    # Velocity controller
    "Velocity Kp": "read_velocity_kp",
    "Velocity Ki": "read_velocity_ki",
    "Velocity limit": "read_velocity_limit",

    # Current controller
    "Current Kp": "read_current_kp",
    "Current Ki": "read_current_ki",
    "Current limit": "read_current_limit",

    # Torque configuration
    "Torque limit": "read_torque_limit",
    "Torque filter alpha": "read_torque_filter_alpha",
    "Motor torque constant": "read_motor_torque_constant",

    # Encoder configuration
    "Encoder position offset": "read_encoder_position_offset",
    "Encoder velocity filter alpha": "read_encoder_velocity_filter_alpha",

    # Calibration
    "Motor calibration current": "read_motor_calibration_current",
}

the_bus = recoil.Bus("can0", 1000000)

results = {}

for parameter_name, method_name in parameters.items():
    results[parameter_name] = {}

    for actuator_id in actuator_ids:
        try:
            method = getattr(the_bus, method_name)
            results[parameter_name][actuator_id] = method(actuator_id)
        except Exception as e:
            results[parameter_name][actuator_id] = f"ERROR: {e}"


def format_value(value):
    if value is None:
        return "NO RESPONSE"

    if isinstance(value, (int, float)):
        return f"{value:.6g}"

    return str(value)


print("\nACTUATOR PARAMETER COMPARISON")
print("=" * 115)

print(
    f"{'Parameter':<32}"
    + "".join(f"{'ID ' + str(actuator_id):>16}" for actuator_id in actuator_ids)
)

print("-" * 115)

for parameter_name, values in results.items():
    print(
        f"{parameter_name:<32}"
        + "".join(
            f"{format_value(values[actuator_id]):>16}"
            for actuator_id in actuator_ids
        )
    )

print("=" * 115)
print("Read-only diagnostic complete.")

