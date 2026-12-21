#!/usr/bin/env python3
#
# Copyright (c) FIRST and other WPILib contributors.
# Open Source Software; you can modify and/or share it under the terms of
# the WPILib BSD license file in the root directory of this project.
#

from typing import override

import wpilib
import wpilib_drivers
import telemetry
import tunables
import phoenix6 as phoenix
from phoenix6 import *
from wpilib import SmartDashboard 

class MyRobot(wpilib.TimedRobot):
    def __init__(self):
        """
        This function is called upon program startup and
        should be used for any initialization code.
        """
        super().__init__()
        """ generic set up stuff """
        self.controller = wpilib.Gamepad(0)
        self.timer = wpilib.Timer()


    @override
    def autonomous_init(self):
        """This function is run once each time the robot enters autonomous mode."""
        self.timer.restart()

    @override
    def autonomous_periodic(self):
        """This function is called periodically during autonomous."""


    @override
    def teleop_init(self):
        """This function is called once each time the robot enters teleoperated mode."""

    @override
    def teleop_periodic(self):
        """This function is called periodically during teleoperated mode."""
     

    @override
    def utility_init(self):
        """This function is called once each time the robot enters utility mode."""

    @override
    def utility_periodic(self):
        """This function is called periodically during utility mode."""