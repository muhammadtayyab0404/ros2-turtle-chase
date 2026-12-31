#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from turtlesim.srv import Spawn
from geometry_msgs.msg import Twist
from turtlesim.msg import Pose
import random


class turtle_random(Node):

    def __init__(self, turtle_name):
        super().__init__("turtle_random_movement")
        self.turtle_name = turtle_name
        self.publisher = self.create_publisher(Twist, f'/{self.turtle_name}/cmd_vel', 10)
        self.subscription= self.create_subscription(Pose, f'/{self.turtle_name}/pose' ,self.sub_callback,10)
        self.x = random.uniform(1.0 , 5.5)
        self.y = random.uniform(1.0 , 5.5)
        self.turtle_name = turtle_name


        self.turning = False
        self.turn_direction = 1.0
        self.turn_count = 0
        
        self.tim = self.create_timer(0.1, self.random_move)
    def sub_callback(self, values):
        self.x = values.x
        self.y = values.y
        self.get_logger().info(f'X value is: {values.x}')
        self.get_logger().info(f'Y value is: {values.y}')

    
    def random_move(self):
        msg = Twist()
        
        # Movement control
        if (self.x > 9.0 or self.x < 2.0 or self.y > 9.0 or self.y < 2.0):
        
            msg.linear.x = 1.0
            msg.angular.z = 0.9
        
        else:
            msg.linear.x = 3.0
            # msg.linear.x = random.uniform(2.0 , 5.0)
            msg.angular.z =random.uniform (-2.0 , 2.0)

        self.publisher.publish(msg)
        self.get_logger().info(f'Linear: {msg.linear.x:.2f}, Angular: {msg.angular.z:.2f}')

# def main(args=None):
#     rclpy.init(args=args)
#     node= turtle_random()

#     rclpy.spin(node)

#     rclpy.shutdown()

