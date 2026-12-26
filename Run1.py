from pybricks.tools import multitask
from Robot import Robot
from pybricks.tools import wait

async def run1(robot: Robot):
    # await robot.drive_for_seconds(-50, 0.285)
    await robot.move_attachments_for_seconds(400, 0, 1)
    robot.set_speed(1000)
    await robot.drive_for_mm(355)
    await robot.move_attachments_for_degrees(-1000, 0, 100, 0)
    await multitask(robot.drive_for_seconds(-40, 2), robot.move_attachments_for_seconds(-40, 0, 2))

    await robot.move_attachments_for_seconds(-400, 0, 1)
    await robot.drive_for_mm(-280)
    await wait(1000)
    await robot.drive_for_mm(-780)
    await robot.large_motor_left.run_angle(800, -300)
    await robot.large_motor_left.run_angle(800, 250)
    await robot.drive_for_mm(750)