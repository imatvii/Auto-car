"""
Minimal PCA9685 driver using smbus2 (no Adafruit/Blinka dependency, works on
JetPack 4.x / Python 3.6).
"""
import time
from smbus2 import SMBus

MODE1 = 0x00
MODE2 = 0x01
PRESCALE = 0xFE
LED0_ON_L = 0x06

RESTART = 0x80
SLEEP = 0x10
AUTO_INCREMENT = 0x20
OUTDRV = 0x04


class PCA9685(object):
    def __init__(self, bus=1, address=0x40, freq=50, osc_hz=25000000):
        self.bus = SMBus(bus)
        self.address = address
        self.osc_hz = osc_hz
        self.freq = freq
        self._write(MODE2, OUTDRV)
        self._write(MODE1, AUTO_INCREMENT)
        time.sleep(0.005)
        self.set_frequency(freq)

    def _write(self, reg, value):
        self.bus.write_byte_data(self.address, reg, value & 0xFF)

    def _read(self, reg):
        return self.bus.read_byte_data(self.address, reg)

    def set_frequency(self, freq):
        prescale = int(round(self.osc_hz / (4096.0 * freq))) - 1
        prescale = max(3, min(255, prescale))
        old = self._read(MODE1)
        self._write(MODE1, (old & ~RESTART) | SLEEP)   # must sleep to change prescale
        self._write(PRESCALE, prescale)
        self._write(MODE1, old & ~SLEEP)
        time.sleep(0.005)
        self._write(MODE1, (old & ~SLEEP) | RESTART | AUTO_INCREMENT)
        self.freq = freq

    def set_pulse_us(self, channel, pulse_us):
        """Output a pulse of `pulse_us` microseconds on `channel` every frame."""
        ticks = int(round(pulse_us * self.freq * 4096.0 / 1000000.0))
        ticks = max(0, min(4095, ticks))
        reg = LED0_ON_L + 4 * channel
        self.bus.write_i2c_block_data(self.address, reg,
                                      [0, 0, ticks & 0xFF, (ticks >> 8) & 0x0F])

    def channel_off(self, channel):
        """No pulses at all (ESC sees 'signal lost' -> failsafe stop)."""
        reg = LED0_ON_L + 4 * channel
        self.bus.write_i2c_block_data(self.address, reg, [0, 0, 0, 0x10])

    def read_mode1(self):
        return self._read(MODE1)

    def close(self):
        self.bus.close()
