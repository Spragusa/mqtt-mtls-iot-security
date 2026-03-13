# Secure MQTT IoT Pipeline with mTLS

This project demonstrates how to secure an IoT MQTT pipeline using TLS encryption and mutual TLS (mTLS) device authentication.

The system simulates HYDROLOGIC water monitoring sensors and implements certificate-based device identity verification to prevent unauthorized devices from connecting.

## Security Features

- TLS encrypted MQTT communication
- Mutual TLS (mTLS) device authentication
- Private Certificate Authority
- Certificate lifecycle management
- Identity attack simulations
- Performance benchmarking

## Identity Attack Tests

The system was tested against four identity scenarios:

| Scenario | Result |
|------|------|
| Valid certificate | Connection successful |
| No certificate | Connection rejected |
| Wrong CA | Connection rejected |
| Expired certificate | Connection rejected |

## Performance Benchmark

Connection overhead:

| Mode | Average |
|-----|-----|
| TLS | 10.3 ms |
| mTLS | 10.8 ms |

Message latency:

| Mode | Average |
|-----|-----|
| TLS | 0.8 ms |
| mTLS | 0.8 ms |

Result: mTLS adds negligible overhead while providing strong device authentication.

## Technologies Used

- Python
- MQTT
- Mosquitto
- TLS / mTLS
- OpenSSL
- Paho MQTT

## Author

Sam Sprague  
Portland, Oregon
