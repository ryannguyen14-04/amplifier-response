"""Single-pole amplifier model. Gain in V/V, frequency in Hz."""
from math import hypot, log10, atan, degrees


def measure(hz, peak=.25, gain=10, cutoff=1000, rail=2):
    if min(hz, peak) < 0 or min(gain, cutoff, rail) <= 0:
        raise ValueError("Invalid sweep parameters")
    ratio = hz / cutoff
    magnitude = gain / hypot(1, ratio)
    return 20 * log10(magnitude), -degrees(atan(ratio)), peak * magnitude > rail


if __name__ == "__main__":
    print("Hz,gain_dB,phase_deg,clipped")
    for f in (10, 100, 500, 1000, 2000, 5000, 10000):
        db, phase, clipped = measure(f)
        print(f"{f},{db:.2f},{phase:.2f},{clipped}")
