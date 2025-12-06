# ---------------------------------------------------------------------------- #
#                                                                              #
# 	Module:       main.py                                                      #
# 	Author:       jackq                                                        #
# 	Created:      7/7/2025, 6:07:52 PM                                         #
# 	Description:  V5 project                                                   #
#                                                                              #
# ---------------------------------------------------------------------------- #

# Library imports
from vex import *

# config

motorL1 = Motor(Ports.PORT1, True)
#motorL2 = Motor(Ports.PORT2, True)
motorL3 = Motor(Ports.PORT3, True)

motorR1 = Motor(Ports.PORT4)
#motorR2 = Motor(Ports.PORT5)#), True)
#motorR2.spin(REVERSE)  
motorR3 = Motor(Ports.PORT6)


intakemotor1 = Motor(Ports.PORT7)
intakemotor2 = Motor(Ports.PORT8)
pushmotor = Motor(Ports.PORT2, True)

brain = Brain()
controller = Controller()


# create a motor group to make it easier
rightMG = MotorGroup(motorL1, motorL3)
leftMG = MotorGroup(motorR1 , motorR3)
#intakeMG = MotorGroup(intakemotor1, intakemotor2)
#liftMG = MotorGroup(Lift1, Lift2)
DriveT = MotorGroup(motorL1, motorL3, motorR1, motorR3)
#digout = DigitalOut(brain.three_wire_port.a)
pneumatic_1 = Pneumatics(brain.three_wire_port.a)

# auton going straight, grabing first 3 balls, turn left, go forward, grabb 2 balls turn left, score into long tubes 
def autonomous():
    wait(30,MSEC)   
    rightMG.spin_for(FORWARD, 0.32, TimeUnits.SECONDS, 100, VelocityUnits.PERCENT) 
    wait(30,MSEC)
    DriveT.spin_for(FORWARD, 0.45, TimeUnits.SECONDS, 100, VelocityUnits.PERCENT)
    wait(30,MSEC)
    leftMG.spin_for(FORWARD, 0.305, TimeUnits.SECONDS, 100, VelocityUnits.PERCENT)
    wait(30,MSEC) 
    intakemotor1.spin(FORWARD, 100, PERCENT) 
    leftMG.spin_for(FORWARD, 0.03, TimeUnits.SECONDS, 100, VelocityUnits.PERCENT)
    DriveT.spin_for(FORWARD, 0.8, TimeUnits.SECONDS, 20, VelocityUnits.PERCENT)
    DriveT.spin_for(FORWARD, 1.3, TimeUnits.SECONDS, 10, VelocityUnits.PERCENT)
    wait(0.05, SECONDS)
    intakemotor1.spin(FORWARD, 100, PERCENT) 
    DriveT.spin_for(REVERSE, 0.46, TimeUnits.SECONDS, 20, VelocityUnits.PERCENT)
    wait(30,MSEC) 
    intakemotor1.spin(FORWARD, 100, PERCENT) 
    leftMG.spin_for(FORWARD, 0.1, TimeUnits.SECONDS, 100, VelocityUnits.PERCENT)
    DriveT.spin_for(FORWARD, 0.9, TimeUnits.SECONDS, 10, VelocityUnits.PERCENT)
    DriveT.spin_for(REVERSE, 1.5, TimeUnits.SECONDS, 15, VelocityUnits.PERCENT)
    DriveT.spin_for(FORWARD, 0.25, TimeUnits.SECONDS, 10, VelocityUnits.PERCENT)
    leftMG.spin_for(FORWARD, 0.29, TimeUnits.SECONDS, 100, VelocityUnits.PERCENT)
    wait(30, MSEC)
    intakemotor1.spin(FORWARD, 100, PERCENT) 
    DriveT.spin_for(FORWARD, 0.32, TimeUnits.SECONDS, 60, VelocityUnits.PERCENT)
    intakemotor1.stop()
    wait(30, MSEC)
    intakemotor1.spin(REVERSE, 100, PERCENT )
    DriveT.spin_for(FORWARD, 3, TimeUnits.SECONDS, 0, VelocityUnits.PERCENT)
    wait(30,MSEC)
    DriveT.spin_for(REVERSE, 0.4, TimeUnits.SECONDS, 110, VelocityUnits.PERCENT)
   

'''    DriveT.spin_for(FORWARD, 0.5, TimeUnits.SECONDS, 100, VelocityUnits.PERCENT)
#intake
    leftMG.spin_for(FORWARD, 0.3, TimeUnits.SECONDS, 100, VelocityUnits.PERCENT)
    DriveT.spin_for(FORWARD, 1.8, TimeUnits.SECONDS, 100, VelocityUnits.PERCENT)
#intake
    DriveT.spin_for(REVERSE, 0.2, TimeUnits.SECONDS, 100, VelocityUnits.PERCENT)
    rightMG.spin_for(FORWARD, 0.6, TimeUnits.SECONDS, 100, VelocityUnits.PERCENT)
    DriveT.spin_for(FORWARD, 2, TimeUnits.SECONDS, 100, VelocityUnits.PERCENT)
    leftMG.spin_for(FORWARD, 0.5, TimeUnits.SECONDS, 100, VelocityUnits.PERCENT)
    DriveT.spin_for(FORWARD, 1, TimeUnits.SECONDS, 100, VelocityUnits.PERCENT)'''


def user_control():
    # place driver control in this while loop
    while True:
       
        fwd = controller.axis3.value() / 1.27  # /1.27 because it is from 0-127
        turn = controller.axis1.value() / 1.27

        # theres this formula idk go search it up  "arcade formula"
        rightMG.spin(FORWARD, (fwd + turn) *1, PERCENT)
        leftMG.spin(FORWARD, (fwd - turn)*1, PERCENT)

        if controller.buttonR1.pressing():
            intakemotor2.spin(FORWARD, 100, PERCENT)
        elif controller.buttonR2.pressing():
            intakemotor2.spin(REVERSE, 100, PERCENT)
        else:
            intakemotor2.spin(FORWARD, 0)
        
        if controller.buttonRight.pressing():
            pushmotor.spin(FORWARD, 60, PERCENT)
        elif controller.buttonLeft.pressing():
            pushmotor.spin(REVERSE, 60, PERCENT)
        else:
            pushmotor.spin(FORWARD, 0, PERCENT)

        if controller.buttonL1.pressing():
            intakemotor1.spin(FORWARD, 100, PERCENT)
        elif controller.buttonL2.pressing():
            intakemotor1.spin(REVERSE, 100, PERCENT)
        else:
            intakemotor1.spin(FORWARD, 0)

        if controller.buttonDown.pressing():
            pneumatic_1.open ()
        elif controller.buttonUp.pressing():
            pneumatic_1.close()
       
    wait(10, MSEC)

# create competition instance
comp = Competition(user_control, autonomous)

# actions to do when the program starts
brain.screen.clear_screen()
