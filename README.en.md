# Kunlun World Model (昆仑)

> **Naming as Seed**: This repository grew out of Dao-tradition naming — the name carries the mapping of "naming → logical ontology → architecture → operators", and the architecture grows out of the name.
> Full article: [Naming as Seed: A Software Growth Paradigm Grown from the Dao Tradition](https://www.huodouai.com/whitepaper/naming-as-seed-article-20261128.html) · Repository panorama: [The Open-Source Window](https://www.huodouai.com/whitepaper/opensource-window-20261128.html)

**Kunlun · Eastern-Mythology World Model**

A world model built on Eastern mythology — mountains, veins, patrols and replays reimagined as structured, machine-readable state transitions.

> Seed v0.1 landed: the architecture trunk really runs (pure standard library, Python >= 3.10).

## Naming as Seed (Dao-tradition mapping)

**Kunlun (昆仑)**: the ancestor of all mountains, the pillar of heaven and earth. This is exactly what a world model must do — raise a stable skeleton for some environment, on which states can be extrapolated, recomputed, and checked for tampering.

| Dao-tradition image | Logical ontology | Architecture | Operator form |
|---|---|---|---|
| Mountain (山) | Observable state node | `Mountain` (name + feature dict) | Features as the state vector |
| Vein (脉) | Evolution rule between nodes | `Vein` (source → target + transform operator) | Closed-form function (seed); learned operators to grow |
| Patrol (巡) | Extrapolating the future along veins | `rollout` (multi-step trajectory) | Deterministic expansion |
| Replay (覆盘) | Replaying to verify recomputability | `replay` (point-by-point comparison) | Tampering can be discovered |

## Quick start

```bash
python3 kunlun_worldmodel.py          # seed self-test: 6/6 checks
python3 test_kunlun_worldmodel.py     # regression tests: 5/5
```

```python
from kunlun_worldmodel import WorldLattice

lat = WorldLattice()
lat.add_mountain("昆仑墟", {"气": 10.0, "序": 1.0})
# "昆仑墟" = Kunlun Ruins; "气" = qi (vital energy); "序" = order
lat.add_mountain("天柱峰", {"气": 8.0, "序": 2.0})  # "天柱峰" = Heaven-Pillar Peak
lat.add_vein("昆仑墟", "天柱峰", lambda f: {"气": f["气"] - 1, "序": f["序"] + 1})

trace = lat.rollout("昆仑墟", 3)   # patrol: extrapolate three steps
lat.replay(trace)                  # replay: True = recomputable
```

## Growth direction (trunk standing, operators to grow)

- **Learned veins**: fit transform-operator parameters from observed trajectories, with the `Vein` interface unchanged;
- **Multi-path veins and route choice**: several veins between the same mountains, selected by policy (`step` already supports vein_index);
- **MCP service shell**: once the trunk has grown, add a service shell following the sop-retrieval-mcp six-piece template and open it to the outside.

## Boundary and honesty statement

This repository is a seed: the trunk really runs (rollout, replay and tamper discovery all have tests),
but there are not yet any learned operators or real-environment data — no overclaiming that "the world model has been built".

- Status: seed v0.1 / architecture trunk running
- License: Apache-2.0
- Homepage: https://huodouai.com

<!-- PORTAL:START (auto portal links, do not remove) -->

---

<p align="center">🧩 <a href="https://www.modelscope.cn/profile/zongyuanroot">ModelScope · Works page</a></p>
<!-- PORTAL:END -->
