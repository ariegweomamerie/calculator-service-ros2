cmake_minimum_required(VERSION 3.8)
project(calculator_srv2)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

# find dependencies
find_package(ament_cmake REQUIRED)
find_package(rclpy REQUIRED)
find_package(rosidl_default_generators REQUIRED)

# Generate service interface
rosidl_generate_interfaces(${PROJECT_NAME}
  "srv/Calc.srv"
)


# Install Python package
ament_python_install_package(calculator_srv)


# Install server script (rename to drop .py)
install(PROGRAMS
  calculator_srv/calculator_server.py
  DESTINATION lib/${PROJECT_NAME}
  RENAME calculator_server
)

# Install client script (rename to drop .py)
install(PROGRAMS
  calculator_srv/calculator_client.py
  DESTINATION lib/${PROJECT_NAME}
  RENAME calculator_client
)

if(BUILD_TESTING)
  find_package(ament_lint_auto REQUIRED)
  # the following line skips the linter which checks for copyrights
  # comment the line when a copyright and license is added to all source files
  set(ament_cmake_copyright_FOUND TRUE)
  # the following line skips cpplint (only works in a git repo)
  # comment the line when this package is in a git repo and when
  # a copyright and license is added to all source files
  set(ament_cmake_cpplint_FOUND TRUE)
  ament_lint_auto_find_test_dependencies()
endif()

ament_export_dependencies(rosidl_default_runtime)
ament_package()