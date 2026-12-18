"""
Raspberry Pi Camera V2 (IMX219) on the Jetson CSI port, via GStreamer.
Uses the OpenCV that ships with JetPack (do NOT pip install opencv-python,
it has no GStreamer support).
"""
import threading
import time
import cv2
import config


def gstreamer_pipeline(sensor_id, cap_w, cap_h, fps, out_w, out_h, flip):
    return (
        "nvarguscamerasrc sensor-id=%d ! "
        "video/x-raw(memory:NVMM), width=%d, height=%d, framerate=%d/1, format=NV12 ! "
        "nvvidconv flip-method=%d ! "
        "video/x-raw, width=%d, height=%d, format=BGRx ! "
        "videoconvert ! video/x-raw, format=BGR ! "
        "appsink drop=true max-buffers=1 sync=false"
        % (sensor_id, cap_w, cap_h, fps, flip, out_w, out_h)
    )


class Camera(object):
    def __init__(self):
        pipeline = gstreamer_pipeline(config.CAMERA_SENSOR_ID,
                                      config.CAMERA_CAPTURE_W, config.CAMERA_CAPTURE_H,
                                      config.CAMERA_FPS,
                                      config.CAMERA_OUT_W, config.CAMERA_OUT_H,
                                      config.CAMERA_FLIP)
        self.cap = cv2.VideoCapture(pipeline, cv2.CAP_GSTREAMER)
        if not self.cap.isOpened():
            raise RuntimeError("Could not open CSI camera. Check ribbon cable and "
                               "run: sudo systemctl restart nvargus-daemon")
        self.frame = None
        self.frame_id = 0
        self.fps = 0.0
        self._lock = threading.Lock()
        self._running = True
        self._thread = threading.Thread(target=self._loop, daemon=True)
        self._thread.start()

    def _loop(self):
        count, t0 = 0, time.time()
        while self._running:
            ok, frame = self.cap.read()
            if not ok:
                time.sleep(0.01)
                continue
            with self._lock:
                self.frame = frame          # new array each time, safe to share
                self.frame_id += 1
            count += 1
            if time.time() - t0 >= 1.0:
                self.fps = count / (time.time() - t0)
                count, t0 = 0, time.time()

    def read(self):
        """Return (latest_frame_or_None, frame_id)."""
        with self._lock:
            return self.frame, self.frame_id

    def stop(self):
        self._running = False
        self._thread.join(timeout=2)
        self.cap.release()
