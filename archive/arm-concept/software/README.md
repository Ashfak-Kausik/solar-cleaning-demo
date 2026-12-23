# Software

Planned ROS 2 (Humble) workspace:

| Package | Job |
|---|---|
| `pvc_description` | URDF of pedestal or carrier, xArm 6, end effector, crawler, test table |
| `pvc_perception` | panel edge and tilt from the head camera; handle pose from the wrist camera |
| `pvc_handoff` | guarded place and retrieve with the F/T sensor (gravity compensation, Cartesian impedance, 4 N touch threshold) |
| `pvc_crawler` | micro-ROS firmware for the ESP32-S3: lane pattern, edge stop, slip detection |
| `pvc_mission` | state machine: dock, place, clean, retrieve, dock |

Arm driver: UFACTORY `xarm_ros2`. Status: empty; the browser demo (`../index.html`) shows the intended mission logic.
