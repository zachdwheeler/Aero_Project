import rclpy
from rclpy.node import Node

#e
from sensor_msgs.msg import Image

class DeblurNode(Node):
    def __init__(self):
        #node name
        super().__init__('deblur_node')
        
        #subscription being created
        self.sub = self.create_subscription(
            Image, '/raw_image', self.callback, 10)
        
        #publishing company being created
        self.pub = self.create_publisher(
            Image, '/deblurred_image', 10)

    def callback(self, msg):
        # process msg here
        #reja give me the godamn code or ill firebom yu
        processed = msg  # placeholder
        self.pub.publish(processed)

def main():
    rclpy.init()

    #spinning is very important
    rclpy.spin(DeblurNode())

if __name__ == '__main__':
    main()