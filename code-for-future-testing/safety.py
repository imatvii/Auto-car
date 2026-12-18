"""
Lidar-based collision guard. Applied to EVERY mode (manual, AI, lidar pilot),
so even a bad model or a laggy phone cannot drive the car into a wall.
"""
import config
from car.lidar import Lidar


class SafetyGuard(object):
    def __init__(self, lidar):
        self.lidar = lidar
        self.status = "ok"
        self.front_mm = None

    def filter(self, steering, throttle):
        """Return (steering, throttle) after collision protection."""
        if not config.SAFETY_ENABLED or self.lidar is None:
            self.status = "disabled"
            return steering, throttle

        if not self.lidar.is_alive():
            # No lidar data -> do not allow forward motion in auto modes;
            # caller decides. We just flag it.
            self.status = "lidar-offline"
            self.front_mm = None
            return steering, throttle

        ranges = self.lidar.get_ranges()
        if throttle >= 0:
            center = steering * config.SAFETY_STEER_LOOK_DEG
        else:
            center = 180 - steering * config.SAFETY_STEER_LOOK_DEG  # reversing
        dist = Lidar.min_distance(ranges, center, config.SAFETY_HALF_ANGLE_DEG)
        self.front_mm = dist

        if throttle != 0:
            if dist < config.STOP_DISTANCE_MM:
                self.status = "STOP %d mm" % dist
                return steering, 0.0
            if dist < config.SLOW_DISTANCE_MM:
                k = (dist - config.STOP_DISTANCE_MM) / float(
                    config.SLOW_DISTANCE_MM - config.STOP_DISTANCE_MM)
                self.status = "slow %d mm" % dist
                return steering, throttle * max(0.3, k)
        self.status = "ok"
        return steering, throttle
