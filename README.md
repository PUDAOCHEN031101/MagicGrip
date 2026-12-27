# MagicGrip 模型目录

先看[演示视频](video/1132987984.mp4)，再按下表定位 STL 文件。分组依据文件名，未推断不同接件之间的装配兼容性。

| 找什么 | 模型文件 |
| --- | --- |
| 夹持工具 | [gripper_with_connector](hardware/gripper_with_connector.stl) · [gripper_with_male_connector](hardware/gripper_with_male_connector.stl) · [gripper_with_magnet_connector](hardware/gripper_with_magnet_connector.stl) · [tweezer_with_connector](hardware/tweezer_with_connector.stl) · [tweezer_with_mag_connector](hardware/tweezer_with_mag_connector.stl) · [long_tweezer_prong](hardware/long_tweezer_prong.stl) |
| 独立接件 | [male_connector](hardware/male_connector.stl) · [female_connector](hardware/female_connector.stl) · [magnetic_connector](hardware/magnetic_connector.stl) · [orange_adapter](hardware/orange_adapter.stl) |
| 燕尾结构 | [dovetail_male_connector](hardware/dovetail_male_connector.stl) · [dovetail_male_stub](hardware/dovetail_male_stub.stl) · [dovetail_gripper_female](hardware/dovetail_gripper_female.stl) · [dovetail_z_male_stub](hardware/dovetail_z_male_stub.stl) · [dovetail_z_female_plate](hardware/dovetail_z_female_plate.stl) · [dovetail_z_gripper_female](hardware/dovetail_z_gripper_female.stl) |
| 容器与支撑 | [cup_with_mag_connector](hardware/cup_with_mag_connector.stl) · [penholder5_with_mag_connector](hardware/penholder5_with_mag_connector.stl) · [phone_cradle](hardware/phone_cradle.stl) · [phoneholder_with_dovetail](hardware/phoneholder_with_dovetail.stl) |
| 基础形状 | [cube](hardware/cube.stl) · [male_cube](hardware/male_cube.stl) · [flat_cover](hardware/flat_cover.stl) |

## 避免重复选件

23 个文件共有 22 份不同的二进制内容。`gripper_with_connector.stl` 和 `gripper_with_male_connector.stl` 的 SHA-256 完全一致。现有引用可以继续使用两个文件名，清点模型时这一对只算一份。其余文件的哈希各不相同，几何相似程度仍需单独核对。

## 怎样复核

从 MagicGrip 目录运行[模型检查器](tools/check_models.py)，只需 Python 3 标准库。

```sh
python3 -B tools/check_models.py
python3 -B tests/test_models.py
```

结果列出每份模型的三角面数、三个坐标轴的跨度、内容哈希和同内容文件组。检查器会拒绝空模型、截断文件以及非有限坐标。[测试](tests/test_models.py)覆盖损坏样例和当前模型清单。

STL 不自带可靠的单位约定。跨度使用原始坐标单位，打印比例、封闭性、装配间隙和实物强度另行验收。
