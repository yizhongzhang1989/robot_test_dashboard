"""Launch the robot_test_dashboard web bench.

Run AFTER the robot is up (so ``/robot_description``, ``/joint_states`` and
``/controller_manager`` exist). The node serves a 3D dashboard that discovers
the robot's controllers and lets you activate one and jog it to verify the
robot moves correctly.

    ros2 launch robot_test_dashboard dashboard.launch.py            # :8200
    ros2 launch robot_test_dashboard dashboard.launch.py \
        dashboard_port:=8201 base_frame:=base_link tip_frame:=tool0

Every parameter has a built-in default (below); override any of them on the CLI.
The package is self-contained -- it needs no external config.
"""

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, LogInfo
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node

# Default parameter values. These are strings because they become launch
# argument default_values; the node coerces types from its own parameter
# declarations (ints/floats/strings).
_DEFAULTS = {
    "dashboard_port": "8200",
    "controller_manager": "/controller_manager",
    "robot_description_topic": "/robot_description",
    "joint_states_topic": "/joint_states",
    "base_frame": "base_link",
    "tip_frame": "",
    "max_joint_speed": "0.5",
    "send_rate": "100.0",
}


def generate_launch_description() -> LaunchDescription:
    args = [DeclareLaunchArgument(k, default_value=v)
            for k, v in _DEFAULTS.items()]

    log = LogInfo(msg=[
        "[robot_test_dashboard] dashboard_port=",
        LaunchConfiguration("dashboard_port"),
        " controller_manager=", LaunchConfiguration("controller_manager"),
        " base_frame=", LaunchConfiguration("base_frame")])

    node = Node(
        package="robot_test_dashboard",
        executable="dashboard_node",
        name="robot_test_dashboard",
        output="screen",
        parameters=[{
            "dashboard_port": LaunchConfiguration("dashboard_port"),
            "controller_manager": LaunchConfiguration("controller_manager"),
            "robot_description_topic":
                LaunchConfiguration("robot_description_topic"),
            "joint_states_topic": LaunchConfiguration("joint_states_topic"),
            "base_frame": LaunchConfiguration("base_frame"),
            "tip_frame": LaunchConfiguration("tip_frame"),
            "max_joint_speed": LaunchConfiguration("max_joint_speed"),
            "send_rate": LaunchConfiguration("send_rate"),
        }],
    )

    # args first so the LogInfo below can resolve the LaunchConfigurations.
    return LaunchDescription(args + [log, node])
