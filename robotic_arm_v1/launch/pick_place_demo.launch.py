from launch import LaunchDescription
from launch_ros.actions import Node
from moveit_configs_utils import MoveItConfigsBuilder


def generate_launch_description():
    moveit_config = MoveItConfigsBuilder("robotic_arm", package_name="robotic_arm_v1").to_dict()

    pick_place_demo = Node(
        package="robotic_arm_v1",
        # executable="moveit_interface",
        executable="robotic_arm_moveit",
        output="screen",
        parameters=[
            moveit_config,
        ],
    )

    return LaunchDescription([pick_place_demo])