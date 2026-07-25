import rclpy
from rclpy.node import Node
from my_interfaces_pkg.srv import Multiply

class MultiplyClient(Node):
    def __init__(self):
        super().__init__('multiply_client')
        self.cli = self.create_client(Multiply, 'multiply')
        while not self.cli.wait_for_service():
            self.get_logger().info('waiting server')
        req = Multiply.Request()
        req.a = 3
        req.b = 4
        self.cli.call_async(req)
        self.get_logger().info(f'request: {req.a} * {req.b}')

def main():
    rclpy.init()
    rclpy.spin(MultiplyClient())
    rclpy.shutdown()