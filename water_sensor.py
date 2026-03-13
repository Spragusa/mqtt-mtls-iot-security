import random
from datetime import datetime, timezone

"""START: This module simulates a Hydroficient HYDROLOGIC water sensor."""
class WaterSensor:
    def __init__(self, device_id: str):
        self.device_id = device_id
        # Counter initialization
        self.counter = 0
        # Add base values for pressure and flow
        self.base_pressure_up = 82.0
        self.base_pressure_down = 76.0
        self.base_flow = 40.0
        # Base values for realistic variation

    def get_reading(self) -> dict:
        self.counter += 1

        return {
            "device_id": self.device_id,
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "counter": self.counter,
            "pressure_upstream": round(self.base_pressure_up + random.uniform(-2, 2), 1),
            "pressure_downstream": round(self.base_pressure_down + random.uniform(-2, 2), 1),
            "flow_rate": round(self.base_flow + random.uniform(-3, 3), 1)
        }

    def get_leak_reading(self) -> dict:
        reading = self.get_reading()
        reading["flow_rate"] = round(random.uniform(80, 120), 1)
        return reading

    def get_blockage_reading(self) -> dict:
        reading = self.get_reading()
        reading["pressure_upstream"] = round(random.uniform(85, 95), 1)
        reading["pressure_downstream"] = round(random.uniform(30, 50), 1)
        return reading

    def get_stuck_reading(self) -> dict:
        reading = self.get_reading()
        stuck_value = 82.0
        reading["pressure_upstream"] = stuck_value
        reading["pressure_downstream"] = stuck_value
        reading["flow_rate"] = stuck_value
        return reading
"""END: This module simulates a Hydroficient HYDROLOGIC water sensor."""
