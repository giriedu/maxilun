# IoT Connectivity & Protocol Engineering (MQTT, BLE, Modbus, Cellular)

Deterministic communication protocols, offline durability ring buffers, mTLS security, and half-duplex bus timing for resource-constrained embedded targets.

---

## 1. MQTT v5 / TLS Telemetry & Offline Buffering

- **Mutual TLS (`mTLS`) & Root CA Pinning**: Use port `8883` with flash-stored root CA + per-device X.509 client certificate (or ATECC608 secure element). Validate NTP/RTC wall time before TLS handshake verification so expired-clock failures do not falsely reject valid certs.
- **Last Will & Testament (LWT) + QoS Calibration**:
  - Register retained LWT (`devices/<id>/status` -> `{"online":false}`) at connect setup.
  - Use `QoS 0` for high-frequency continuous sensor telemetry; reserve `QoS 1` (with explicit deduplication ID) for alerts, billing counters, and actuation commands.
- **Decorrelated Jitter Reconnect Backoff**: Wait `min(MAX_BACKOFF, base * 2^attempt) + random_jitter` after Wi-Fi/broker drop to avoid thundering-herd broker storms across fleet power restorations.
- **Flash / FRAM Offline Ring Buffer**: Persist critical unsent QoS 1 events into a wear-leveled NVS/LittleFS circular ring buffer when disconnected; drain oldest-first FIFO upon reconnect.

---

## 2. Bluetooth Low Energy (BLE GATT)

- **Service Taxonomy & Power Efficiency**: Group telemetry by explicit 128-bit Service UUIDs; prefer `Notify`/`Indicate` over client read-polling to preserve radio sleep windows.
- **MTU & Chunk Framing**: Request ATT MTU negotiation (`247`–`517` bytes) after link setup, keep characteristic notifications bounded within negotiated `MTU - 3`, and verify bond/pairing MITM flags (`LE Secure Connections`) before permitting write actuation characteristics.

---

## 3. Industrial Modbus RTU & RS-485 Bus Timing

- **Exact DE/RE Line Driver Release**: Assert RS-485 `DE` before loading UART TX, wait strictly until hardware shift-register complete (`UART_TX_DONE` / STM32 `TC` / `TEMT`, NOT buffer-empty `TXE`) before deasserting `DE`, otherwise trailing stop-bits corrupt the final CRC byte.
- **Inter-Frame Silent Gap (`3.5` char times)** & CRC-16 (`0xA001`): Enforce bus turnaround spacing, verify CRC-16 before touching coil/register handlers, and isolate malformed frames cleanly in bus metrics.
