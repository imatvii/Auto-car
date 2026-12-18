"""
"Follow the gap" autopilot: works with NO training. Picks the heading with
the most clearance (slightly preferring straight ahead) and steers toward it.
Great first autonomous test and a fallback when you have no AI model yet.
"""
import config
from car.lidar import Lidar


class LidarPilot(object):
    def __init__(self, lidar):
        self.lidar = lidar
        self.target_deg = 0

    def run(self, throttle_limit):
        if self.lidar is None or not self.lidar.is_alive():
            return 0.0, 0.0
        ranges = [min(r, config.GAP_MAX_RANGE_MM) if r > 0 else 0.0
                  for r in self.lidar.get_ranges()]

        best_score, best_deg = -1e9, 0
        for heading in range(-config.GAP_FOV_DEG, config.GAP_FOV_DEG + 1, 2):
            clearance = Lidar.min_distance(ranges, heading, config.GAP_WINDOW_DEG,
                                           default=config.GAP_MAX_RANGE_MM)
            score = clearance - config.GAP_STRAIGHT_BIAS * abs(heading)
            if score > best_score:
                best_score, best_deg = score, heading
        self.target_deg = best_deg

        steering = max(-1.0, min(1.0, best_deg / float(config.GAP_MAX_STEER_DEG)))
        throttle = min(config.GAP_CRUISE_THROTTLE, throttle_limit)
        throttle *= (1.0 - 0.5 * abs(steering))   # slow down in turns
        return steering, throttle
