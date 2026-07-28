# 보통 이 파일을 사용해서 시스템을 킨다고 하네요 부팅한다고 생각하면 될 것 같아요
from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(package='my_first_pkg', executable='talker'),
        Node(package='my_first_pkg', executable='listener'),
        Node(package='my_first_pkg', executable='greeter', parameters=[{'who': 'robot'}]),        
    ])