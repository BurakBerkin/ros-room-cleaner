#!/usr/bin/env python3

import rospy
import actionlib

from move_base_msgs.msg import MoveBaseAction, MoveBaseGoal

client = None

# TUM EV ICIN COVERAGE NOKTALARI

coverage_points = [

    # SALON

    ("Salon", 1.5, 0.5),
    ("Salon", 2.5, 0.5),

    ("Salon", 2.5, -0.5),
    ("Salon", 1.5, -0.5),

    ("Salon", 1.5, -1.5),
    ("Salon", 2.5, -1.5),

    # YATAK ODASI

    ("Yatak Odasi", -3.5, 1.5),
    ("Yatak Odasi", -4.5, 1.5),

    ("Yatak Odasi", -4.5, 0.5),
    ("Yatak Odasi", -3.5, 0.5),

    # MUTFAK

    ("Mutfak", -3.5, -3.5),
    ("Mutfak", -4.5, -3.5),

    ("Mutfak", -4.5, -4.5),
    ("Mutfak", -3.5, -4.5),

    # BANYO

    ("Banyo", 3.0, -4.5),
    ("Banyo", 3.8, -4.5),

    ("Banyo", 3.8, -5.2),
    ("Banyo", 3.0, -5.2)
]

def move_to(x, y):

    goal = MoveBaseGoal()

    goal.target_pose.header.frame_id = "map"

    goal.target_pose.header.stamp = rospy.Time.now()

    goal.target_pose.pose.position.x = x

    goal.target_pose.pose.position.y = y

    goal.target_pose.pose.orientation.w = 1.0

    rospy.loginfo(f"Hedefe gidiliyor: {x}, {y}")

    client.send_goal(goal)

    client.wait_for_result()

if __name__ == '__main__':

    rospy.init_node('coverage_cleaner')

    client = actionlib.SimpleActionClient('move_base', MoveBaseAction)

    rospy.loginfo("move_base bekleniyor...")

    client.wait_for_server()

    rospy.loginfo("Akilli coverage temizligi basladi 🚀")

    current_room = ""

    for point in coverage_points:

        room_name, x, y = point

        # Yeni odaya gecince mesaj yaz

        if room_name != current_room:

            if current_room != "":

                rospy.loginfo(f"{current_room} temizligi tamamlandi ✅")

            rospy.loginfo(f"{room_name} temizleniyor 😄")

            current_room = room_name

        move_to(x, y)

        rospy.sleep(1)

    rospy.loginfo(f"{current_room} temizligi tamamlandi ✅")

    rospy.loginfo("Tum ev temizlendi 🏠🚀")
