"""Can the robot finish a trip on the battery it has?"""

START_PCT = 2.0
PCT_PER_100_M = 1.2
PCT_PER_KG = 0.8
RESERVE_PCT = 10.0


def battery_needed(distance_m, payload_kg):
    return START_PCT + PCT_PER_100_M * distance_m / 100 + PCT_PER_KG * payload_kg


def can_finish(battery_pct, distance_m, payload_kg, reserve=RESERVE_PCT):
    return battery_pct - battery_needed(distance_m, payload_kg) >= reserve
