import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/leiwen/ROS2/ros2bookcode/chapt7/chapt7_ws/install/fishbot_application'
