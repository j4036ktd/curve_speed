"""カーブを滑らずに曲がれる速度を計算するクラス(ROS なしで使える)."""
import math

GRAVITY = 9.81  # 重力加速度 [m/s^2]


class SafeSpeedCalculator:
    """カーブの半径と路面の滑りやすさから、安全な速度を求める."""

    def __init__(self, friction=0.7, caution_ratio=0.6):
        """friction: 摩擦係数, caution_ratio: 限界の何割から「注意」にするか."""
        if friction <= 0:
            raise ValueError('摩擦係数は 0 より大きくしてください')
        if not 0 < caution_ratio <= 1:
            raise ValueError('caution_ratio は 0 より大きく 1 以下にしてください')
        self.friction = friction
        self.caution_ratio = caution_ratio

    def limit_kmh(self, radius):
        """半径 radius [m] のカーブを曲がれる限界の速度 [km/h] を返す."""
        if radius <= 0:
            raise ValueError('半径は 0 より大きくしてください')
        speed_ms = math.sqrt(self.friction * GRAVITY * radius)
        return speed_ms * 3.6  # m/s を km/h に直す

    def judge(self, speed_kmh, radius):
        """今の速度を「安全」「注意」「危険」の 3 段階で判定する."""
        if speed_kmh < 0:
            raise ValueError('速度は 0 以上にしてください')
        limit = self.limit_kmh(radius)
        if speed_kmh > limit:
            return '危険'
        if speed_kmh > limit * self.caution_ratio:
            return '注意'
        return '安全'
