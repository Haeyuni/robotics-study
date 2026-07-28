import rclpy
from rclpy.node import Node

class Greeter(Node):
    def __init__(self):
        super().__init__('greeter')
        self.declare_parameter('who', 'world')
        self.create_timer(1.0, self.tick)

    def tick(self):
        who = self.get_parameter('who').value
        self.get_logger().info('hello, '+who)

def main():
    rclpy.init()
    rclpy.spin(Greeter())
    rclpy.shutdown()