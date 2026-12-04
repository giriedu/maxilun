# Cross-Platform Mobile Engineering (Flutter, React Native, KMP)

Engineering architecture for Flutter, React Native (New Architecture), and Kotlin Multiplatform focused on frame budget (60/120 FPS), background concurrency, offline persistence, and platform bridge type safety.

---

## 1. Flutter & Dart Engineering

- **Render & Allocation Discipline**: Mark static subtrees `const`, scope animations/repaints inside `RepaintBoundary` around high-frequency custom painters, and avoid heavy `saveLayer()` calls (`Opacity`, blur clips) inside scrolling lists.
- **Background Isolates (`Isolate.run`)**: Offload JSON decoding, image resizing, and local SQLite compression off the UI isolate cleanly:
  ```dart
  Future<List<Item>> parseItems(String rawJson) async {
    return await Isolate.run(() => parseJsonInBackground(rawJson));
  }
  ```
- **Typed Platform Channels**: Use Pigeon-generated codecs over untyped dynamic `MethodChannel` maps where complex structs cross into Kotlin/Swift; always surface native failures as typed `PlatformException`.

---

## 2. React Native (New Architecture, Hermes & JSI)

- **Fabric & TurboModules**: Target New Architecture + Hermes bytecode precompilation so synchronous C++ JSI native bindings eliminate legacy asynchronous bridge serialization queues.
- **UI-Thread Gestures & Frame Budget**: Drive continuous swipe/drag physics through `react-native-reanimated` (`useSharedValue` worklets) + `react-native-gesture-handler`, never streaming pointer deltas over React `setState`.
- **High-Throughput Virtualization**: Use `@shopify/flash-list` with explicit `estimatedItemSize` and memoized cell components instead of legacy `FlatList` for uneven feeds.

---

## 3. Kotlin Multiplatform (KMP) Boundaries

- **Shared Core vs Native UI**: Share domain entities, validation, offline-first sync engines (`SQLDelight` + WAL), and networking (`Ktor` with explicit TLS pinning & timeouts) inside `commonMain`, while keeping navigation and visual surfaces native (`Jetpack Compose` on Android, `SwiftUI` on iOS).
- **Structured Coroutines & Swift Interop**: Cancel coroutine scopes cleanly alongside Swift lifecycle (`Task` / SKIE `AsyncStream` wrappers) so native iOS view-controller dismissal cancels inflight KMP network jobs automatically.
- **Minimal `expect` / `actual`**: Confine `expect`/`actual` exclusively to OS primitives (secure Keychain / EncryptedSharedPreferences keystore, UUID/clock hooks, hardware sensors).

---

## 4. Offline-First Sync & Release Integrity

- **Optimistic Outbox Queue**: Enqueue offline mutations in durable encrypted SQLite storage with client-generated idempotency UUIDs and exponential retry backoff; replay deterministically on connectivity restore (`WorkManager` / `BGProcessingTask`).
- **Sensitive Data Storage**: Store OAuth refresh tokens strictly inside hardware-backed Keychain / Android Keystore (`EncryptedSharedPreferences`), never plain `UserDefaults` / `AsyncStorage`.
