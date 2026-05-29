#!/usr/bin/env python3

import rospy
import actionlib

from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan
from move_base_msgs.msg import MoveBaseAction, MoveBaseGoal

# ODA KOORDINATLARI

rooms = [

    ("Salon", 2.0198, -0.0824, 90),

    ("Yatak Odasi", -3.9442, 0.8815, 50),

    ("Mutfak", -4.0198, -4.1448, 40),

    ("Banyo", 3.4423, -4.8754, 20)
]

move = Twist()

pub = None

front_distance = 999
front_right_distance = 999
right_distance = 999

# LIDAR CALLBACK

def scan_callback(msg):

    global front_distance
    global front_right_distance
    global right_distance

    front_distance = msg.ranges[0]

    front_right_distance = msg.ranges[315]

    right_distance = msg.ranges[270]

# NAVIGATION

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

# GELISMIS WALL FOLLOW

def wall_follow():

    global front_distance
    global front_right_distance
    global right_distance

    # ONDE ENGEL

    if front_distance < 0.55:

        rospy.loginfo("Kose algilandi ↩️")

        move.linear.x = -0.10
        move.angular.z = 0.9

    # SAG ON KAPANIYORSA

    elif front_right_distance < 0.45:

        move.linear.x = 0.10
        move.angular.z = 0.5

    # DUVARDAN UZAKLASMISSA

    elif right_distance > 0.60:

        move.linear.x = 0.20
        move.angular.z = -0.4

    # DUVARA COK YAKINSA

    elif right_distance < 0.30:

        move.linear.x = 0.15
        move.angular.z = 0.4

    # IDEAL TAKIP

    else:

        move.linear.x = 0.28
        move.angular.z = 0.0

    pub.publish(move)

# ODA TEMIZLEME

def clean_room(seconds):

    start_time = rospy.Time.now().to_sec()

    rate = rospy.Rate(10)

    while rospy.Time.now().to_sec() - start_time < seconds:

        wall_follow()

        rate.sleep()

    move.linear.x = 0.0
    move.angular.z = 0.0

    pub.publish(move)

# MAIN

if __name__ == '__main__':

    rospy.init_node('wall_follow_cleaner')

    pub = rospy.Publisher('/cmd_vel', Twist, queue_size=10)

    rospy.Subscriber('/scan', LaserScan, scan_callback)

    rospy.sleep(2)

    rospy.loginfo("Robot aktif 🤖")

    rospy.loginfo("Akilli temizlik sistemi baslatildi 🚀")

    for room in rooms:

        name, x, y, clean_time = room

        rospy.loginfo(f"{name} odasina gidiliyor 🚀")

        move_to(x, y)

        rospy.sleep(2)

        rospy.loginfo(f"{name} temizleniyor 😄")

        clean_room(clean_time)

        rospy.loginfo(f"{name} temizligi bitti ✅")

    rospy.loginfo("Tum ev temizlendi 🏠🚀")
