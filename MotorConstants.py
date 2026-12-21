# MotorConstants.py
# Most evrything in this file is a place holder, we will fix when robot production starts.

""" Imports"""
import phoenix6 as phoenix
from phoenix6 import *




class tuner_constants:
    can_bus = CANbus   # FINISH THIS LINE

    pigeon = ID # FINISH THIS LINE

    wheel_radius = meters(WHEEL_RADIUS) # FINISH THIS LINE
    front_left_x = meters(DISTANCE_FROM_CENTER) # FINISH THIS LINE
    front_left_y = meters(DISTANCE_FROM_CENTER) # FINISH THIS LINE
    front_right_x = meters(DISTANCE_FROM_CENTER) # FINISH THIS LINE
    front_right_y = meters(-DISTANCE_FROM_CENTER) # FINISH THIS LINE
    back_left_x = meters(-DISTANCE_FROM_CENTER) # FINISH THIS LINE
    back_left_y = meters(DISTANCE_FROM_CENTER) # FINISH THIS LINE
    back_right_x = meters(-DISTANCE_FROM_CENTER) # FINISH THIS LINE
    back_right_y = meters(-DISTANCE_FROM_CENTER) # FINISH THIS LINE


    drive_gear_ratio = RATIO # FINISH THIS LINE
    steer_gear_ratio = RATIO # FINISH THIS LINE
    coupling_gear_ratio = RATIO # FINISH THIS LINE

    drive_closed_loop_output = ClosedLoopOutputType.Voltage
    steer_closed_loop_output = ClosedLoopOutputType.Voltage

    drive_motor_type = DriveMotorArrangement.TalonFX_Integrated
    steer_motor_type = SteerMotorArrangement.TalonFX_Integrated

    feedback_source = SteerFeedbackType.RemoteCANcoder

    slip_current = ampere(120)
    speed_at_12_volts = meters_per_second(IDK YET) # FINISH THIS LINE

    drive_initial_configs = TalonFXConfiguration()
    drive_initial_configs.current_limits = CurrentLimitsConfigs()
    drive_initial_configs.current_limits.stator_current_limit = ampere(IDK YET) # FINISH THIS LINE
    drive_initial_configs.current_limits.stator_current_limit_enable = True

    steer_initial_configs = TalonFXConfiguration()
    steer_initial_configs.current_limits = CurrentLimitsConfigs()
    steer_initial_configs.current_limits.stator_current_limit = ampere(IDK YET) # FINISH THIS LINE
    steer_initial_configs.current_limits.stator_current_limit_enable = True

    encoder_initial_configs = CANcoderConfiguration()

    front_left = _factory.create_module_constants(
        steer_motor_id=IDK YET, # FINISH THIS LINE
        drive_motor_id=IDK YET, # FINISH THIS LINE
        encoder_id=IDK YET, # FINISH THIS LINE
        encoder_offset=IDK YET, # FINISH THIS LINE
        location_x=front_left_x,
        location_y=front_left_y,
        drive_motor_inverted=False,
        steer_motor_inverted=False,
        encoder_inverted=IDK YET, # FINISH THIS LINE
    )

    front_right = _factory.create_module_constants(
        steer_motor_id=IDK YET, # FINISH THIS LINE
        drive_motor_id=IDK YET, # FINISH THIS LINE
        encoder_id=IDK YET, # FINISH THIS LINE
        encoder_offset=IDK YET, # FINISH THIS LINE
        location_x=front_right_x,
        location_y=front_right_y,
        drive_motor_inverted=True,    
        steer_motor_inverted=False,
        encoder_inverted= IDK YET, # FINISH THIS LINE
    )

    back_left = _factory.create_module_constants(
        steer_motor_id=IDK YET, # FINISH THIS LINE
        drive_motor_id=IDK YET, # FINISH THIS LINE
        encoder_id=IDK YET, # FINISH THIS LINE
        encoder_offset=IDK YET, # FINISH THIS LINE
        location_x=back_left_x,
        location_y=back_left_y,
        drive_motor_inverted=False,
        steer_motor_inverted=False,
        encoder_inverted=IDK YET, # FINISH THIS LINE
    )

    back_right = _factory.create_module_constants(
        steer_motor_id=IDK YET, # FINISH THIS LINE
        drive_motor_id=IDK YET, # FINISH THIS LINE
        encoder_id=IDK YET, # FINISH THIS LINE
        encoder_offset=IDK YET, # FINISH THIS LINE
        location_x=back_right_x,
        location_y=back_right_y,
        drive_motor_inverted=True,    
        steer_motor_inverted=False,
        encoder_inverted=IDK YET, # FINISH THIS LINE
    )