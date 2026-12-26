"""速度を送るノードと、判定するノードを一度に起動する."""
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


def generate_launch_description():
    return LaunchDescription([
        # 起動するときに friction:=0.4 のように変えられる値
        DeclareLaunchArgument(
            'friction', default_value='0.7',
            description='路面の摩擦係数(乾いた道 0.7、雨の道 0.4 が目安)'),
        DeclareLaunchArgument(
            'caution_ratio', default_value='0.6',
            description='限界の速度の何割を超えたら「注意」にするか'),
        Node(
            package='curve_speed',
            executable='curve_checker',
            output='screen',
            parameters=[{
                'friction': ParameterValue(
                    LaunchConfiguration('friction'), value_type=float),
                'caution_ratio': ParameterValue(
                    LaunchConfiguration('caution_ratio'), value_type=float),
            }]),
        Node(
            package='curve_speed',
            executable='car_sender',
            output='screen'),
    ])
