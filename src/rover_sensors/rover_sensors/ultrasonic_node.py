import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32
import random

class UltrasonicNode(Node):
    def __init__(self):
        super().__init__('ultrasonic_node')
        self.publisher_ = self.create_publisher(Float32, 'ultrasonic/distance', 10)
        self.timer = self.create_timer(1.0, self.publish_distance)
        self.get_logger().info("Ultrasonic sensor node started.")

    def publish_distance(self):
        msg = Float32()
        msg.data = random.uniform(5.0, 100.0)  # fake cm distance
        self.publisher_.publish(msg)
        self.get_logger().info(f"Ultrasonic distance: {msg.data:.2f} cm")

def main(args=None):
    rclpy.init(args=args)
    node = UltrasonicNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
