from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='depth_odev',
            executable='depth_node',
            name='depth_node',
            output='screen',
        ),
        Node(
            package='depth_odev',
            executable='safety_node',
            name='safety_node',
            output='screen',
            parameters=[{'warn_depth' : 25.0},{'critical_depth' : 45.0}]
        ),
    ])