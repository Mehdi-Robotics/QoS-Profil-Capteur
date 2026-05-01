import math

import rclpy
from rclpy.node import Node
from rclpy.qos import (
    QoSDurabilityPolicy,
    QoSHistoryPolicy,
    QoSProfile,
    QoSReliabilityPolicy,
)
from sensor_msgs.msg import LaserScan

# Même QoS que le subscriber pour être compatibles
LIDAR_QOS = QoSProfile(
    reliability=QoSReliabilityPolicy.BEST_EFFORT,
    history=QoSHistoryPolicy.KEEP_LAST,
    depth=1,
    durability=QoSDurabilityPolicy.VOLATILE,
)


class FakeLidarPublisher(Node):
    def __init__(self):
        super().__init__('fake_lidar_publisher')
        self._pub = self.create_publisher(LaserScan, '/scan', LIDAR_QOS)
        self._timer = self.create_timer(0.05, self._publish_scan)  # 20 Hz
        self._tick = 0.0
        self.get_logger().info('Fake LiDAR publisher démarré — 20 Hz sur /scan')

    def _publish_scan(self):
        msg = LaserScan()
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.header.frame_id = 'laser'
        msg.angle_min = -math.pi
        msg.angle_max = math.pi
        msg.angle_increment = math.pi / 180.0  # 1 degré par rayon
        msg.scan_time = 0.05
        msg.range_min = 0.1
        msg.range_max = 10.0

        num_rays = 360
        msg.ranges = [
            1.5 + 0.5 * math.sin(i * math.pi / 180.0 + self._tick)
            for i in range(num_rays)
        ]

        self._pub.publish(msg)
        self._tick += 0.1

def main(args=None):
    rclpy.init(args=args)
    node = FakeLidarPublisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
