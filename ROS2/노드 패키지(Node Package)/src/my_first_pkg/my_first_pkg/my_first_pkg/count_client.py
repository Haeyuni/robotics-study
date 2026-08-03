import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient
from my_interfaces_pkg.action import CountUntil


class CountClient(Node):

    def __init__(self):
        super().__init__('count_client')
        self._cli = ActionClient(self, CountUntil, 'count_until')
        self._cli.wait_for_server()

        goal = CountUntil.Goal()
        goal.target = 5

        fut = self._cli.send_goal_async(
            goal,
            feedback_callback=self.on_fb
        )
        fut.add_done_callback(self.on_goal)

    def on_fb(self, msg):
        self.get_logger().info(
            '진행 : ' + str(msg.feedback.current)
        )

    def on_goal(self, fut):
        gh = fut.result()

        if not gh.accepted:
            self.get_logger().info('목표 거절')
            return

        gh.get_result_async().add_done_callback(self.on_result)

    def on_result(self, fut):
        result = fut.result().result
        self.get_logger().info(
            '결과 reached = ' + str(result.reached)
        )


def main():
    rclpy.init()
    rclpy.spin(CountClient())
    rclpy.shutdown()