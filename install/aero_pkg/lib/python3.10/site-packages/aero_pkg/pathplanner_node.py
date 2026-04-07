import rclpy
from rclpy.node import Node

#e
from sensor_msgs.msg import Image

class PathplannerNode(Node):
    def __init__(self):
        #node name
        super().__init__('pathplanner_node')
        
        #subscription being created
        self.sub = self.create_subscription(
            Image, '/sitched_map', self.callback, 10)
        
        #subscirption too
        self.sub = self.create_subscription(
            Image, '/detections', self.callback, 10)
        
        #publishing company being created
        self.pub = self.create_publisher(
            Image, '/trajectory', 10)

    def callback(self, msg):
        # process msg here
        #hey those are some funny looking clouds... they kinda look like buildings...
        plane_trajectory = msg  # placeholder
        self.pub.publish(plane_trajectory)

def main():
    rclpy.init()

    #el hilado es muy importante
    rclpy.spin(PathplannerNode())

if __name__ == '__main__':
    main()