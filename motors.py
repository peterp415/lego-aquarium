import math
import time
from adafruit_servokit import ServoKit

kit = ServoKit(channels=16)
motors = {
  'Chest': {
    'channel':        4,   # Servo for chest on channel 4
    'max_angle':      90,
    'cycles_per_run': 5
  },
  'Bigfish': {
    'channel':        5,   # Servo for bigfish on channel 5
    'max_angle':      90,
    'cycles_per_run': 4
  },
  'Tendrils': {
    'channel':        6,   # Servo for tendrils on channel 6
    'max_angle':      90,
    'cycles_per_run': 3
  }
}

debugging = False
def debug(msg):
  global debugging
  if debugging:
    print(msg)

def run_animation():
  global kit
  global motors

  # step through a run pattern of 360 degrees, taking a certain number of seconds
  # and calculating motor angles for each motor per step
  seconds_per_run = 15         # total time the run should take
  step_size = 1                # make this a factor of 360 (there are many)

  #one motor vars for testing
  #CHEST_MOTOR = 4    # Servo for chest on channel 4
  #BIGFISH_MOTOR = 5  # Servo for bigfish on channel 5
  #TENDRIL_MOTOR = 6  # Servo for tendrils on channel 6
  #max_angle = 90               # amplitude of motion
  #cycles_per_run = 2           # use an int to return to the start

  for phi in range(0,360+step_size,step_size):  # start and end at 0,360 to return motors to start positions
    # (1-cos)/2 goes from 0 to 1 to 0
    # i think in degrees, motors lib does too, math lib uses radians
    #one motor for testing
    #angle = max_angle * ( 1-math.cos(math.radians(phi*cycles_per_run)) ) / 2
    #kit.servo[CHEST_MOTOR].angle = angle
    #debug(angle)
    for name,motor in motors.items():
      angle = motor['max_angle'] * ( 1-math.cos(math.radians(phi*motor['cycles_per_run'])) ) / 2
      kit.servo[motor['channel']].angle = angle
      debug(f"{name} on {motor['channel']} to {angle}")
    time.sleep(seconds_per_run / (360 / step_size))  # steps = (360 / step_size)

if __name__ == "__main__":
  debugging = True
  run_animation()

