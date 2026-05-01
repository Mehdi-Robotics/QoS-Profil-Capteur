import rclpy
from rclpy.node import Node
from rclpy.qos import (
    QoSProfile,
    QoSReliabilityPolicy,
    QoSHistoryPolicy,
    QoSDurabilityPolicy,
)
from geometry_msgs.msg import Twist

# QoS adapté commandes critiques :
# - RELIABLE     : chaque commande DOIT être reçue (retransmission si perte)
# - KEEP_LAST 10 : buffer de 10 commandes pour absorber les pics
# - VOLATILE     : pas besoin de rejouer les anciennes commandes pour un nouveau subscriber
COMMAND_QOS = QoSProfile(
    reliability=QoSReliabilityPolicy.RELIABLE,
    history=QoSHistoryPolicy.KEEP_LAST,
    depth=10,
    durability=QoSDurabilityPolicy.VOLATILE,
)


class CommandPublisher(Node):
    def __init__(self):
        super().__init__('command_publisher')
        self._pub = self.create_publisher(Twist, '/cmd_vel', COMMAND_QOS)
        self._timer = self.create_timer(0.1, self._publish_command)
        self._count = 0
        self.get_logger().info(
            'Command publisher démarré (QoS: RELIABLE | KEEP_LAST depth=10 | VOLATILE)'
        )

    def _publish_command(self):
        msg = Twist()
        msg.linear.x = 0.5
        msg.angular.z = 0.0
        self._pub.publish(msg)
        self._count += 1
        if self._count % 10 == 0:
            self.get_logger().info(f'Commande publiée {self._count} fois — linear.x=0.5')


def main(args=None):
    rclpy.init(args=args)
    node = CommandPublisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
