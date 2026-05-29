#!/usr/bin/env python3

import rospy
from geometry_msgs.msg import Twist

rospy.init_node('zigzag_cleaner')

pub = rospy.Publisher('/cmd_vel', Twist, queue_size=10)

move = Twist()

rate = rospy.Rate(10)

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

rospy.sleep(2)

rospy.loginfo("Robot aktif 😄")
rospy.loginfo("Temizlige basliyorum 🚀")

# SALON
rospy.loginfo("Salon temizleniyor...")

for i in range(3):

    go_forward(5)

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

rospy.loginfo("Salon temizligi bitti 😄")

# YATAK ODASI
rospy.loginfo("Yatak odasi temizleniyor...")

for i in range(2):

    go_forward(4)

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

rospy.loginfo("Yatak odasi temizligi bitti 😄")

# MUTFAK
rospy.loginfo("Mutfak temizleniyor...")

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

rospy.loginfo("Mutfak temizligi bitti 😄")

# BANYO
rospy.loginfo("Banyo temizleniyor...")

for i in range(1):

    go_forward(2)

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

rospy.loginfo("Tuvalet temizligi bitti 😄")
rospy.loginfo("Tum ev temizlendi 🚀")
