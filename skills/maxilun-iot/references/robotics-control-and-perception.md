# Robotics: Control, Navigation & Perception

Use this for robot software: ROS 2 nodes, kinematics, navigation, manipulation, and the vision or sensor fusion feeding them. Command safety rules in `gateway-and-actuation.md` apply to every actuator here.

Never guess a pin, torque, payload, joint limit, or safety rating. Take it from the datasheet, the URDF, or a measurement, and name the source.

---

## 1. Frames, Units & Time

Most robot bugs that look like control problems are frame or time errors.

- SI units: metres, radians, seconds. In ROS, a body frame has x forward, y left, z up (REP 103).
- Mobile robots use `map` → `odom` → `base_link` (REP 105). `odom` is continuous and drifts; `map` corrects and may jump. Control on `odom`.
- One node publishes each transform. Two publishers make the robot flicker between poses.
- Stamp data with acquisition time, not the time of processing. Look up the transform at that stamp.
- Simulation needs simulated time enabled in every node.

## 2. ROS 2 Practice

- Match the installed distribution. ROS 1 examples do not carry over, and APIs change between ROS 2 releases.
- Topics for streams, services for quick requests, actions for long goals that can be cancelled.
- Incompatible QoS gives a connected-looking graph and no messages. Compare both ends with `ros2 topic info -v`.
- Do not block a callback. Use callback groups and a suitable executor, or an action.
- Use lifecycle nodes for hardware so configure and activate are separate steps.

## 3. Control Layers

| Layer | Typical rate | Owns |
|---|---|---|
| Task or AI planner | seconds | goals |
| Motion planner | 1 to 20 Hz | a path that avoids collisions |
| Controller | 50 to 1000 Hz | tracking, limits |
| Drive or safety hardware | hardware | current limit, emergency stop |

A language model or learned policy stays in the top layer, or passes through a controller that can veto it. It never sits inside a loop that needs guaranteed timing.

Limit position, velocity, acceleration, and force per operating mode. A velocity command expires; when none arrives within the timeout, stop. After a reconnect, discard old commands. Exactly one source holds control at a time, and changing it is explicit.

## 4. Perception

- Calibrate intrinsics and extrinsics, version the files, and check reprojection error after any mechanical change. A pixel with depth is not a world coordinate until both are applied.
- Synchronize sensors by timestamp and set the largest acceptable gap.
- Output the detection with confidence or covariance, frame, stamp, and validity. "Nothing detected" and "camera failed" are different messages.
- Split datasets by session, site, or object. Neighbouring video frames in both train and test give a false score. Training rules: `../../maxilun-ai/references/machine-learning-lifecycle.md`.
- Choose the metric by use: recall for obstacles, pose error for grasping, identity switches for tracking.
- Measure sensor-to-output delay on the target computer, not only frames per second. A fast pipeline working from an old queue is still late.
- In fusion, reject outliers, handle a missing sensor, and check that the reported uncertainty matches the real error.

## 5. Order of Testing

1. Unit tests for kinematics, transforms, and limits, including a forward-inverse round trip.
2. Replay recorded data, so results can be compared.
3. Simulation with sensor noise and delay.
4. Hardware, reading only.
5. Hardware moving: approved, low speed, clear area, emergency stop within reach.

Inject a lost sensor, a stale command, a time jump, a wrong calibration, and a crashed planner. Report which stage was reached. Passing in simulation does not prove the hardware, and software tests are not a safety certification.
