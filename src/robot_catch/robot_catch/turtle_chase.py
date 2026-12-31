#!/usr/bin/env python3

import rclpy

from rclpy.node import Node
from turtlesim.srv import Spawn
from geometry_msgs.msg import Twist
from turtlesim.msg import Pose
import random
import math
import tkinter as tk
import threading
from turtlesim.srv import Kill



class TurtleChase(Node):

    def __init__(self, chaser_name , target_name):
        super().__init__("turtle_chase")


        self.chaser_name = chaser_name
        self.target_name = target_name
        self.chase_subs=self.create_subscription(Pose,f"/{chaser_name}/pose", self.chaser_callback,10)
        self.target_subs=self.create_subscription(Pose,f"/{target_name}/pose", self.target_callback,10)
        self.x1 = 0.0
        self.y1 = 0.0
        self.theta1 = 0.0

        self.score = 0

        self.x2 = 0.0
        self.y2 = 0.0
        self.theta2 = 0.0
        self.chaser_received = False
        self.target_received = False

        self.chaser_pub= self.create_publisher(Twist, f'/{self.chaser_name}/cmd_vel', 10)
        self.tim = self.create_timer(0.1, self.chaser_move)
        
        # GUI thread
        self.gui_thread = threading.Thread(target=self.run_gui,daemon=True)
        self.gui_thread.start()
        self.kill_client = self.create_client(Kill, '/kill')

    def chaser_move(self):
        msg = Twist()
        angle = math.atan2(self.y2 - self.y1, self.x2 - self.x1)
        angle_diff = angle - self.theta1
        angle_diff = math.atan2(math.sin(angle_diff),math.cos(angle_diff))
        msg.angular.z = 4.0 * angle_diff  # Turning speed
        msg.linear.x = 2.0  # forward speed

        # Agar target bohat qareeb hai toh stop
        distance = math.sqrt((self.x2 - self.x1)**2 + (self.y2 - self.y1)**2)

        if distance < 0.5:
            msg.linear.x = 0.0
            msg.angular.z = 0.0
            self.score = self.score + 10;
            self.get_logger().info(f"Target Caught!  {self.score}")

            self.root.after(0,lambda: self.label.config(
            text=f"Score: {self.score} ",fg="green"))
    


       


        self.chaser_pub.publish(msg)

    def chaser_callback(self,values):

            self.x1 = values.x
            self.y1 = values.y
            self.theta1 = values.theta
            self.get_logger().info(f'Chaser X value is: {values.x}')
            self.get_logger().info(f'Chaser Y value is: {values.y}')
            

    def target_callback(self,values):

            self.x2 = values.x
            self.y2 = values.y
            self.theta2 = values.theta
            self.get_logger().info(f'target X value is: {values.x}')
            self.get_logger().info(f'target Y value is: {values.y}')
            
    def run_gui(self):

        self.root = tk.Tk()
        self.root.title("Turtle Chase Status")

        self.label = tk.Label(
            self.root,
            text="CHASING...",
            font=("Arial", 25, "bold"),
            fg="blue"
        )

        self.label.pack(padx=50, pady=30)

        self.root.mainloop()
 
    def kill_target(self):

        while not self.kill_client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info("Waiting for kill service...")

        request = Kill.Request()
        request.name = self.target_name

        future = self.kill_client.call_async(request)
        future.add_done_callback(self.kill_callback)

# def main(args=None):
#     rclpy.init(args=args)
#     node= TurtleChase()

#     rclpy.spin(node)

#     rclpy.shutdown()    

        # Publisher: Chaser ki movement
        # Subscriber 1: Chaser ki position
        # Subscriber 2: Target ki position
        # Timer: Chase logic