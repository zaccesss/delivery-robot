"""Made-up missions. Every number here is invented. That is why every answer can be checked."""

import numpy as np
import pandas as pd

from robot.energy import battery_needed

FEATURES = ["distance_m", "payload_kg", "battery_pct", "rain", "crowd", "rough_ground"]

# the three everyday kinds: how many, then the middle and the spread of each measurement
KINDS = {
    "short and light": (110, dict(distance_m=(450, 90), payload_kg=(1.2, 0.4), rain_mm=(0.4, 0.3), crowd=(0.30, 0.08), speed=(1.05, 0.06))),
    "heavy in a crowd": (90, dict(distance_m=(800, 120), payload_kg=(5.2, 0.6), rain_mm=(0.6, 0.4), crowd=(0.78, 0.08), speed=(0.70, 0.06))),
    "long in the rain": (80, dict(distance_m=(1700, 180), payload_kg=(2.4, 0.5), rain_mm=(5.0, 0.9), crowd=(0.25, 0.08), speed=(0.85, 0.06))),
}

ODD_ONES = [
    (300, 7.8, 0.2, 0.20, 0.35),
    (2600, 6.5, 0.5, 0.85, 1.00),
    (500, 1.0, 9.0, 0.95, 0.40),
    (2500, 0.5, 0.1, 0.90, 0.45),
    (1200, 8.0, 8.5, 0.15, 1.10),
    (250, 4.5, 6.5, 0.60, 1.20),
]


def chance_of_trouble(missions):
    """The true chance that a mission needs a person. A real robot would never know this."""
    spare = missions.battery_pct - battery_needed(missions.distance_m, missions.payload_kg)
    score = (-9.6
             + 0.0030 * missions.distance_m
             + 0.55 * missions.payload_kg
             + 1.8 * missions.rain
             + 1.3 * missions.crowd
             + 2.2 * missions.rough_ground
             + 0.30 * np.clip(28 - spare, 0, None)                # a low battery only hurts near the end
             + 2.0 * missions.rain * missions.rough_ground)       # wet and rough is worse than both alone
    return 1 / (1 + np.exp(-score))


def labelled_missions(count, seed):
    """Missions that each say whether they ended up needing a person."""
    rng = np.random.default_rng(seed)
    missions = pd.DataFrame({
        "distance_m": rng.integers(200, 1500, count),
        "payload_kg": rng.uniform(0.2, 7.0, count).round(1),
        "battery_pct": rng.integers(20, 101, count),
        "rain": rng.random(count) < 0.35,
        "crowd": rng.choice([0, 1, 2], count, p=[0.45, 0.35, 0.20]),
        "rough_ground": rng.random(count) < 0.25,
    }).astype({"rain": int, "rough_ground": int})
    missions["needed_help"] = (rng.random(count) < chance_of_trouble(missions)).astype(int)
    return missions


def unlabelled_missions(seed):
    """Three everyday kinds and six odd ones, shuffled. The kind is kept so it can be checked."""
    rng = np.random.default_rng(seed)
    parts = []
    for kind, (count, shape) in KINDS.items():
        part = pd.DataFrame({name: rng.normal(middle, spread, count) for name, (middle, spread) in shape.items()})
        parts.append(part.assign(kind=kind))
    odd = pd.DataFrame(ODD_ONES, columns=["distance_m", "payload_kg", "rain_mm", "crowd", "speed"]).assign(kind="odd")
    missions = pd.concat([*parts, odd], ignore_index=True)
    missions["rain_mm"] = missions.rain_mm.clip(lower=0)
    return missions.sample(frac=1, random_state=seed).reset_index(drop=True)
