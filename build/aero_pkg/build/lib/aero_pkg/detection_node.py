import rclpy
from rclpy.node import Node

#e
from sensor_msgs.msg import Image

class DetectionNode(Node):
    def __init__(self):
        #node name
        super().__init__('detection_node')
        
        #subscription being created
        self.sub = self.create_subscription(
            Image, '/deblurred_image', self.callback, 10)
        
        #publishing company being created
        self.pub = self.create_publisher(
            Image, '/detections', 10)

    def callback(self, msg):
        # process msg here
        #i found shiny rocks! i can now exchange them for more morphine!
        metal_detector = msg  # placeholder
        self.pub.publish(metal_detector)

def main():
    rclpy.init()

    #spinning is very important weeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee i like train honey im pregnant i can explain no dont go...
    rclpy.spin(DetectionNode())

if __name__ == '__main__':
    main()