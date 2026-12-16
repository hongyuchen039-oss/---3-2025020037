#!/usr/bin/env python3
# Publish odom -> base_link from the Turtlesim /turtle1/pose topic.

import rospy
import tf
from turtlesim.msg import Pose

broadcaster = None
initial_pose = None


def handle_turtle_pose(msg):
    global initial_pose

    # Use the first received pose as the odom origin.
    if initial_pose is None:
        initial_pose = (msg.x, msg.y)
        rospy.loginfo(
            "Initial odom origin: x=%.3f, y=%.3f",
            msg.x, msg.y
        )

    # Express the turtle position relative to the initial pose.
    x = msg.x - initial_pose[0]
    y = msg.y - initial_pose[1]

    quaternion = tf.transformations.quaternion_from_euler(
        0.0, 0.0, msg.theta
    )

    broadcaster.sendTransform(
        (x, y, 0.0),
        quaternion,
        rospy.Time.now(),
        "base_link",
        "odom"
    )


def main():
    global broadcaster
    rospy.init_node("turtle_pose_to_tf")
    broadcaster = tf.TransformBroadcaster()
    rospy.Subscriber("/turtle1/pose", Pose, handle_turtle_pose)
    rospy.loginfo("Publishing TF: odom -> base_link")
    rospy.spin()


if __name__ == "__main__":
    main()
