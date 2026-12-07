# L - 9
# R - 10
# minus - 4
# plus - 6
# circle - 15
# house - 5
# l joystick pressed - 7
# r joystick pressed - 8
# paws - nothing
# A - 0
# B - 1
# X - 2
# Y - 3
# D-pad Up - 11
# D-pad Down - 12
# D-pad Left - 13
# D-pad Right - 14



import pygame
import time

pygame.init()
pygame.joystick.init()

if pygame.joystick.get_count() == 0:
    raise RuntimeError("No gamepad detected")

my_gamepad = pygame.joystick.Joystick(0)

print(f"Gamepad: {my_gamepad.get_name()}")
print(f"Number of buttons: {my_gamepad.get_numbuttons()}")
print("Press any button to see its number.")
print("Press Ctrl+C to exit.\n")

try:
    while True:
        for event in pygame.event.get():
            if event.type == pygame.JOYBUTTONDOWN:
                print(f"Button {event.button} PRESSED")

            elif event.type == pygame.JOYBUTTONUP:
                print(f"Button {event.button} RELEASED")

        time.sleep(0.01)

except KeyboardInterrupt:
    print("\nExiting gamepad test")

finally:
    pygame.quit()
