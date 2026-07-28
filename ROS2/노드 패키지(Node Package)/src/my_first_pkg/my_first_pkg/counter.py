import rclpy
from rclpy.node import Node

class Counter(Node):
    def __init__(self):
        super().__init__('counter')
        self.n = 0
        self.create_timer(1.0, self.tick)

    def tick(self):
        self.n += 1
        self.get_logger().info('count: ' + str(self.n))

def main():
    rclpy.init()
    rclpy.spin(Counter())
    rclpy.shutdown()