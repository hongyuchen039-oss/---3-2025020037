#!/usr/bin/env python3
# Publish static sensor mounting transforms for the Week 3 TF tree.

import rospy
import tf
import tf2_ros
from geometry_msgs.msg import TransformStamped


def make_transform(parent, child, x, y, z, roll=0.0, pitch=0.0, yaw=0.0):
    transform = TransformStamped()
    transform.header.stamp = rospy.Time.now()
    transform.header.frame_id = parent
    transform.child_frame_id = child

    transform.transform.translation.x = x
    transform.transform.translation.y = y
    transform.transform.translation.z = z

    q = tf.transformations.quaternion_from_euler(roll, pitch, yaw)
    transform.transform.rotation.x = q[0]
    transform.transform.rotation.y = q[1]
    transform.transform.rotation.z = q[2]
    transform.transform.rotation.w = q[3]
    return transform


def main():
    rospy.init_node("sensor_static_tf")
    broadcaster = tf2_ros.StaticTransformBroadcaster()

    transforms = [
        # Laser: 0.15 m forward, 0.20 m above base_link.
        make_transform("base_link", "laser", 0.15, 0.0, 0.20),
        # IMU: 0.10 m above base_link.
        make_transform("base_link", "imu_link", 0.0, 0.0, 0.10),
        # Camera: 0.20 m forward, 0.30 m above base_link.
        make_transform("base_link", "camera_link", 0.20, 0.0, 0.30),
        # REP 103 optical frame: X right, Y down, Z forward.
        make_transform(
            "camera_link", "camera_optical_frame",
            0.0, 0.0, 0.0,
            -1.57079632679, 0.0, -1.57079632679
        ),
    ]

    broadcaster.sendTransform(transforms)
    rospy.loginfo(
        "Static TF published: laser, imu_link, camera_link, camera_optical_frame"
    )
    rospy.spin()


if __name__ == "__main__":
    main()
