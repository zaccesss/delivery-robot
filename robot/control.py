"""Keeping the wheels at the right speed when a ramp slows them down."""

TARGET = 0.80           # metres a second
BASE_DRIVE = 40.0       # per cent, enough to hold the target on flat ground
SPEED_PER_PCT = 0.02    # the speed each per cent of drive settles at
RESPONSE = 0.5          # how much of the gap closes in one step


def drive_percent(error, total_error=0.0, gain=50.0, memory_gain=0.0, cap=60.0):
    """The base drive plus a push for the error now and a push for the error so far."""
    return min(cap, max(0.0, BASE_DRIVE + gain * error + memory_gain * total_error))


def climb(gain=50.0, memory_gain=0.0, slowdown=0.30, ramp_at=3, steps=30, cap=60.0):
    """Speed and drive at every step. The ramp starts at step ramp_at and never ends."""
    speed, total = TARGET, 0.0
    speeds, drives = [speed], []
    for step in range(steps):
        error = TARGET - speed
        total += error
        drive = drive_percent(error, total, gain, memory_gain, cap)
        settles_at = max(0.0, SPEED_PER_PCT * drive - (slowdown if step >= ramp_at else 0.0))
        speed += RESPONSE * (settles_at - speed)
        speeds.append(speed)
        drives.append(drive)
    return speeds, drives
