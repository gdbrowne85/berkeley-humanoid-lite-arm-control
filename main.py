import pygame
import berkeley_humanoid_lite_lowlevel.recoil as recoil
import time
import joint_limits
import csv
import dronecan.driver

dronecan.driver.PythonCAN = None

SERVO_ID = 1
COMMAND_RATE = 50  # Hz

GEAR_RATIO = 15.0
ACTUATOR_MAX_VELOCITY = 0.5  #rad/s
MOTOR_MAX_VELOCITY = ACTUATOR_MAX_VELOCITY * GEAR_RATIO
GRIPPER_ROTATION_SPEED = 0.5 # 1 = full speed, 0 = no motion
actuator_ids = (2,4,6,8,10)
axis_assignments = {2:1, 4:0, 6:2, 8:3, 10:None}
NONLINEARITY_ORDER = 5 #must be odd to preserve sign/direction
STOP_BUTTON = 1 #button B - Disable Actuators
EXIT_BUTTON = 2 #button X
HOME_BUTTON = 5 # button with house on it
START_LOGGING_BUTTON = 15 #circle button
STOP_LOGGING_BUTTON = 4 #minus button - Freeze Motor Controller Log and Disable Actuators
TRANSMIT_LOG_BUTTON = 6  #plus button - Freeze Motor Controller Log, Disable Actuators and Request Log Transmission
ROTATE_GRIPPER_L_BUTTON = 9
ROTATE_GRIPPER_R_BUTTON = 10
GRIPPER_OPEN_AXIS = 4 #Axis 4 - L Trigger
GRIPPER_CLOSE_AXIS = 5 #Axis 5 - R Trigger
GRIPPER_OPEN_COMMAND_VAL = -0.2
GRIPPER_CLOSED_COMMAND_VAL = 0.2

LOG_START = 0x01
LOG_STOP = 0x02
LOG_TRANSMIT = 0x03
LOG_SIZE = 800
FIELD_COUNT = 5
DEVICE_TO_DEBUG = 8
ACTIVE_ACTUATORS = [2,4,6,8,10]

log = []

node = dronecan.make_node(
    "can0",
    node_id=127,
    bitrate=1000000
)

command = dronecan.uavcan.equipment.actuator.Command()
command.actuator_id = SERVO_ID
command.command_type = command.COMMAND_TYPE_UNITLESS
command.command_value = 0.0
message = dronecan.uavcan.equipment.actuator.ArrayCommand()
message.commands.append(command)

safety_message = dronecan.ardupilot.indication.SafetyState()
safety_message.status = safety_message.STATUS_SAFETY_OFF

def save_log(log):
    timestamp = time.strftime("%Y%m%d_%H%M%S")
    filename = f"control_log_{timestamp}.csv"

    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["sample_index", "field_index", "value"])
        writer.writerows(log)

    print(f"Log saved to {filename}")

def disable_all_actuators(actuator_list, bus: recoil.Bus):
    for actuator in actuator_list:
        bus.set_mode(actuator, recoil.Mode.IDLE)

def start_logging(device_id):
    the_bus.transmit_pdo_5(device_id, LOG_START)
    print("Logging started")

def stop_logging(device_id):
    the_bus.transmit_pdo_5(device_id, LOG_STOP)
    print("Logging stopped")

def get_log(device_id):
    the_bus.transmit_pdo_5(device_id, LOG_TRANSMIT)
    print("Log Requested")

def go_home(bus: recoil.Bus, ids,home_positions ):
    previous_time = time.monotonic()
    at_home = {CAN_id:False for CAN_id in ids}
    while not all(at_home.values()):
        current_time = time.monotonic()
        dt = min(current_time - previous_time, 0.05)
        previous_time = current_time
        for CAN_id in ids:
            if at_home[CAN_id]:
                continue
            curr_position = bus.read_position_measured(CAN_id)
            if curr_position is not None:
                if abs (curr_position-home_positions[CAN_id]) > 0.01:
                    if curr_position > home_positions[CAN_id]:
                        new_position_target = max(home_positions[CAN_id], curr_position-MOTOR_MAX_VELOCITY*dt)
                        bus.write_position_target(CAN_id, new_position_target)
                    elif curr_position < home_positions[CAN_id]:
                        new_position_target = min(home_positions[CAN_id], curr_position+MOTOR_MAX_VELOCITY*dt)
                        bus.write_position_target(CAN_id, new_position_target)
                else:
                    at_home[CAN_id] = True
                    bus.write_position_target(CAN_id, home_positions[CAN_id])
        time.sleep(.01)

def read_gamepad_and_command_actuator(
    gamepad: pygame.joystick.JoystickType,
    bus: recoil.Bus,
    actuator_id,
    input_assignment,
    loop_time,
    actuator_limits
):
    if actuator_id != 10:
        axis_position = gamepad.get_axis(input_assignment)

        if abs(axis_position) > 0.4:
            current_position_target = bus.read_position_target(actuator_id)

            if current_position_target is not None:
                new_position_target = (
                    current_position_target
                    + (axis_position**NONLINEARITY_ORDER)
                    * MOTOR_MAX_VELOCITY
                    * loop_time
                )

                print(
                    f"ID: {actuator_id}, "
                    f"Axis: {axis_position:.3f}, "
                    f"Current Target: {current_position_target:.4f}, "
                    f"New Target: {new_position_target:.4f}, "
                    f"Limits: {actuator_limits}"
                )

                if actuator_limits[0] <= new_position_target <= actuator_limits[1]:
                    bus.write_position_target(actuator_id, new_position_target)
                    print("Command sent")
                else:
                    print("Command rejected: outside limits")
            else:
                print("Position measurement failed")
    elif my_gamepad.get_button(ROTATE_GRIPPER_L_BUTTON) or my_gamepad.get_button(ROTATE_GRIPPER_R_BUTTON):
        direction = 1
        if my_gamepad.get_button(ROTATE_GRIPPER_L_BUTTON):
            direction = -1
        current_position_target = bus.read_position_target(actuator_id)

        if current_position_target is not None:
            new_position_target = (
                    current_position_target
                    + GRIPPER_ROTATION_SPEED*direction
                    * MOTOR_MAX_VELOCITY
                    * loop_time
            )
            print(
                f"ID: {actuator_id}, "
                f"Current Target: {current_position_target:.4f}, "
                f"New Target: {new_position_target:.4f}, "
                f"Limits: {actuator_limits}"
            )

            if actuator_limits[0] <= new_position_target <= actuator_limits[1]:
                bus.write_position_target(actuator_id, new_position_target)
                print("Command sent")
            else:
                print("Command rejected: outside limits")
        else:
            print("Position measurement failed")

def transmit_safety_state():
    node.broadcast(safety_message)


def transmit_gripper_r_command():
    print("GRIPPER CALLBACK")
    if (my_gamepad.get_axis(GRIPPER_OPEN_AXIS) > 0.5) or (my_gamepad.get_axis(GRIPPER_CLOSE_AXIS) > 0.5):
        direction = 1
        if my_gamepad.get_axis(GRIPPER_OPEN_AXIS) > 0.5:
            direction = -1
        if message.commands[0].command_value + direction * GRIPPER_ROTATION_SPEED * (1 / COMMAND_RATE) > 1.0:
            message.commands[0].command_value = 1.0
        elif message.commands[0].command_value + direction * GRIPPER_ROTATION_SPEED * (1/COMMAND_RATE) < -1.0:
            message.commands[0].command_value = -1.0
        else:
            message.commands[0].command_value += direction * GRIPPER_ROTATION_SPEED * (1 / COMMAND_RATE)
        print(f"Gripper command {message.commands[0].command_value} sent")
        node.broadcast(message)

pygame.init()
pygame.joystick.init()
joystick_count = pygame.joystick.get_count()
print(pygame.joystick.get_count(), "gamepads found")

the_bus = recoil.Bus("can0",1000000)

home_angles = {}
for can_id in actuator_ids:
    home_angles[can_id] = the_bus.read_position_measured(can_id)
    if home_angles[can_id] is None:
        raise RuntimeError(f"Home position for can_id {can_id} could not be measured")
print(f"Home angles in radians: {home_angles}")


try:
    if joystick_count > 0:
        my_gamepad = pygame.joystick.Joystick(0)
        print("gamepad found and gamepad object created")
        print(my_gamepad.get_numaxes(), "axes present")
        print(my_gamepad.get_numbuttons(), "buttons present")

        # create CAN bus object and set all motor controllers to position mode

        joint_limits_w_home_offset = {2: (0.0, 0.0), 4: (0.0, 0.0), 6: (0.0, 0.0), 8: (0.0, 0.0), 10: (0.0, 0.0)}

        for key, value in joint_limits.joint_limits.items():
            joint_limits_w_home_offset[key] = (value[0]+home_angles[key], value[1]+home_angles[key])

        for actuator_id in actuator_ids:
            the_bus.write_read_pdo_2(device_id = actuator_id, position_target= home_angles[actuator_id], velocity_target= 0.0)
            if actuator_id in ACTIVE_ACTUATORS:
                the_bus.set_mode(device_id = actuator_id, mode = recoil.Mode.POSITION)
            else:
                the_bus.set_mode(device_id = actuator_id, mode = recoil.Mode.IDLE)
        # poll gamepad inputs and move actuators accordingly
        previous_time = time.monotonic()
        logging = False
        actuators_enabled = True
        node.periodic(0.1, transmit_safety_state)
        node.periodic(1.0 / COMMAND_RATE, transmit_gripper_r_command)
        while True:
            pygame.event.pump()
            if not logging:
                node.spin(0.001)
            if my_gamepad.get_button(EXIT_BUTTON):
                break
            if my_gamepad.get_button(STOP_BUTTON):
                disable_all_actuators(ACTIVE_ACTUATORS, the_bus)
                actuators_enabled = False
            if logging:
                for attempt in range(5):
                    sample_index, field_index, value = the_bus.receive_pdo_5(0b1000000 | DEVICE_TO_DEBUG) # device ID 8 will actually have device ID 0b1001000 when transmitting this message because of lack of enough function IDs to separate RX and TX PD05 into 2 function IDs- read C code for more info.
                    if sample_index is not None:
                        log.append((sample_index,field_index,value))
                        print(f"Sample {sample_index} {field_index} received")
                        if len(log) == LOG_SIZE * FIELD_COUNT:
                            logging = False
                            save_log(log)
                            print("Log successfully received and saved.")
                        break
                    else:
                        print(f"Attempt {attempt+1} to receive sample failed.")
                else:
                    logging = False
                    print(f"Log reception timed out. Received {len(log)} of {LOG_SIZE * FIELD_COUNT} frames.")
                    if log:
                        save_log(log)
            current_time = time.monotonic()
            dt = min(current_time - previous_time, 0.05)
            previous_time = current_time

            if my_gamepad.get_button(HOME_BUTTON) and actuators_enabled and not logging:
                go_home(the_bus, ACTIVE_ACTUATORS, home_angles)

            if my_gamepad.get_button(START_LOGGING_BUTTON) and not logging:
                start_logging(DEVICE_TO_DEBUG)

            if my_gamepad.get_button(STOP_LOGGING_BUTTON) and not logging:
                stop_logging(DEVICE_TO_DEBUG)
                disable_all_actuators(actuator_ids, the_bus)
                actuators_enabled = False

            if my_gamepad.get_button(TRANSMIT_LOG_BUTTON) and not logging:
                disable_all_actuators(actuator_ids, the_bus)
                log.clear()
                get_log(DEVICE_TO_DEBUG)
                logging = True
                actuators_enabled = False
            if not logging and actuators_enabled:
                for actuator_id in ACTIVE_ACTUATORS:
                    read_gamepad_and_command_actuator(my_gamepad, the_bus, actuator_id, axis_assignments[actuator_id], dt, joint_limits_w_home_offset[actuator_id])

                print("current position: ", the_bus.read_position_measured(DEVICE_TO_DEBUG))

            time.sleep(0.01 if logging else .002)
        print("IDLING actuators...")
    else:
        print("no gamepad found, please plug in gamepad")
except Exception as e: print(e)
finally:
    go_home(the_bus, ACTIVE_ACTUATORS, home_angles)
    disable_all_actuators(actuator_ids, the_bus)
    pygame.quit()
    node.close()
    print("Actuators IDLE. Quitting program.")
