import rclpy, time
from rclpy.node import Node
from rclpy.action import ActionServer
from my_interfaces_pkg.action import CountUntill

class CountServer(Node):
    def __init__(self):
        super().__init__('count_server')
        self._srv = ActionServer(
            self, CountUntill, 'count_until', self.execute_cb)

    def execute_cb(self, gh):
        fb = CountUntill.Feedback()
        for i in range(1, gh.request.target + 1):
            fb.current = i
            gh.publish_feedback(fb)
            time.sleep(1.0)
        gh.succeed()
        res = CountUntill.Result()
        res.reached = True
        return res

def main():
    rclpy.init()
    rclpy.spin(CountServer)
    rclpy.shutdown()