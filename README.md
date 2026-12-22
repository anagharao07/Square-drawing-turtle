# Square-drawing-turtle
A begiinner-friendly ROS2 prooject built using turtlesim and python.It demonstrates basic robot motion control by publishing velcity cmmands to make the turtle move in a square pattern

# How to Run
## Build the package
colcon build --packages-select square_project
## Source the workspace
source install/setup.bash
## Start Turtlesim
ros2 run turtlesim turtlesim_nde
## Run the square drawing node
-source the workspace 
ros2 run square_project square
