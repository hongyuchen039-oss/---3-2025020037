#!/usr/bin/env python3
# ROS 1 Noetic service server: add two integers.

import rospy
from beginner_tutorials.srv import AddTwoInts, AddTwoIntsResponse


def handle_add_two_ints(request):
    result = request.a + request.b
    rospy.loginfo("%d + %d = %d", request.a, request.b, result)
    return AddTwoIntsResponse(result)


def main():
    rospy.init_node("add_two_ints_server")
    rospy.Service("/add_two_ints", AddTwoInts, handle_add_two_ints)
    rospy.loginfo("Ready to add two integers.")
    rospy.spin()


if __name__ == "__main__":
    main()
