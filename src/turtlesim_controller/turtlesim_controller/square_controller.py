import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist

class SquareController(Node):
    def __init__(self):
        super().__init__('square_controller')
        self.publisher = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        self.timer = self.create_timer(0.1, self.move)  # fires every 0.1s (finer control)

        self.step = 0
        self.tick = 0             # counts how many ticks within a step
        self.FORWARD_TICKS = 20   # 20 ticks × 0.1s = 2 seconds forward
        self.TURN_TICKS = 16      # 16 ticks × 0.1s = 1.6s turn (≈ 90° at angular.z=1.0)

    def move(self):
        msg = Twist()

        if self.step >= 8:      # 4 sides + 4 turns done
            self.get_logger().info('Square complete!')
            self.publisher.publish(msg)   # publish zeros = stop
            self.timer.cancel()
            return

        # Even steps = forward, odd steps = turn
        if self.step % 2 == 0:
            msg.linear.x = 1.5
            msg.angular.z = 0.0
            self.tick += 1
            if self.tick >= self.FORWARD_TICKS:   # finished this side
                self.tick = 0
                self.step += 1
        else:
            msg.linear.x = 0.0
            msg.angular.z = 1.0
            self.tick += 1
            if self.tick >= self.TURN_TICKS:      # finished this turn
                self.tick = 0
                self.step += 1

        self.publisher.publish(msg)

def main(args=None):
    rclpy.init(args=args)
    node = SquareController()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
