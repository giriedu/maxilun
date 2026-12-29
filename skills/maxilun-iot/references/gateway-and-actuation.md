# Industrial Gateways & Actuator Commands

Use this for software between field devices and applications, and for any path that makes something move, heat, or switch. Bus timing and MQTT session setup on the microcontroller stay in `iot-protocols-connectivity.md`.

---

## 1. Protocol Mapping

Read the device manual and the live configuration before choosing a library.

| Protocol | Verify | Typical mistake |
|---|---|---|
| Modbus | function code, unit ID, word and byte order, sign, scale | Register label `40001` is protocol address `0` |
| Serial or TCP | framing, length, checksum, timeout | Treating one read as one message |
| OPC UA | endpoint, security policy, certificate trust, NodeId, status code | Accepting any certificate to get connected |
| MQTT | topic, QoS, retained flag, session expiry | A retained command that runs again after every reconnect |

Use the value **with** its quality. An OPC UA reading with a bad status, or a sensor timeout, is missing data and never `0`.

Namespace indexes in OPC UA can change between servers; resolve them from the namespace URI.

## 2. Normalized Reading

Each reading carries: device ID, metric, value, unit, source time, received time, sequence when available, quality, and schema version. Keep both times; a buffered reading arrives late and must not look live.

- Respect the device's poll limit. Combine registers rather than polling faster.
- Reconnect with backoff and jitter.
- Bound the offline queue and decide what is dropped when it is full. Keep alarms ahead of routine telemetry.
- One gateway owns each serial line.

## 3. Commands Are Not Telemetry

Use separate topics, credentials, and code paths for control. Every command carries an ID, target, value, issuer, issue time, and **expiry**.

The receiver checks, in order: issuer allowed, target on the allowlist, value inside limits, not expired, ID not already handled, interlocks satisfied. Then it acts.

Distinguish four results: received, accepted, executed, **confirmed by a sensor**. A broker acknowledgement proves delivery to the broker only.

After a write timeout, read the state back before sending again. Prefer "set to 40%" to "increase by 10%", because repeating it is harmless.

## 4. Safe State

Define what each output does at boot, on reset, on lost communication, on an invalid sensor, and on an expired command. Implement it in the device or PLC so it holds when the gateway is down.

Limits, interlocks, and emergency stop stay in hardware or the PLC. Neither a cloud rule nor a language model replaces them. A model may suggest a setpoint; the controller enforces the range.

## 5. Proof

Start with a simulator or read-only access. Test a split frame, a bad checksum, a disconnect during a write, a duplicate and an expired command, a clock jump, a full queue, and recovery after power loss. Moving real equipment needs approval and someone on site.

State what was simulated and what was observed on hardware. Software tests do not certify physical safety.
