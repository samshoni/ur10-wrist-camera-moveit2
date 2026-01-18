#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from rclpy.qos import QoSProfile, QoSReliabilityPolicy, QoSHistoryPolicy
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
import cv2
import numpy as np
import time

class WristImagePub(Node):
    def __init__(self):
        super().__init__('wrist_image_pub')

        # BEST_EFFORT to match RViz default for sensor data
        qos = QoSProfile(
            reliability=QoSReliabilityPolicy.BEST_EFFORT,
            history=QoSHistoryPolicy.KEEP_LAST,
            depth=5
        )

        self.pub = self.create_publisher(Image, '/wrist_camera/image_raw', qos)
        self.bridge = CvBridge()
        self.timer = self.create_timer(1.0/15.0, self.tick)  # 15 Hz
        self.t0 = time.time()

        self.get_logger().info("Publishing /wrist_camera/image_raw at ~15 Hz (BEST_EFFORT)")

    def tick(self):
        # Create a changing synthetic frame (so you know it's live)
        img = np.zeros((480, 640, 3), dtype=np.uint8)
        t = time.time() - self.t0
        cv2.putText(img, "WRIST CAMERA (SIM)", (30, 60), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (255,255,255), 2)
        cv2.putText(img, f"t = {t:.2f}s", (30, 110), cv2.FONT_HERSHEY_SIMPLEX, 1.0, (255,255,255), 2)
        x = int(320 + 200*np.sin(t))
        cv2.circle(img, (x, 240), 25, (255,255,255), -1)

        msg = self.bridge.cv2_to_imgmsg(img, encoding='bgr8')
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.header.frame_id = 'camera_link'  # ties to your gripper camera frame
        self.pub.publish(msg)

def main():
    rclpy.init()
    node = WristImagePub()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
