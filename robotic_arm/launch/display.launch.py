import os
from ament_index_python.packages import get_package_share_directory

from launch  import LaunchDescription
from launch.substitutions import LaunchConfiguration
from launch.actions import IncludeLaunchDescription, DeclareLaunchArgument
from launch_ros.actions import Node
from launch.launch_description_sources import PythonLaunchDescriptionSource
import xacro
from moveit_configs_utils import MoveItConfigsBuilder

# Try without Xacro Next time

def generate_launch_description():
    pkg_path = get_package_share_directory('robotic_arm')
    file_subpath = 'urdf/arm_assembly_1.urdf'
    default_model_path = os.path.join(pkg_path,file_subpath)
    robot_description_raw = xacro.process_file(default_model_path).toxml()
    default_rviz_config_path = os.path.join(pkg_path, 'rviz/urdf.rviz')

    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource([os.path.join(
            get_package_share_directory('gazebo_ros'), 'launch'), '/gazebo.launch.py']), 
    )

    robot_state_publisher_node = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        parameters=[{'robot_description': robot_description_raw,
        'use_sim_time': True}]
    )

    joint_state_publisher_gui_node = Node(
        package='joint_state_publisher_gui',
        executable='joint_state_publisher_gui',
        name='joint_state_publisher_gui'
    )

    # spawn_entity = Node(package='gazebo_ros', 
    #                     executable='spawn_entity.py',
    #                     arguments=['-topic', '/robot_description',
    #                             '-entity', 'robotic_arm'],
    #                     output='screen')
    
    rviz2_node = Node(
        name='rviz2',
        package='rviz2',
        executable='rviz2',
        output='screen',
        arguments=['-d', LaunchConfiguration('rvizconfig')],
    )

    return LaunchDescription([
        DeclareLaunchArgument(name='rvizconfig', default_value=default_rviz_config_path,
                                            description='Absolute path to rviz config file'),
        gazebo,
        robot_state_publisher_node,
        # spawn_entity,
        joint_state_publisher_gui_node,
        rviz2_node
    ])