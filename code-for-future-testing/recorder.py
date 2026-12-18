"""
Saves training data while you drive: one JPEG per frame + a CSV row with
the steering / throttle you were commanding at that moment.
"""
import csv
import os
import time
import cv2
import config


class Recorder(object):
    def __init__(self):
        self.active = False
        self.session_dir = None
        self._csv = None
        self._writer = None
        self.count = 0

    def start(self):
        if self.active:
            return
        name = time.strftime("session_%Y%m%d_%H%M%S")
        self.session_dir = os.path.join(config.DATA_DIR, name)
        os.makedirs(os.path.join(self.session_dir, "images"))
        self._csv = open(os.path.join(self.session_dir, "labels.csv"), "w")
        self._writer = csv.writer(self._csv)
        self._writer.writerow(["image", "steering", "throttle", "timestamp"])
        self.count = 0
        self.active = True

    def record(self, frame, steering, throttle):
        if not self.active or frame is None:
            return
        if abs(throttle) < config.RECORD_MIN_THROTTLE:
            return
        fname = "%06d.jpg" % self.count
        cv2.imwrite(os.path.join(self.session_dir, "images", fname), frame,
                    [cv2.IMWRITE_JPEG_QUALITY, 90])
        # throttle stored as fraction of MAX_THROTTLE so the model output is 0..1
        self._writer.writerow([fname, "%.4f" % steering,
                               "%.4f" % (throttle / config.MAX_THROTTLE),
                               "%.3f" % time.time()])
        self.count += 1

    def stop(self):
        if not self.active:
            return
        self.active = False
        self._csv.close()
        self._csv = None
