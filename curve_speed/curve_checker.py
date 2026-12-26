"""速度とカーブの半径を受け取り、安全かどうかを出すノード."""
import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from std_msgs.msg import Float32, String

from curve_speed.safe_speed import SafeSpeedCalculator


class CurveChecker(Node):
    """計算は SafeSpeedCalculator に任せ、受け取りと送り出しだけをする."""

    def __init__(self):
        super().__init__('curve_checker')
        # launch から変えられる値(パラメータ)
        friction = self.declare_parameter('friction', 0.7).value
        caution_ratio = self.declare_parameter('caution_ratio', 0.8).value
        self.calculator = SafeSpeedCalculator(friction, caution_ratio)

        self.radius = None  # まだカーブの半径を受け取っていない
        self.create_subscription(Float32, 'curve_radius', self.on_radius, 10)
        self.create_subscription(Float32, 'speed_kmh', self.on_speed, 10)
        self.limit_pub = self.create_publisher(Float32, 'limit_kmh', 10)
        self.status_pub = self.create_publisher(String, 'curve_status', 10)

    def on_radius(self, msg):
        """半径を受け取ったら覚えておく."""
        self.radius = msg.data

    def on_speed(self, msg):
        """速度を受け取るたびに判定して、結果を送る."""
        if self.radius is None:
            return
        try:
            limit = self.calculator.limit_kmh(self.radius)
            status = self.calculator.judge(msg.data, self.radius)
        except ValueError as error:
            self.get_logger().warning(f'おかしな値を受け取りました: {error}')
            return
        self.limit_pub.publish(Float32(data=limit))
        self.status_pub.publish(String(data=status))
        self.get_logger().info(
            f'速度 {msg.data:.0f} km/h / 限界 {limit:.0f} km/h -> {status}')


def main():
    rclpy.init()
    node = CurveChecker()
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()
