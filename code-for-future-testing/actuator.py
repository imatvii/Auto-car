"""
Steering + throttle output through the PCA9685.
steering: -1 (full left) .. +1 (full right)
throttle: -1 (full reverse/brake) .. +1 (full forward)
"""
import config
from car.pca9685 import PCA9685


def _clamp(v, lo, hi):
    return max(lo, min(hi, v))


def _map(value, low_us, center_us, high_us):
    value = _clamp(value, -1.0, 1.0)
    if value >= 0:
        return center_us + value * (high_us - center_us)
    return center_us + (-value) * (low_us - center_us)


class Car(object):
    def __init__(self):
        self.pca = PCA9685(bus=config.I2C_BUS,
                           address=config.PCA9685_ADDRESS,
                           freq=config.PWM_FREQ_HZ,
                           osc_hz=config.PCA9685_OSC_HZ)
        self.steering = 0.0
        self.throttle = 0.0
        self.stop()   # output neutral immediately so the ESC can arm

    def set(self, steering, throttle):
        self.steering = _clamp(float(steering), -1.0, 1.0)
        self.throttle = _clamp(float(throttle), -config.MAX_REVERSE, config.MAX_THROTTLE)
        self.pca.set_pulse_us(config.STEERING_CHANNEL,
                              _map(self.steering, config.STEERING_LEFT_US,
                                   config.STEERING_CENTER_US, config.STEERING_RIGHT_US))
        self.pca.set_pulse_us(config.THROTTLE_CHANNEL,
                              _map(self.throttle, config.THROTTLE_REVERSE_US,
                                   config.THROTTLE_NEUTRAL_US, config.THROTTLE_FORWARD_US))

    def stop(self):
        self.set(0.0, 0.0)

    def close(self):
        try:
            self.stop()
        finally:
            self.pca.close()
