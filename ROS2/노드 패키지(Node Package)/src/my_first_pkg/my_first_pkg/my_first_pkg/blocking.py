import rclpy
import time
from rclpy.node import Node

class Blocking(Node):
    def __init__(self):
        super().__init__('blocking')
        self.create_timer(0.5, self.fast)
        self.create_timer(1.0, self.slow)

    def fast(self):
        self.get_logger().info('fast')

    def slow(self):
        time.sleep(3.0)
        self.get_logger().info('slow end')

def main():
    rclpy.init()
    rclpy.spin(Blocking())
    rclpy.shutdown()