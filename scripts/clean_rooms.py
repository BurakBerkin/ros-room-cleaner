#!/usr/bin/env python3

import rospy
import actionlib

from geometry_msgs.msg import Twist
from move_base_msgs.msg import MoveBaseAction, MoveBaseGoal

rooms = [

    ("Salon", 2.0198, -0.0824),

    ("Yatak Odasi", -3.9442, 0.8815),

    ("Mutfak", -4.0198, -4.1448),

    ("Banyo", 3.4423, -4.8754)
]

pub = None
move = Twist()
rate = None

def move_to(x, y):

    client = actionlib.SimpleActionClient('move_base', MoveBaseAction)

    client.wait_for_server()

    goal = MoveBaseGoal()

    goal.target_pose.header.frame_id = "map"
    goal.target_pose.header.stamp = rospy.Time.now()

    goal.target_pose.pose.position.x = x
    goal.target_pose.pose.position.y = y

    goal.target_pose.pose.orientation.w = 1.0

    client.send_goal(goal)

    client.wait_for_result()

def go_forward(seconds):

    move.linear.x = 0.2
    move.angular.z = 0.0

    start = rospy.Time.now().to_sec()

    while rospy.Time.now().to_sec() - start < seconds:

        pub.publish(move)

        rate.sleep()

def turn_right(seconds):

    move.linear.x = 0.0
    move.angular.z = -0.5

    start = rospy.Time.now().to_sec()

    while rospy.Time.now().to_sec() - start < seconds:

        pub.publish(move)

        rate.sleep()

def stop():

    move.linear.x = 0.0
    move.angular.z = 0.0

    pub.publish(move)

def clean_room():

    for i in range(2):

        go_forward(3)

        stop()

        rospy.sleep(1)

        turn_right(3)

        stop()

        rospy.sleep(1)

        go_forward(1)

        stop()

        rospy.sleep(1)

        turn_right(3)

        stop()

        rospy.sleep(1)

if __name__ == '__main__':

    rospy.init_node('room_cleaner')

    pub = rospy.Publisher('/cmd_vel', Twist, queue_size=10)

    rate = rospy.Rate(10)

    rospy.sleep(2)

    rospy.loginfo("Temizlige basliyorum 🚀")

    for room in rooms:

        name, x, y = room

        rospy.loginfo(f"{name} odasina gidiliyor...")

        move_to(x, y)

        rospy.loginfo(f"{name} temizleniyor...")

        clean_room()

        rospy.loginfo(f"{name} temizligi bitti 😄")

    rospy.loginfo("Tum ev temizlendi 🚀")
