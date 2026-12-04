# OTA Firmware Signing, Dual-Partition Safety & Fleet Recovery

Fail-safe Over-The-Air update architecture preventing field bricking across ESP-IDF, MCUboot/Zephyr, and embedded Linux targets.

---

## 1. Dual-Slot A/B Bootloader & Automatic Rollback

Never flash single-bank firmware live in place on remote hardware:
1. Partition non-volatile flash symmetrically (`ota_0` / `ota_1` or MCUboot primary/secondary slots + scratch/swap).
2. Stream compressed firmware blocks over HTTPS (`TLS >= 1.2` with verified server cert) directly to the **inactive slot**, updating running flash SHA-256 incrementally without buffering whole binaries in SRAM.
3. Configure hardware/bootloader watchdog (`BOOT_PENDING_VERIFY`) before switching boot target and resetting.

---

## 2. Cryptographic Authenticity & Anti-Rollback Enforcement

- **Signature Verification First**: Verify ECDSA-P256 / Ed25519 signature over `(firmware_version + image_sha256 + board_hw_rev)` inside the immutable bootloader before booting any image.
- **Hardware Version Gate**: Reject firmware targeting a mismatched board hardware ID or downgraded security epoch (`anti_rollback_counter` stored in one-time programmable eFuse / TrustZone monotonic NV counter).

---

## 3. Self-Test Window & Brownout Watchdog Guard

Upon first boot into an unconfirmed OTA slot:
1. Arm a hardware watchdog timeout (`e.g. 45s`) BEFORE initializing peripheral drivers.
2. Execute a deterministic health check (storage mount, primary I2C/SPI sensor WHO_AM_I register read, network/MQTT broker ACK).
3. **Commit or Revert**:
   - All critical health checks pass -> call `esp_ota_mark_app_valid_cancel_rollback()` / `boot_write_img_confirmed()`.
   - Any check stalls, panics, or triggers brownout/watchdog reset -> bootloader decrements retry counter (`0`) and reverts unconditionally to the last confirmed working partition.
4. Keep stack-watermark (`uxTaskGetStackHighWaterMark`) and brownout reset reason telemetry (`esp_reset_reason()`) in persistent RTC/NVS crash logs uploaded on recovery.

