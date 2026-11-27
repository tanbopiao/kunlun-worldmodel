# -*- coding: utf-8 -*-
"""昆仑世界模型种子回归测试。"""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import kunlun_worldmodel as kw


def test_registration():
    lat = kw.WorldLattice()
    lat.add_mountain("A", {"x": 1.0})
    try:
        lat.add_mountain("A")
        assert False, "重复注册应报错"
    except ValueError:
        pass


def test_vein_requires_registered_ends():
    lat = kw.WorldLattice()
    lat.add_mountain("A")
    try:
        lat.add_vein("A", "B")
        assert False, "未注册目标应报错"
    except KeyError:
        pass


def test_rollout_and_replay():
    lat = kw.WorldLattice()
    lat.add_mountain("A", {"x": 1.0})
    lat.add_mountain("B", {"x": 0.0})
    lat.add_vein("A", "B", lambda f: {"x": f["x"] + 1.0})
    lat.add_vein("B", "A", lambda f: {"x": f["x"] - 1.0})
    trace = lat.rollout("A", 4)
    assert len(trace) == 5
    assert [t[0] for t in trace] == ["A", "B", "A", "B", "A"]
    assert lat.replay(trace), "正常轨迹覆盘应通过"


def test_tamper_detection():
    lat = kw.WorldLattice()
    lat.add_mountain("A", {"x": 1.0})
    lat.add_mountain("B", {"x": 0.0})
    lat.add_vein("A", "B", lambda f: {"x": f["x"] + 1.0})
    lat.add_vein("B", "A", lambda f: {"x": f["x"] - 1.0})
    trace = lat.rollout("A", 2)
    tampered = list(trace)
    tampered[1] = (tampered[1][0], {"x": 42.0})
    assert not lat.replay(tampered), "篡改轨迹覆盘应失败"


def test_dead_end():
    lat = kw.WorldLattice()
    lat.add_mountain("孤峰")
    try:
        lat.step("孤峰")
        assert False, "无脉可走应报错"
    except KeyError:
        pass


if __name__ == "__main__":
    test_registration()
    test_vein_requires_registered_ends()
    test_rollout_and_replay()
    test_tamper_detection()
    test_dead_end()
    print("5/5 tests passed")
