# P125 mike4192/spotMicro 上游源码入口

固定提交 `2bbaabcea1cbe06931385726dfeac858cdd2c3b1`，本次读取了 54 个实际检出文件。
Python 解析通过 9 个，失败 1 个。使用 Python 3.12.13。
本节是静态检查。执行官方案例、构建扩展和运行上游测试均以对应阶段的实测为准。

## 构建与环境清单

- [lcd_monitor/CMakeLists.txt](https://github.com/mike4192/spotMicro/blob/2bbaabcea1cbe06931385726dfeac858cdd2c3b1/lcd_monitor/CMakeLists.txt)
- [lcd_monitor/package.xml](https://github.com/mike4192/spotMicro/blob/2bbaabcea1cbe06931385726dfeac858cdd2c3b1/lcd_monitor/package.xml)
- [lcd_monitor/setup.py](https://github.com/mike4192/spotMicro/blob/2bbaabcea1cbe06931385726dfeac858cdd2c3b1/lcd_monitor/setup.py)
- [servo_move_keyboard/CMakeLists.txt](https://github.com/mike4192/spotMicro/blob/2bbaabcea1cbe06931385726dfeac858cdd2c3b1/servo_move_keyboard/CMakeLists.txt)
- [servo_move_keyboard/package.xml](https://github.com/mike4192/spotMicro/blob/2bbaabcea1cbe06931385726dfeac858cdd2c3b1/servo_move_keyboard/package.xml)
- [spot_micro_joy/CMakeLists.txt](https://github.com/mike4192/spotMicro/blob/2bbaabcea1cbe06931385726dfeac858cdd2c3b1/spot_micro_joy/CMakeLists.txt)
- [spot_micro_joy/package.xml](https://github.com/mike4192/spotMicro/blob/2bbaabcea1cbe06931385726dfeac858cdd2c3b1/spot_micro_joy/package.xml)
- [spot_micro_keyboard_command/CMakeLists.txt](https://github.com/mike4192/spotMicro/blob/2bbaabcea1cbe06931385726dfeac858cdd2c3b1/spot_micro_keyboard_command/CMakeLists.txt)
- [spot_micro_keyboard_command/package.xml](https://github.com/mike4192/spotMicro/blob/2bbaabcea1cbe06931385726dfeac858cdd2c3b1/spot_micro_keyboard_command/package.xml)
- [spot_micro_launch/CMakeLists.txt](https://github.com/mike4192/spotMicro/blob/2bbaabcea1cbe06931385726dfeac858cdd2c3b1/spot_micro_launch/CMakeLists.txt)
- [spot_micro_launch/package.xml](https://github.com/mike4192/spotMicro/blob/2bbaabcea1cbe06931385726dfeac858cdd2c3b1/spot_micro_launch/package.xml)
- [spot_micro_motion_cmd/CMakeLists.txt](https://github.com/mike4192/spotMicro/blob/2bbaabcea1cbe06931385726dfeac858cdd2c3b1/spot_micro_motion_cmd/CMakeLists.txt)
- [spot_micro_motion_cmd/package.xml](https://github.com/mike4192/spotMicro/blob/2bbaabcea1cbe06931385726dfeac858cdd2c3b1/spot_micro_motion_cmd/package.xml)
- [spot_micro_plot/CMakeLists.txt](https://github.com/mike4192/spotMicro/blob/2bbaabcea1cbe06931385726dfeac858cdd2c3b1/spot_micro_plot/CMakeLists.txt)

## 上游样例候选

当前检出范围内未发现。

## 上游测试候选

当前检出范围内未发现。

## 主要 Python 文件与入口符号

- [servo_move_keyboard/scripts/servoMoveKeyboard.py](https://github.com/mike4192/spotMicro/blob/2bbaabcea1cbe06931385726dfeac858cdd2c3b1/servo_move_keyboard/scripts/servoMoveKeyboard.py) · `ServoConvert`、`SpotMicroServoControl`
- [spot_micro_joy/scripts/spotMicroJoystickMove.py](https://github.com/mike4192/spotMicro/blob/2bbaabcea1cbe06931385726dfeac858cdd2c3b1/spot_micro_joy/scripts/spotMicroJoystickMove.py) · `SpotMicroJoystickControl`
- [spot_micro_keyboard_command/scripts/spotMicroKeyboardMove.py](https://github.com/mike4192/spotMicro/blob/2bbaabcea1cbe06931385726dfeac858cdd2c3b1/spot_micro_keyboard_command/scripts/spotMicroKeyboardMove.py) · `SpotMicroKeyboardControl`
- [spot_micro_plot/scripts/spotMicroPlot.py](https://github.com/mike4192/spotMicro/blob/2bbaabcea1cbe06931385726dfeac858cdd2c3b1/spot_micro_plot/scripts/spotMicroPlot.py) · `update_lines`
- [lcd_monitor/src/lcd_monitor/I2C_LCD_driver.py](https://github.com/mike4192/spotMicro/blob/2bbaabcea1cbe06931385726dfeac858cdd2c3b1/lcd_monitor/src/lcd_monitor/I2C_LCD_driver.py) · `i2c_device`、`lcd`
- [lcd_monitor/src/lcd_monitor/sm_lcd_driver.py](https://github.com/mike4192/spotMicro/blob/2bbaabcea1cbe06931385726dfeac858cdd2c3b1/lcd_monitor/src/lcd_monitor/sm_lcd_driver.py) · `SpotMicroLcd`、`main`

## 解析失败

- `servo_move_keyboard/scripts/servoConfigTest.py:148 multiple exception types must be parenthesized`
