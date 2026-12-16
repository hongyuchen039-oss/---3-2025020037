#!/usr/bin/env python3
# ROS 1 Noetic service client: send two integers and print the response.

import sys
import rospy
from beginner_tutorials.srv import AddTwoInts


def add_two_ints_client(a, b):
    rospy.wait_for_service("/add_two_ints")
    try:
        add_two_ints = rospy.ServiceProxy("/add_two_ints", AddTwoInts)
        response = add_two_ints(a, b)
        return response.sum
    except rospy.ServiceException as exc:
        rospy.logerr("Service call failed: %s", exc)
        raise


def main():
    if len(sys.argv) != 3:
        print("Usage: rosrun beginner_tutorials add_two_ints_client.py <int_a> <int_b>")
        return 2

    try:
        a = int(sys.argv[1])
        b = int(sys.argv[2])
    except ValueError:
        print("Both arguments must be integers.")
        return 2

    rospy.init_node("add_two_ints_client", anonymous=True)
    result = add_two_ints_client(a, b)
    print("%d + %d = %d" % (a, b, result))
    return 0


if __name__ == "__main__":
    sys.exit(main())
