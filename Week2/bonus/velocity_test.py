#!/usr/bin/env python3

import rospy
from geometry_msgs.msg import Twist


def velocity_test():
    rospy.init_node("velocity_test")

    pub = rospy.Publisher(
        "/sim1/turtle1/cmd_vel",
        Twist,
        queue_size=10
    )

    rate = rospy.Rate(10)
    msg = Twist()

    speeds = [0.5, 1.0, 2.0, 1.0, 0.5, 0.0]

    input("Press ENTER to start velocity test...")

    rospy.loginfo("Velocity test started.")

    for speed in speeds:
        msg.linear.x = speed
        msg.angular.z = 0.0

        rospy.loginfo("Linear velocity: %.1f", speed)

        for i in range(30):
            if rospy.is_shutdown():
                return
            pub.publish(msg)
            rate.sleep()

    rospy.loginfo("Velocity test completed.")


if __name__ == "__main__":
    try:
        velocity_test()
    except rospy.ROSInterruptException:
        pass
