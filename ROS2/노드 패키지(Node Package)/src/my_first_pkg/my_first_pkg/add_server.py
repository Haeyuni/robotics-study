import rclpy
from rclpy.node import Node
from my_interfaces_pkg.srv import AddTwoInts

class AddServer(Node):
    def __init__(self):
        super().__init__('add_server')
        self.create_service(AddTwoInts, 'add_two_ints', self.cb)

    def cb(self, req, res):
        res.sum = req.a + req.b
        return res

def main():
    rclpy.init()
    rclpy.spin(AddServer())
    rclpy.shutdown()