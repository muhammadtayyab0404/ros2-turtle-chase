#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from turtlesim.srv import Spawn
import random
from robot_catch.turtle_random_movement import turtle_random
from robot_catch.change_pawn_color import ChangePen
from robot_catch.turtle_chase import TurtleChase


class SpawnTurtle(Node):

    def __init__(self):
        super().__init__("turtle_spawn")
        x = random.uniform(1.0, 10.0)
        y = random.uniform(1.0, 10.0)
        theta = random.uniform(0.0, 6.28)
        names = ['Malik', 'Tayyab', 'Ali', 'Ahmed']
        self.name = random.choice(names)
       # self.name = "Malik"
        self.call_spawn(x,y, theta, self.name)

    
    def call_spawn(self,x,y, theta, name):

        self.cli = self.create_client(Spawn, "/spawn")
        self.get_logger().info("Turtle Controller has been started")
        
        while not self.cli.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Service not available, waiting again...')

        request = Spawn.Request()

        request.x =x
        request.y =y
        request.theta =theta
        request.name =name

        future = self.cli.call_async(request)

        future.add_done_callback(self.callback_spawn)

    def callback_spawn(self, future):
        response = future.result()
        self.get_logger().info(f"Turtle spawned: {response.name}")   

def main(args=None):
   
    rclpy.init(args=args)

    
    node = SpawnTurtle()
   # turtle01_movement = turtle_random(node.name)
    turtle00_movement = turtle_random("turtle1")
    change_color =ChangePen(node.name)
    turtle_chase= TurtleChase(node.name, 'turtle1')

    executor = rclpy.executors.SingleThreadedExecutor()
    executor.add_node(node)
    executor.add_node(change_color)
    # executor.add_node(turtle01_movement)
    executor.add_node(turtle00_movement)
    executor.add_node(turtle_chase)
    

    executor.spin()

    executor.shutdown()

    node.destroy_node()
    turtle00_movement.destroy_node()
    change_color.destroy_node()
    turtle_chase.destroy_node()

    rclpy.shutdown()
    

    