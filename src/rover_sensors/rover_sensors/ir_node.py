import rclpy
from rclpy.node import Node
from std_msgs.msg import Bool
import random

class IRNode(Node):
    def __init__(self):
        super().__init__('ir_node')
        self.publisher_ = self.create_publisher(Bool, 'ir/obstacle', 10)
        self.timer = self.create_timer(1.0, self.publish_obstacle)
        self.get_logger().info("IR sensor node started.")

    def publish_obstacle(self):
        msg = Bool()
        msg.data = random.choice([True, False])  # fake detection
        self.publisher_.publish(msg)
        self.get_logger().info(f"Obstacle detected: {msg.data}")

def main(args=None):
    rclpy.init(args=args)
    node = IRNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
