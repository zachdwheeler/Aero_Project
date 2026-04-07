import rclpy
from rclpy.node import Node

#e
from sensor_msgs.msg import Image

#i did relaize too late Stiching is spelling stitching but yk it funny so we roll with it (im sorry others)
class StichingNode(Node):
    def __init__(self):
        #node name
        super().__init__('stiching_node')
        
        #subscription being created
        self.sub = self.create_subscription(
            Image, '/deblurred_image', self.callback, 10)
        
        #publishing company being created
        self.pub = self.create_publisher(
            Image, '/stiched_map', 10)

    def callback(self, msg):
        # process msg here
        #we will build a map, ther greatest map, you know I know a guy who makes maps, the best maps
        the_map = msg  # placeholder
        self.pub.publish(the_map)

def main():
    rclpy.init()

    #spinning is very important weeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee
    rclpy.spin(StichingNode())

if __name__ == '__main__':
    main()