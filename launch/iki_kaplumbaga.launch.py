import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    yaml_dosyasi = os.path.join(
        get_package_share_directory('launch_py'),
        'config', 'iki_kaplumbaga.yaml')

    return LaunchDescription([
        DeclareLaunchArgument('hiz1', default_value='1.5'),
        DeclareLaunchArgument('hiz2', default_value='0.8'),
        Node(
            package='turtlesim',
            executable='turtlesim_node',
            namespace='kt1',
        ),
        Node(
            package='turtlesim',
            executable='turtlesim_node',
            namespace='kt2',
        ),
        Node(
            package='launch_py',
            executable='daire_param',
            namespace='kt1',
            parameters=[yaml_dosyasi, {'linear_x': LaunchConfiguration('hiz1')}],
        ),
        Node(
            package='launch_py',
            executable='daire_param',
            namespace='kt2',
            parameters=[yaml_dosyasi, {'linear_x': LaunchConfiguration('hiz2')}],
        ),
    ])
