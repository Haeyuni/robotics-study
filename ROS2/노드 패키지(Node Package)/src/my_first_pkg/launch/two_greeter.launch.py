from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(package='my_first_pkg', executable='greeter', name='g1', parameters=[{'who': 'alice'}]),
        Node(package='my_first_pkg', executable='greeter', name='g2', parameters=[{'who': 'bob'}]),
    ])