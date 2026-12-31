#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from turtlesim.srv import SetPen

class ChangePen(Node):

    def __init__(self, name_chaser ):
        super().__init__("change_pawn")

        self.client = self.create_client(SetPen,f'/{name_chaser}/set_pen')

        while not self.client.wait_for_service (timeout_sec=1.0):
            self.get_logger().info("waiting for service...")

        self.change_color()       

    def change_color(self):
        request = SetPen.Request()
        request.r =255
        request.g =0
        request.b =0
        request.width =3
        request.off =0      
        future= self.client.call_async(request)
        future.add_done_callback(self.callbackk)

    def callbackk(self,future):
        future.result()
        self.get_logger().info("Pen color changed!")       

# def main(args=None):
#     rclpy.init(args=args)
#     node = ChangePen()
#     rclpy.spin(node)
#     node.destroy_node()
#     rclpy.shutdown()
