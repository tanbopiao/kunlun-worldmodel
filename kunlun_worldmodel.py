# -*- coding: utf-8 -*-
"""昆仑世界模型 · 种子 v0.1

命名道统映射（立）：
  昆仑 = 万山之祖、天地之柱 —— 世界模型的种子语义：
  「山」是可观察的状态节点，「脉」是节点间的演化规则，
  「巡」是沿脉推演未来，「覆盘」是确定性重放以验证可复算。

架构主干（本种子落地）：
  Mountain —— 状态节点（名称 + 特征字典）
  Vein     —— 转移边（源节点 + 目标节点 + 特征变换算子）
  WorldLattice —— 状态宇宙：注册山与脉，执行 step / rollout / replay

算子层（待长）：当前变换算子为闭式函数；后续按轮次长出
学习式算子（从轨迹拟合脉的参数），主干接口保持不变。

纯标准库，Python >= 3.10。
"""

from __future__ import annotations

from typing import Callable, Dict, List, Optional, Tuple

Features = Dict[str, float]
Transform = Callable[[Features], Features]


class Mountain:
    """状态节点：一座山即世界的一个可观察状态。"""

    def __init__(self, name: str, features: Optional[Features] = None):
        self.name = name
        self.features: Features = dict(features or {})

    def snapshot(self) -> Tuple[str, Features]:
        return self.name, dict(self.features)


class Vein:
    """转移边：一条脉即一条演化规则（源 → 目标 + 特征变换）。"""

    def __init__(self, src: str, dst: str, transform: Optional[Transform] = None):
        self.src = src
        self.dst = dst
        self.transform = transform or (lambda f: dict(f))

    def apply(self, features: Features) -> Features:
        return self.transform(dict(features))


class WorldLattice:
    """状态宇宙：山与脉的总体，提供推演与覆盘。"""

    def __init__(self) -> None:
        self.mountains: Dict[str, Mountain] = {}
        self.veins: Dict[str, List[Vein]] = {}

    def add_mountain(self, name: str, features: Optional[Features] = None) -> None:
        if name in self.mountains:
            raise ValueError(f"山已存在: {name}")
        self.mountains[name] = Mountain(name, features)

    def add_vein(self, src: str, dst: str, transform: Optional[Transform] = None) -> None:
        if src not in self.mountains or dst not in self.mountains:
            raise KeyError(f"脉的两端必须是已注册的山: {src} -> {dst}")
        self.veins.setdefault(src, []).append(Vein(src, dst, transform))

    def step(self, name: str, vein_index: int = 0) -> Tuple[str, Features]:
        """沿第 vein_index 条脉走一步，返回（新状态名, 新特征）。"""
        candidates = self.veins.get(name, [])
        if not candidates:
            raise KeyError(f"该山没有外出的脉: {name}")
        vein = candidates[vein_index]
        return vein.dst, vein.apply(self.mountains[name].features)

    def rollout(self, name: str, steps: int, choices: Optional[List[int]] = None) -> List[Tuple[str, Features]]:
        """巡：从 name 出发推演 steps 步，返回完整轨迹（含起点）。"""
        choices = choices or [0] * steps
        trace: List[Tuple[str, Features]] = [self.mountains[name].snapshot()]
        current = name
        for i in range(steps):
            current, feats = self.step(current, choices[i])
            self.mountains[current].features = feats
            trace.append((current, dict(feats)))
        return trace

    def replay(self, trace: List[Tuple[str, Features]], choices: Optional[List[int]] = None) -> bool:
        """覆盘：按轨迹重放，逐点比对，验证推演可复算。"""
        if not trace:
            return False
        choices = choices or [0] * (len(trace) - 1)
        current, feats = trace[0]
        saved = self.mountains[current].features
        self.mountains[current].features = dict(feats)
        try:
            for i, (expect_name, expect_feats) in enumerate(trace[1:]):
                got_name, got_feats = self.step(current, choices[i])
                if got_name != expect_name or got_feats != expect_feats:
                    return False
                current = got_name
        finally:
            self.mountains[current].features = saved
        return True


def selftest() -> int:
    """种子自测：五山四脉，巡五步，覆盘必合。"""
    lat = WorldLattice()
    for name, feats in {
        "昆仑墟": {"气": 10.0, "序": 1.0},
        "天柱峰": {"气": 8.0, "序": 2.0},
        "阆风巅": {"气": 6.0, "序": 3.0},
        "玄圃台": {"气": 4.0, "序": 4.0},
        "弱水渊": {"气": 2.0, "序": 5.0},
    }.items():
        lat.add_mountain(name, feats)

    def climb(f: Features) -> Features:
        return {"气": f["气"] - 1.0, "序": f["序"] + 1.0}

    def descend(f: Features) -> Features:
        return {"气": f["气"] + 0.5, "序": f["序"] - 1.0}

    lat.add_vein("昆仑墟", "天柱峰", climb)
    lat.add_vein("天柱峰", "阆风巅", climb)
    lat.add_vein("阆风巅", "玄圃台", climb)
    lat.add_vein("玄圃台", "弱水渊", climb)
    lat.add_vein("弱水渊", "昆仑墟", descend)

    trace = lat.rollout("昆仑墟", 5)
    assert len(trace) == 6, "轨迹长度应为 6（含起点）"
    assert trace[-1][0] == "昆仑墟", "五步后应回到昆仑墟（环脉闭合）"
    assert lat.replay(trace), "覆盘必须逐点吻合（可复算）"

    broken = list(trace)
    broken[3] = (broken[3][0], {"气": 999.0, "序": 999.0})
    assert not lat.replay(broken), "被篡改的轨迹覆盘必须失败（可发现）"

    return 6  # 覆盖：注册/成脉/巡/覆盘/篡改发现/环闭合


if __name__ == "__main__":
    checks = selftest()
    print(f"kunlun-worldmodel seed selftest: {checks}/6 checks passed")
