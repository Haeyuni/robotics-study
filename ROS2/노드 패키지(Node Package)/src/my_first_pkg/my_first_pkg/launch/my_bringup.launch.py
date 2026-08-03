from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(package='my_first_pkg', executable='talker'),
        Node(package='my_first_pkg', executable='listener'),
        Node(package='my_first_pkg', executable='greeter', parameters=[{'who': 'robot'}]),        
        Node(package='my_first_pkg', executable='blocking_fixed'),
    ])