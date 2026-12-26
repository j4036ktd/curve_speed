# curve_speed

[![test](https://github.com/j4036ktd/curve_speed/actions/workflows/test.yml/badge.svg)](https://github.com/j4036ktd/curve_speed/actions/workflows/test.yml)

車の速度とカーブの半径を受け取り、滑らずに曲がれる限界の速度を計算して、「安全・注意・危険」の 3 段階で知らせる ROS 2 パッケージです。
路面の滑りやすさ(摩擦係数)を変えると、雨の道なども試せます。

## 使い方

### ビルド

```bash
mkdir -p ~/ros2_ws/src
cd ~/ros2_ws/src
git clone https://github.com/j4036ktd/curve_speed.git
cd ~/ros2_ws
source /opt/ros/humble/setup.bash
colcon build --packages-select curve_speed
source install/setup.bash
```

### 起動

```bash
ros2 launch curve_speed curve_speed.launch.py
```

雨の道(摩擦係数 0.4)で試すとき:

```bash
ros2 launch curve_speed curve_speed.launch.py friction:=0.4
```

止めるときは Ctrl+C を押します。

### 出力の例(friction:=0.4、時刻などは省略)

```
速度 30 km/h / 限界 50 km/h -> 安全
速度 35 km/h / 限界 50 km/h -> 注意
...
速度 50 km/h / 限界 50 km/h -> 注意
速度 55 km/h / 限界 50 km/h -> 危険
```

### launch で変えられる値

| 名前 | 初期値 | 意味 |
|---|---|---|
| `friction` | 0.7 | 路面の摩擦係数(乾いた道 0.7、雨の道 0.4 が目安) |
| `caution_ratio` | 0.6 | 限界の速度の何割を超えたら「注意」にするか |

## ノードとトピック

### curve_checker(判定するノード)

| 向き | トピック | 型 | 内容 |
|---|---|---|---|
| 受け取る | `curve_radius` | `std_msgs/msg/Float32` | カーブの半径 [m] |
| 受け取る | `speed_kmh` | `std_msgs/msg/Float32` | 今の速度 [km/h] |
| 出す | `limit_kmh` | `std_msgs/msg/Float32` | 限界の速度 [km/h] |
| 出す | `curve_status` | `std_msgs/msg/String` | 安全 / 注意 / 危険 |

### car_sender(値を送るノード)

半径 50 m と、30 から 80 km/h まで 5 km/h ずつ上がる速度を、1 秒ごとに送ります。

## 計算の方法

限界の速度 [m/s] = √(摩擦係数 × 9.81 × 半径)

これに 3.6 をかけて km/h に直します。平らなカーブを一定の速度で曲がる場合の目安で、道の傾きやタイヤの状態は考えていません。実際の運転には使わないでください。

## テスト

```bash
cd ~/ros2_ws/src/curve_speed
python3 -m pytest
```

- `test/test_safe_speed.py`: 計算クラスのテスト(0、負の値、とても大きい値を含む)
- `test/test_launch.py`: launch で起動して出力を確かめるテスト

## 動作を確かめた環境

- Ubuntu 22.04.5 LTS(Windows の WSL2)、ROS 2 Humble、Python 3.10
- GitHub Actions(`ros:humble` コンテナ)

## 生成 AI の利用

- 使ったもの: Claude
- 頼んだこと: テーマの相談、コード・テスト・GitHub Actions の設定・この README の下書き
- 自分で直したこと・決めたこと: 「注意」を出す割合は、AI の案では限界の速度の 8 割だったが、6 割に変えた。速すぎると遠心力で倒れそうになり、強風など条件が悪いときには本当に倒れるおそれがあるので、早めに知らせたいと考えたから。

## ライセンス

BSD-3-Clause です。詳しくは [LICENSE](LICENSE) を見てください。

© 2026 j4036ktd
