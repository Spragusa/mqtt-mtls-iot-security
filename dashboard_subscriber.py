import json
from datetime import datetime
import paho.mqtt.client as mqtt


TOPIC = "hydroficient/grandmarina/#"


def print_header():
    print("\n" + "=" * 60)
    print("  GRAND MARINA WATER MONITORING DASHBOARD")
    print("  Connected at:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    print("=" * 60)


def display_reading(data: dict):
    location = data.get("location", "Unknown")
    device_id = data.get("device_id", "Unknown")
    timestamp = data.get("timestamp", "N/A")
    counter = data.get("counter", "N/A")

    up = float(data.get("pressure_upstream", 0))
    down = float(data.get("pressure_downstream", 0))
    flow = float(data.get("flow_rate", 0))
    diff = up - down

    print("\n" + "─" * 40)
    print(f"  Location:  {location}")
    print(f"  Device ID: {device_id}")
    print(f"  Time:      {timestamp}")
    print(f"  Count:     #{counter}")
    print("─" * 40)
    print(f"  Pressure (upstream):   {up:6.1f} PSI")
    print(f"  Pressure (downstream): {down:6.1f} PSI")
    print(f"  Flow rate:             {flow:6.1f} gal/min")
    print(f"  Pressure differential: {diff:6.1f} PSI")


def on_connect(client, userdata, flags, reason_code, properties):
    if reason_code == 0:
        print_header()
        client.subscribe(TOPIC)
    else:
        print(f"Failed to connect (reason_code={reason_code})")


def on_message(client, userdata, msg):
    payload_text = msg.payload.decode(errors="replace")

    try:
        data = json.loads(payload_text)
        # Only treat it like a sensor reading if it has expected keys
        if isinstance(data, dict) and "device_id" in data and "timestamp" in data:
            display_reading(data)
        else:
            print(f"\n[JSON] {msg.topic}")
            print(f"      {payload_text}")
    except json.JSONDecodeError:
        print(f"\n[RAW] {msg.topic}")
        print(f"      {payload_text}")


def main():
    print("Connecting to broker...")
    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
    client.on_connect = on_connect
    client.on_message = on_message

    client.tls_set(
    ca_certs="certs/ca.pem",
    certfile="certs/device-001.pem",
    keyfile="certs/device-001-key.pem",
    )
    client.connect("localhost", 8883)
    client.loop_forever()


if __name__ == "__main__":
    main()
