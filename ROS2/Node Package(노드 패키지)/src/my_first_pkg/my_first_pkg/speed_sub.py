import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32

class SpeedSub(Node):
    def __init__(self):
        super().__init__('speed_sub')
        self.sub = self.create_subscription(Float32, 'speed', self.on_msg, 10)

    def on_msg(self, msg):
        self.get_logger().info('receive: '+str(msg.data))


def main():
    rclpy.init()
    rclpy.spin(SpeedSub())
    rclpy.shutdown()