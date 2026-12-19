from pybricks.tools import multitask
from Robot import Robot

async def run1(robot: Robot):
    # await robot.drive_for_seconds(-50, 0.285)
    await robot.move_attachments_for_seconds(400, 0, 1)
    robot.set_speed(300)
    await robot.drive_for_mm(355)
    await robot.move_attachments_for_degrees(-1000, 0, 100, 0)
    await multitask(robot.drive_for_seconds(-40, 2), robot.move_attachments_for_seconds(-40, 0, 2))
    robot.set_speed(500)


    await robot.drive_for_mm(-200)
    await robot.turn(-225)