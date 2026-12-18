"""
RPLidar reader running in a background thread.

Angle convention used everywhere in this project (after offset correction):
    0 deg = straight ahead, +90 = right, 180 = behind, 270 (= -90) = left
(RPLidar angles increase clockwise, which matches "positive = right").
"""
import logging
import threading
import time
import config

log = logging.getLogger("lidar")


def signed_angle(a):
    a = a % 360
    return a - 360 if a > 180 else a


class Lidar(object):
    def __init__(self, port=None, baudrate=None):
        self.port = port or config.LIDAR_PORT
        self.baudrate = baudrate or config.LIDAR_BAUD
        self.offset = config.LIDAR_FORWARD_OFFSET_DEG
        self.ranges = [0.0] * 360      # mm, 0 = no data
        self.stamps = [0.0] * 360
        self.last_scan_time = 0.0
        self.scan_count = 0
        self._lock = threading.Lock()
        self._running = False
        self._thread = None

    def start(self):
        self._running = True
        self._thread = threading.Thread(target=self._loop, daemon=True)
        self._thread.start()
        return self

    def _loop(self):
        from rplidar import RPLidar
        while self._running:
            lidar = None
            try:
                lidar = RPLidar(self.port, baudrate=self.baudrate, timeout=3)
                if hasattr(lidar, "clean_input"):
                    lidar.clean_input()
                log.info("RPLidar connected: %s", lidar.get_info())
                for scan in lidar.iter_scans(max_buf_meas=3000, min_len=5):
                    if not self._running:
                        break
                    now = time.time()
                    with self._lock:
                        for _quality, angle, dist in scan:
                            if dist < config.LIDAR_MIN_DIST_MM:
                                continue
                            i = int(round(angle - self.offset)) % 360
                            self.ranges[i] = dist
                            self.stamps[i] = now
                        self.last_scan_time = now
                        self.scan_count += 1
            except Exception as e:   # serial glitches are common: reconnect
                log.warning("Lidar error: %s (reconnecting)", e)
                time.sleep(1.0)
            finally:
                if lidar is not None:
                    for fn in ("stop", "stop_motor", "disconnect"):
                        try:
                            getattr(lidar, fn)()
                        except Exception:
                            pass

    def is_alive(self):
        return time.time() - self.last_scan_time < 1.0

    def get_ranges(self):
        """360 distances in mm (index = angle, 0 = ahead). 0 means no valid data."""
        now = time.time()
        with self._lock:
            return [r if now - s < config.LIDAR_MAX_AGE_S else 0.0
                    for r, s in zip(self.ranges, self.stamps)]

    @staticmethod
    def min_distance(ranges, center_deg, half_width_deg, default=99999.0):
        """Closest return within center +/- half_width degrees."""
        best = default
        c = int(round(center_deg))
        w = int(round(half_width_deg))
        for a in range(c - w, c + w + 1):
            r = ranges[a % 360]
            if 0 < r < best:
                best = r
        return best

    def stop(self):
        self._running = False
        if self._thread:
            self._thread.join(timeout=3)
