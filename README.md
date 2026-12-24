# robosys2026_assignment2
![test](https://github.com/rito2004/robosys2026_assignment2/actions/workflows/test.yml/badge.svg)

ターミナル上で遊ぶランゲームです。プレイヤーは右から流れてくるサボテンをジャンプでよけます。サボテンの種類や出現間隔はTalkerノードによってランダムに決定され、Listenerノードが受信した情報をもとにゲーム画面を更新します。

## 使用方法
- リポジトリをダウンロード後、実行権限を付与します。その後ターミナルを2つ起動しそれぞれでROS2の環境を読み込みます。

 `source /opt/ros/jazzy/setup.bash`

 1つ目のターミナルでTalkerノードを実行します。

 `./cactus_throwing_gorilla.py`

 2つ目のターミナルでListenerノードを実行します。

 `./plumber_dinosaur.py`

- ゲーム中は以下のキーで操作ができます

　SPACE:ジャンプ,R:ゲームオーバー後のリスタート,Q:ゲーム終了

## 必要なソフトウェア
- Python
- ROS2
  - テスト環境:Jazzy

## テスト環境
- Ubuntu 24.04 LTS

## ライセンス
- このソフトウェアパッケージは、3条項BSDライセンスの下、再頒布および使用が許可されます。
- © 2026 Rihito Sakai
