import pygame
import time

pygame.init()
pygame.joystick.init()

if pygame.joystick.get_count() == 0:
    print("No gamepad detected.")
    pygame.quit()
    raise SystemExit

gamepad = pygame.joystick.Joystick(0)
gamepad.init()

print(f"Gamepad: {gamepad.get_name()}")
print(f"Number of axes: {gamepad.get_numaxes()}")

if gamepad.get_numaxes() < 6:
    print("Gamepad does not have axes 4 and 5.")
    pygame.quit()
    raise SystemExit

try:
    while True:
        pygame.event.pump()

        axis_4 = gamepad.get_axis(4)
        axis_5 = gamepad.get_axis(5)

        print(
            f"Axis 4: {axis_4:+.4f} | Axis 5: {axis_5:+.4f}",
            end="\r",
            flush=True
        )

        time.sleep(0.05)

except KeyboardInterrupt:
    print("\nStopping.")

finally:
    pygame.quit()