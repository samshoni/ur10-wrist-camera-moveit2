from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    static_tf = Node(
        package='tf2_ros',
        executable='static_transform_publisher',
        arguments=['0.08', '0.0', '0.03', '0', '0', '0', 'tool0', 'camera_link'],
        output='screen'
    )

    wrist_image = Node(
        package='wrist_cam_pkg',
        executable='wrist_image_pub',
        output='screen'
    )

    cam_info = Node(
        package='wrist_cam_pkg',
        executable='camera_info_pub',
        output='screen'
    )

    return LaunchDescription([static_tf, wrist_image, cam_info])

