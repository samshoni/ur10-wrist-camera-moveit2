# UR10 MoveIt2 (Simulation) + Wrist Camera in RViz (ROS 2 Humble)

This repo contains a small ROS 2 package that publishes a **wrist-mounted camera** for a UR10 MoveIt2 simulation setup:
- `tool0 -> camera_link` static TF
- `/wrist_camera/image_raw` synthetic image stream (BEST_EFFORT QoS)
- `/wrist_camera/camera_info` (BEST_EFFORT QoS)

It is meant for **RViz visualization and future perception workflows** (pick/place later).  
This repo does **not** vendor UR/MoveIt packages; it assumes you install them via apt.

---

## System
- Ubuntu 22.04
- ROS 2 Humble

---

## Dependencies (apt)
Install core UR + MoveIt + tools:

```bash
sudo apt update
sudo apt install -y \
  ros-humble-ur \
  ros-humble-ur-robot-driver \
  ros-humble-ur-moveit-config \
  ros-humble-moveit \
  ros-humble-rviz2 \
  ros-humble-ros2-control \
  ros-humble-ros2-controllers \
  ros-humble-cv-bridge \
  python3-opencv python3-numpy

Build

From the workspace root:

cd ~/ur10_moveit_ws
colcon build --symlink-install
source install/setup.bash

Run (3 terminals, in this exact order)
Terminal 1: UR10 fake driver (controllers + /joint_states)

source /opt/ros/humble/setup.bash
ros2 launch ur_robot_driver ur_control.launch.py \
  ur_type:=ur10 \
  robot_ip:=127.0.0.1 \
  use_fake_hardware:=true \
  launch_rviz:=false

Sanity check:

ros2 topic list | grep joint_states
ros2 control list_controllers

You should see /joint_states and scaled_joint_trajectory_controller active.
Terminal 2: MoveIt + RViz

source /opt/ros/humble/setup.bash
ros2 launch ur_moveit_config ur_moveit.launch.py \
  ur_type:=ur10 \
  use_fake_hardware:=true \
  launch_rviz:=true

Terminal 3: Wrist camera package

cd ~/ur10_moveit_ws
source install/setup.bash
ros2 launch wrist_cam_pkg wrist_cam.launch.py

Verify topics:

ros2 topic list | grep wrist_camera

RViz setup
Image display

    Add -> Image

    Topic: /wrist_camera/image_raw

    Set Reliability = Best Effort

Camera display

    Add -> Camera

    Image Topic: /wrist_camera/image_raw

    Camera Info Topic: /wrist_camera/camera_info

The camera TF frame is camera_link attached to tool0.
Adjust camera mount

Edit launch/wrist_cam.launch.py and change the static transform:

arguments=['0.08', '0.0', '0.03', '0', '0', '0', 'tool0', 'camera_link']

x,y,z are meters; rotation is quaternion (or RPY depending on your syntax).
Troubleshooting
RViz Camera is green but shows no image

QoS mismatch. Ensure the RViz Image/Camera display uses Best Effort reliability.
Plan works but execute fails

You likely started MoveIt without the driver, or controllers are not active.
Check:

ros2 topic list | grep joint_states
ros2 control list_controllers

Topic dropdowns are empty in RViz

The topics may not exist yet. Verify with:

ros2 topic list | grep wrist_camera

Package

src/wrist_cam_pkg

    wrist_image_pub.py: publishes synthetic image stream with frame_id=camera_link

    camera_info_pub.py: publishes camera intrinsics on /wrist_camera/camera_info

    launch/wrist_cam.launch.py: starts TF + image + camera_info


---

## 6) Initialize git and commit
```bash
cd ~/ur10_moveit_ws
git init
git add .
git status
git commit -m "Add UR10 wrist camera package for RViz (ROS2 Humble)"
