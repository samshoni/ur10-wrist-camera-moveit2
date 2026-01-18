#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from rclpy.qos import QoSProfile, QoSReliabilityPolicy, QoSHistoryPolicy
from sensor_msgs.msg import CameraInfo

class CamInfoPub(Node):
    def __init__(self):
        super().__init__('wrist_camera_info_pub')

        qos = QoSProfile(
            reliability=QoSReliabilityPolicy.BEST_EFFORT,
            history=QoSHistoryPolicy.KEEP_LAST,
            depth=5
        )
        self.pub = self.create_publisher(CameraInfo, '/wrist_camera/camera_info', qos)
        self.timer = self.create_timer(0.05, self.tick)  # 20 Hz

        self.msg = CameraInfo()
        self.msg.header.frame_id = 'camera_link'
        self.msg.width = 640
        self.msg.height = 480
        self.msg.distortion_model = 'plumb_bob'
        self.msg.d = [0.0, 0.0, 0.0, 0.0, 0.0]
        self.msg.k = [525.0, 0.0, 319.5,
                      0.0, 525.0, 239.5,
                      0.0, 0.0, 1.0]
        self.msg.r = [1.0, 0.0, 0.0,
                      0.0, 1.0, 0.0,
                      0.0, 0.0, 1.0]
        self.msg.p = [525.0, 0.0, 319.5, 0.0,
                      0.0, 525.0, 239.5, 0.0,
                      0.0, 0.0, 1.0, 0.0]

        self.get_logger().info("Publishing /wrist_camera/camera_info (BEST_EFFORT)")

    def tick(self):
        self.msg.header.stamp = self.get_clock().now().to_msg()
        self.pub.publish(self.msg)

def main():
    rclpy.init()
    node = CamInfoPub()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
