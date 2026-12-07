
import inspect
import berkeley_humanoid_lite_lowlevel.recoil as recoil

print("RECOIL BUS PARAMETER METHODS")
print("=" * 70)

keywords = (
    "position",
    "velocity",
    "torque",
    "current",
    "mode",
    "kp",
    "ki",
    "kd",
    "limit",
)

for name in sorted(dir(recoil.Bus)):
    if any(keyword in name.lower() for keyword in keywords):
        method = getattr(recoil.Bus, name)

        if callable(method):
            try:
                signature = inspect.signature(method)
            except (TypeError, ValueError):
                signature = "(signature unavailable)"

            print(f"{name}{signature}")
