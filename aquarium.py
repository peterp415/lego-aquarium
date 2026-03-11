# Aquarium animation

#
# Motors stuff
#
# motor connections etc are defined there
import motors

#
# Button stuff
#
# The pushbutton uses GPIO 17 (Pin 11) switched to 3.3v (Pin 1 or 17)
# Using the servo hat, connected to breakout pins for those.

import RPi.GPIO as GPIO
import time

# Disable warnings (optional)
GPIO.setwarnings(False)

# Select GPIO mode (BCM mode refers to the GPIO pin numbers, not board header numbers)
GPIO.setmode(GPIO.BCM)

# Define the GPIO pin the button is connected to
BUTTON_PIN = 17 
# Set a semaphore to guard against multiple button presses
BUTTON_CALLBACK_RUNNING = False

# Set up the button pin as an input with an internal pull-down resistor.
# When the button is pressed, it connects the pin to 3.3V (HIGH signal).
GPIO.setup(BUTTON_PIN, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)

# Define a callback function to be executed when the event is detected
def button_callback(channel):
    global BUTTON_CALLBACK_RUNNING
    print("Button was pushed!")
    if not BUTTON_CALLBACK_RUNNING:
        BUTTON_CALLBACK_RUNNING = True
        # Run the animation
        print("Running animation")
        motors.run_animation()
        print("Finished animation")
        BUTTON_CALLBACK_RUNNING = False

# Add event detection to the button pin
# GPIO.RISING detects the change from LOW to HIGH (button press with a pull-down resistor)
# bouncetime prevents multiple detections from a single physical button press due to contact bounce
GPIO.add_event_detect(BUTTON_PIN, GPIO.RISING, callback=button_callback, bouncetime=200)

try:
    print("Waiting for button press... (Press Ctrl+C to exit)")
    # Keep the script running indefinitely while waiting for events
    while True:
        time.sleep(1)

except KeyboardInterrupt:
    # Clean up GPIO settings when the script is stopped by the user
    GPIO.cleanup()
    print("Program exited and GPIO cleaned up.")

