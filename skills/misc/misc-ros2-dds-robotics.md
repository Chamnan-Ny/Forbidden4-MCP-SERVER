---
id: misc-ros2-dds-robotics
name: ROS/ROS2 and DDS robotics security analysis
description: "Inspect ROS/ROS2 graphs, topics, services, actions, DDS discovery, rosbag captures, SROS2 policies, and robot firmware artifacts for spoofing, command injection, or data extraction."
category: misc
triggers: ["ros", "ros2", "rclcpp", "rclpy", "dds", "rosbag", "sros2", "robot operating system", "fastdds", "cyclonedds", "rosparam"]
tools: ["python3"]
optional_tools: ["python3", "ros2", "rosbag", "rqt_graph", "fastdds", "tshark", "strings"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 89
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [misc-category-overview, misc-hardware-rf-sdr-ics-pipeline]
references: [skill:misc-category-overview, skill:misc-hardware-rf-sdr-ics-pipeline]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://docs.ros.org/en/rolling/"
source_license: "Reference-documentation"
---
# ROS/ROS2 and DDS robotics security analysis

Use for authorized robot/ROS labs, rosbag files, launch/config artifacts, or robot firmware dumps.

## Workflow

1. **Identify ROS version and graph.** Look for ROS 1 (`roscore`, `rosmaster`, XMLRPC ports 11311, `.launch`, `rosparam`) vs ROS 2 (`rclcpp`/`rclpy`, `ros2`, `DDS`, `RMW_IMPLEMENTATION`, `FASTRTPS_DEFAULT_PROFILES_FILE`, `CYCLONEDDS_URI`). Extract package manifests, node names, topics, services, actions, QoS profiles, and message types (`sensor_msgs`, `geometry_msgs`, `std_msgs`, custom `.msg`/`.srv`/`.action`).
2. **Analyze config and bags.** Parse `rosbag` SQLite/rosbag2 metadata (`metadata.yaml`, `.db3`, `.mcap`) for topics, message counts, timestamps, parameters, TF transforms, images, and command topics. Check launch files for unsafe `shell=True`, topic remaps, namespace/security overrides, and exposed debug interfaces.
3. **Assess DDS exposure.** Check domain ID, discovery multicast/unicast, peer lists, `allowlist`, and SROS2 keystore/permissions (`enclave`, `governance`, `permissions.xml`, CA/cert/key). Test whether unauthenticated participants can subscribe to sensitive topics or publish commands/actions in the lab.
4. **Find attack paths.** Prioritize command/control topics (`cmd_vel`, `joint_trajectory`, `/set_parameter`, services, action goals), navigation/map leaks, camera/LiDAR privacy data, TF/odometry spoofing, and parameter overrides that alter safety limits. Inspect firmware for hardcoded Wi-Fi/ROS credentials and debug ports.
5. **Verify safely.** In a lab/simulator, publish only controlled marker messages or read existing data, and record node/topic/message evidence. Never send commands to real robots or public DDS domains.

## Research basis

- Primary reference: https://docs.ros.org/en/rolling/ and https://design.ros2.org/
- Secondary reference: https://docs.ros.org/en/rolling/Concepts/Intermediate/About-Domain-ID.html and https://design.ros2.org/articles/ros2_dds_security.html
- Original workflow synthesis; no third-party code or extended text copied.

## Safe local probe

```python
from pathlib import Path

path = Path(r"{attachment}")
data = path.read_bytes()[:2_000_000] if path.is_file() else b""
lower = data.lower()
terms = [b"ros2", b"rclcpp", b"rclpy", b"dds", b"rosbag", b"sros2", b"fastdds", b"cyclonedds", b"cmd_vel", b"metadata.yaml"]
hits = [t.decode() for t in terms if t in lower]
print("artifact:", path.name, "size:", path.stat().st_size if path.is_file() else 0, "ros_signals:", hits)
print("next: inspect launch/package files, rosbag topics, DDS QoS/permissions, command topics")
```
