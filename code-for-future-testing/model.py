"""
The neural network: a small CNN (NVIDIA "PilotNet"-style) that maps a camera
image to (steering, throttle). Small enough to train on the Jetson itself and
to run at 50+ FPS on the Nano GPU.
"""
import cv2
import numpy as np
import torch
import torch.nn as nn

import config


class PilotNet(nn.Module):
    def __init__(self):
        super(PilotNet, self).__init__()
        self.features = nn.Sequential(
            nn.Conv2d(3, 24, 5, stride=2), nn.BatchNorm2d(24), nn.ReLU(inplace=True),
            nn.Conv2d(24, 32, 5, stride=2), nn.BatchNorm2d(32), nn.ReLU(inplace=True),
            nn.Conv2d(32, 64, 5, stride=2), nn.BatchNorm2d(64), nn.ReLU(inplace=True),
            nn.Conv2d(64, 64, 3, stride=1), nn.BatchNorm2d(64), nn.ReLU(inplace=True),
            nn.Conv2d(64, 64, 3, stride=1), nn.BatchNorm2d(64), nn.ReLU(inplace=True),
            nn.AdaptiveAvgPool2d((2, 4)),
        )
        self.head = nn.Sequential(
            nn.Flatten(),
            nn.Linear(64 * 2 * 4, 100), nn.ReLU(inplace=True), nn.Dropout(0.3),
            nn.Linear(100, 50), nn.ReLU(inplace=True),
            nn.Linear(50, 2), nn.Tanh(),          # outputs in [-1, 1]
        )

    def forward(self, x):
        return self.head(self.features(x))


def preprocess(bgr):
    """BGR uint8 frame -> float32 CHW array in [0,1], cropped and resized.
    Used identically for training and driving (very important!)."""
    h = bgr.shape[0]
    top = int(h * config.CROP_TOP_FRACTION)
    img = bgr[top:, :, :]
    img = cv2.resize(img, (config.MODEL_INPUT_W, config.MODEL_INPUT_H),
                     interpolation=cv2.INTER_AREA)
    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB).astype(np.float32) / 255.0
    return np.transpose(img, (2, 0, 1))


class AIPilot(object):
    def __init__(self, path=None):
        path = path or config.MODEL_PATH
        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        self.net = PilotNet().to(self.device)
        state = torch.load(path, map_location=self.device)
        self.net.load_state_dict(state["model"] if "model" in state else state)
        self.net.eval()
        if self.device.type == "cuda":
            self.net = self.net.half()          # FP16 = ~2x faster on the Nano
        self.last = (0.0, 0.0)

    def run(self, frame, throttle_limit):
        if frame is None:
            return 0.0, 0.0
        x = torch.from_numpy(preprocess(frame)).unsqueeze(0).to(self.device)
        if self.device.type == "cuda":
            x = x.half()
        with torch.no_grad():
            out = self.net(x)[0].float().cpu().numpy()
        steering = float(out[0])
        if config.AUTO_AI_CONSTANT_THROTTLE is not None:
            throttle = config.AUTO_AI_CONSTANT_THROTTLE
        else:
            throttle = float(out[1]) * config.MAX_THROTTLE   # model learned 0..1 of max
        throttle = min(throttle, throttle_limit)
        self.last = (steering, throttle)
        return steering, throttle
