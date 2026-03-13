import time
import json
import paho.mqtt.client as mqtt
from water_sensor import WaterSensor

DEVICE_ID = "GM-HYDROLOGIC-01"
LOCATION = "main-building"
TOPIC = f"hydroficient/grandmarina/sensors/{LOCATION}/readings"
INTERVAL = 2

def main():
    sensor = WaterSensor(DEVICE_ID)

    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)

    client.tls_set(
        ca_certs="certs/ca.pem",
        certfile="certs/device-001.pem",
        keyfile="certs/device-001-key.pem",
    )

    client.connect("localhost", 8883)
    client.loop_start()

    # Header (prints once)
    print(f"Starting device: {DEVICE_ID}")
    print(f"Location: {LOCATION}")
    print(f"Publishing to: {TOPIC}")
    print(f"Interval: {INTERVAL} seconds")
    print("-" * 40)

    try:
        while True:
            reading = sensor.get_reading()

            # publish JSON to MQTT
            client.publish(TOPIC, json.dumps({
                **reading,
                "location": LOCATION,   # add this so the dashboard can show location
            }))

            # Pretty line output (matches the example given)
            print(
                f"[{reading['counter']}] Pressure: "
                f"{reading['pressure_upstream']}/{reading['pressure_downstream']} PSI, "
                f"Flow: {reading['flow_rate']} gal/min"
            )

            time.sleep(INTERVAL)

    except KeyboardInterrupt:
        print("\nStopping publisher...")
        client.loop_stop()
        client.disconnect()

if __name__ == "__main__":
    main()
