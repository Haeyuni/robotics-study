import rclpy
from rclpy.node import Node
from my_interfaces_pkg.srv import Multiply

class MultiplyServer(Node):
    def __init__(self):
        super().__init__('multiply_server')
        self.create_service(Multiply, 'multiply', self.cb)

    def cb(self, req, res):
        res.result = req.a * req.b
        return res

def main():
    rclpy.init()
    rclpy.spin(MultiplyServer())
    rclpy.shutdown()