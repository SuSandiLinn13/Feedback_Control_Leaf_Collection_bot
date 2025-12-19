from flask import Flask
import RPi.GPIO as GPIO
import time

app = Flask(__name__)

# ====== GPIO SETUP ======
IN1 = 17  # Left motor forward
IN2 = 18  # Left motor backward
IN3 = 22  # Right motor forward
IN4 = 23  # Right motor backward

GPIO.setmode(GPIO.BCM)
GPIO.setup(IN1, GPIO.OUT)
GPIO.setup(IN2, GPIO.OUT)
GPIO.setup(IN3, GPIO.OUT)
GPIO.setup(IN4, GPIO.OUT)

def all_stop():
    GPIO.output(IN1, GPIO.LOW)
    GPIO.output(IN2, GPIO.LOW)
    GPIO.output(IN3, GPIO.LOW)
    GPIO.output(IN4, GPIO.LOW)

# ====== Motor Control Functions ======
def left_forward():
    GPIO.output(IN1, GPIO.HIGH)
    GPIO.output(IN2, GPIO.LOW)
    print("Left motor → FORWARD")

def left_backward():
    GPIO.output(IN1, GPIO.LOW)
    GPIO.output(IN2, GPIO.HIGH)
    print("Left motor → BACKWARD")

def left_stop():
    GPIO.output(IN1, GPIO.LOW)
    GPIO.output(IN2, GPIO.LOW)
    print("Left motor → STOP")

def right_forward():
    GPIO.output(IN3, GPIO.HIGH)
    GPIO.output(IN4, GPIO.LOW)
    print("Right motor → FORWARD")

def right_backward():
    GPIO.output(IN3, GPIO.LOW)
    GPIO.output(IN4, GPIO.HIGH)
    print("Right motor → BACKWARD")

def right_stop():
    GPIO.output(IN3, GPIO.LOW)
    GPIO.output(IN4, GPIO.LOW)
    print("Right motor → STOP")

# ====== Flask Routes ======
@app.route("/left/forward")
def api_left_forward():
    left_forward()
    return "Left motor: forward"

@app.route("/left/backward")
def api_left_backward():
    left_backward()
    return "Left motor: backward"

@app.route("/left/stop")
def api_left_stop():
    left_stop()
    return "Left motor: stop"

@app.route("/right/forward")
def api_right_forward():
    right_forward()
    return "Right motor: forward"

@app.route("/right/backward")
def api_right_backward():
    right_backward()
    return "Right motor: backward"

@app.route("/right/stop")
def api_right_stop():
    right_stop()
    return "Right motor: stop"

# ====== MAIN ======
if __name__ == "__main__":
    try:
        print("Booting Python Motor Server...")
        app.run(host="0.0.0.0", port=5000)  # Access from same network or hotspot
    except KeyboardInterrupt:
        print("Stopping...")
    finally:
        all_stop()
        GPIO.cleanup()
