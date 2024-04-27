cmake_minimum_required(VERSION 3.22)
project(robotic_arm_v3)

find_package(ament_cmake REQUIRED)
  find_package(rclcpp REQUIRED)
find_package(moveit_visual_tools REQUIRED)                        #Added##
find_package(moveit_ros_planning_interface REQUIRED)   #Added##
find_package(moveit_task_constructor_core REQUIRED)    #Added##

ament_package()

#Added##
add_executable(robotic_arm_moveit src/robotic_arm_moveit.cpp)
ament_target_dependencies(robotic_arm_moveit moveit_visual_tools moveit_ros_planning_interface rclcpp)

add_executable(linear_movement src/linear_movement.cpp)
ament_target_dependencies(linear_movement moveit_task_constructor_core moveit_ros_planning_interface rclcpp)

add_executable(cartesian_planning src/cartesian_planning.cpp)
ament_target_dependencies(cartesian_planning moveit_visual_tools moveit_ros_planning_interface rclcpp)
#####

#Added##
install(TARGETS
  cartesian_planning
  linear_movement
  robotic_arm_moveit
  DESTINATION lib/${PROJECT_NAME}) 
#####   

install(
  DIRECTORY launch src
  DESTINATION share/${PROJECT_NAME}
  PATTERN "setup_assistant.launch" EXCLUDE)
install(DIRECTORY config DESTINATION share/${PROJECT_NAME})
install(FILES .setup_assistant DESTINATION share/${PROJECT_NAME})
