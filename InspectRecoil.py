
import inspect
import berkeley_humanoid_lite_lowlevel.recoil as recoil

methods = [
    "write_velocity_target",
    "read_velocity_target",
    "read_velocity_measured",
    "write_velocity_kp",
    "write_velocity_ki",
    "write_velocity_limit",
    "set_mode",
    "feed",
]

for name in methods:
    method = getattr(recoil.Bus, name)

    print(f"\n{'=' * 60}")
    print(f"Method: {name}")

    try:
        print(f"Signature: {inspect.signature(method)}")
    except (TypeError, ValueError):
        print("Signature unavailable")

    print(f"Documentation: {inspect.getdoc(method)}")
