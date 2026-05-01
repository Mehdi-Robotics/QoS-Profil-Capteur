import rclpy
from rclpy.node import Node
from rclpy.qos import (
    QoSProfile,
    QoSReliabilityPolicy,
    QoSHistoryPolicy,
    QoSDurabilityPolicy,
)
from sensor_msgs.msg import LaserScan

# QoS adapté LiDAR haute fréquence :
# - BEST_EFFORT  : on accepte de perdre des paquets, on veut la donnée la plus récente
# - KEEP_LAST 1  : uniquement le dernier scan, inutile de bufferiser
# - VOLATILE     : pas besoin des messages passés pour un nouveau subscriber
LIDAR_QOS = QoSProfile(
    reliability=QoSReliabilityPolicy.BEST_EFFORT,
    history=QoSHistoryPolicy.KEEP_LAST,
    depth=1,
    durability=QoSDurabilityPolicy.VOLATILE,
)


class LidarSubscriber(Node):
    def __init__(self):
        super().__init__('lidar_subscriber')
        self._sub = self.create_subscription(
            LaserScan,
            '/scan',
            self._scan_callback,
            LIDAR_QOS,
        )
        self.get_logger().info(
            'LiDAR subscriber démarré (QoS: BEST_EFFORT | KEEP_LAST depth=1 | VOLATILE)'
        )

    def _scan_callback(self, msg: LaserScan):
        valid = [r for r in msg.ranges if msg.range_min < r < msg.range_max]
        min_range = min(valid) if valid else float('inf')
        self.get_logger().info(
            f'Scan reçu — {len(msg.ranges)} rayons, distance min valide: {min_range:.2f} m'
        )


def main(args=None):
    rclpy.init(args=args)
    node = LidarSubscriber()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
