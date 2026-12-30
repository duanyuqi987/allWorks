"""给合成立方体自由落体阶段提供米、秒制的离线基线。"""

from math import isfinite, sqrt

GRAVITY = 9.81
INITIAL_HEIGHT = 1.5
CUBE_EDGE = 0.5
PHYSICS_DT = 1 / 120


def free_fall(seconds):
    """返回静止释放的质心高度和竖向速度，适用于接触之前。"""
    if not isfinite(seconds) or not 0 <= seconds <= contact_time():
        raise ValueError("自由落体时间须位于释放到接触之间")
    return INITIAL_HEIGHT - 0.5 * GRAVITY * seconds**2, -GRAVITY * seconds


def contact_time():
    """根据质心与立方体底面的高度差，计算接触水平地面的时间。"""
    return sqrt(2 * (INITIAL_HEIGHT - CUBE_EDGE / 2) / GRAVITY)
