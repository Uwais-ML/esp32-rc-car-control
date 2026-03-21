from machine import Pin, PWM, mem32, freq
import network
import socket
import time

# -------------------------
# CONFIG
# -------------------------
OBSTACLE_THRESHOLD = 15
CURRENT_SPEED = 750

# -------------------------
# POWER & STABILITY
# -------------------------
freq(160000000)
time.sleep(1)

try:
    mem32[0x3FF480d4] = 0
    print("Stability: Brownout Disabled")
except:
    pass

# -------------------------
# HARDWARE SETUP
# -------------------------
IN1, IN2 = Pin(12, Pin.OUT), Pin(14, Pin.OUT)
IN3, IN4 = Pin(27, Pin.OUT), Pin(26, Pin.OUT)

ENA = PWM(Pin(13), freq=500)
ENB = PWM(Pin(25), freq=500)

trig = Pin(32, Pin.OUT)
echo = Pin(33, Pin.IN)

# -------------------------
# MOTOR CONTROL
# -------------------------
def set_motors(s1, s2, d1, d2, d3, d4):
    ENA.duty(0)
    ENB.duty(0)

    IN1.value(d1)
    IN2.value(d2)
    IN3.value(d3)
    IN4.value(d4)

    time.sleep_ms(20)

    ENA.duty(s1)
    ENB.duty(s2)

def stop(): set_motors(0, 0, 0, 0, 0, 0)
def forward(): set_motors(CURRENT_SPEED, CURRENT_SPEED, 1, 0, 1, 0)
def backward(): set_motors(CURRENT_SPEED, CURRENT_SPEED, 0, 1, 0, 1)
def left(): set_motors(CURRENT_SPEED, CURRENT_SPEED, 0, 1, 1, 0)
def right(): set_motors(CURRENT_SPEED, CURRENT_SPEED, 1, 0, 0, 1)

# -------------------------
# ULTRASONIC SENSOR
# -------------------------
def get_distance():
    trig.off()
    time.sleep_us(2)

    trig.on()
    time.sleep_us(10)
    trig.off()

    timeout_us = 20000

    start = time.ticks_us()
    while echo.value() == 0:
        if time.ticks_diff(time.ticks_us(), start) > timeout_us:
            return 400

    pulse_start = time.ticks_us()
    while echo.value() == 1:
        if time.ticks_diff(time.ticks_us(), pulse_start) > timeout_us:
            return 400

    duration = time.ticks_diff(time.ticks_us(), pulse_start)
    return (duration * 0.0343) / 2

# -------------------------
# WIFI SERVER
# -------------------------
def setup_wifi():
    ap = network.WLAN(network.AP_IF)
    ap.active(True)
    ap.config(essid="ESP32_ROBOT", password="password123", authmode=3)

    print("AP Active:", ap.ifconfig()[0])

    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind(('', 80))
    s.listen(1)
    s.settimeout(0.5)

    return s

# -------------------------
# COMMAND HANDLER
# -------------------------
COMMANDS = {
    "/F": forward,
    "/B": backward,
    "/L": left,
    "/R": right,
    "/S": stop
}

# -------------------------
# MAIN LOOP
# -------------------------
def main():
    server = setup_wifi()
    print("Robot Ready...")

    while True:
        # Safety check
        if get_distance() < OBSTACLE_THRESHOLD:
            stop()

        # Handle commands
        try:
            conn, addr = server.accept()
            request = conn.recv(1024).decode()

            for key in COMMANDS:
                if key in request:
                    COMMANDS[key]()
                    break

            conn.send('HTTP/1.1 200 OK\n\nOK')
            conn.close()

        except OSError:
            pass

# Run
main()
