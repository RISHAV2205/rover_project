from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='rover_sensors',
            executable='ultrasonic_node',  # <-- correct name
            name='ultrasonic_node',
            output='screen'
        ),
        Node(
            package='rover_sensors',
            executable='ir_node',          # add IR node
            name='ir_node',
            output='screen'
        ),
        Node(
            package='rover_sensors',
            executable='camera_node',      # add Camera node
            name='camera_node',
            output='screen'
        )
    ])
