"""launch で 2 つのノードを起動し、出力を確かめるテスト."""
import os
import subprocess


def run_launch(friction, seconds=20):
    """決めた秒数だけ launch を動かし、画面に出た文字を返す."""
    env = dict(os.environ, PYTHONUTF8='1', ROS_DOMAIN_ID='42')
    result = subprocess.run(
        ['timeout', '-s', 'INT', '-k', '5', str(seconds),
         'ros2', 'launch', 'curve_speed', 'curve_speed.launch.py',
         f'friction:={friction}'],
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, env=env)
    return result.stdout.decode('utf-8', errors='replace')


def test_launch_on_rainy_road():
    """雨の道(0.4)では限界が 50 km/h になり、3 段階すべてが出る."""
    output = run_launch(friction=0.4)
    assert '限界 50 km/h' in output, output
    for status in ('安全', '注意', '危険'):
        assert f'-> {status}' in output, output
