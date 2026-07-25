import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32

class BatterySub(Node):
    def __init__(self):
        super().__init__('battery_sub')
        self.sub = self.create_subscription(Int32, 'battery', self.on_msg, 10)

    def on_msg(self, msg):
        self.get_logger().info('receive: '+str(msg.data))

def main():
    rclpy.init()
    rclpy.spin(BatterySub())
    rclpy.shutdown()