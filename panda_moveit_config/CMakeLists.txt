cmake_minimum_required(VERSION 3.22)
project(panda_moveit_config)

find_package(ament_cmake REQUIRED)
  find_package(rclcpp REQUIRED)
find_package(moveit_visual_tools REQUIRED)                        #Added##
find_package(moveit_ros_planning_interface REQUIRED)   #Added##
find_package(moveit_task_constructor_core REQUIRED)    #Added##

ament_package()

#Added##
add_executable(robotic_arm_moveit src/robotic_arm_moveit.cpp)
ament_target_dependencies(robotic_arm_moveit moveit_task_constructor_core moveit_visual_tools moveit_ros_planning_interface rclcpp)
#####

#Added##
install(TARGETS
  robotic_arm_moveit
  DESTINATION lib/${PROJECT_NAME}) 
#####   

install(
  DIRECTORY launch
  DESTINATION share/${PROJECT_NAME}
  PATTERN "setup_assistant.launch" EXCLUDE)
install(DIRECTORY config DESTINATION share/${PROJECT_NAME})
install(FILES .setup_assistant DESTINATION share/${PROJECT_NAME})
