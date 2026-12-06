# ROS 2 Workspace Plan

No ROS 2 distribution, base driver or campus map has been verified, so no fabricated URDF, map or Nav2 parameters are included.

Planned packages:
- egspec_robot_bringup: launch/configuration and robot description.
- egspec_base_interface: serial protocol to MCU and odometry.
- egspec_campus_navigation: Nav2 configuration and destination action.
- egspec_perception: LiDAR/camera integration and building recognition.

Create the workspace after confirming OS + ROS 2 compatibility and actual sensor/drive interfaces.
