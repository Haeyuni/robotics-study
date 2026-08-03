import rclpy
from rclpy.node import Node
from my_interfaces_pkg.srv import AddTwoInts

class AddClient(Node):
    def __init__(self):
        super().__init__('add_client')
        self.cli = self.create_client(AddTwoInts, 'add_two_ints')
        while not self.cli.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Waiting Server...')
        req = AddTwoInts.Request()
        req.a = 3
        req.b = 4
        self.cli.call_async(req)
        self.get_logger().info(f'request: {req.a} + {req.b}')

def main():
    rclpy.init() 
    rclpy.spin(AddClient())
    rclpy.shutdown()