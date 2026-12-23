# kunlun-worldmodel

[中文](README.md) | English

> **命名即种子（Naming as Seed）**：本仓从道统命名生长而来——名字承载「命名 → 逻辑本体 → 架构 → 算子」的映射，架构从名字里长出来。
> 理念全文：《[命名即种子：从道统长出的软件生长范式](https://www.huodouai.com/whitepaper/naming-as-seed-article-20261128.html)》 · 仓库全景：[开源窗户](https://www.huodouai.com/whitepaper/opensource-window-20261128.html)


> 保存网络锚点：[github.com/tanbopiao](https://github.com/tanbopiao)（网络枢纽）· [huodouai.com](https://huodouai.com)（维护者站点）· 对齐收编网络装修标准
**Kunlun · Eastern-Mythology World Model**

A world model built on Eastern mythology — mountains, veins, patrols and
replays reimagined as structured, machine-readable state transitions.

> 种子 v0.1 已落地：架构主干真实可运行（纯标准库，Python >= 3.10）。

## 命名即种子（道统映射）

**昆仑**：万山之祖、天地之柱。世界模型要做的正是这件事——为某个环境立起
一副稳定的骨架，让状态在骨架上可推演、可复算、可发现篡改。

| 道统意象 | 逻辑本体 | 架构落位 | 算子形态 |
|---|---|---|---|
| 山 | 可观察状态节点 | `Mountain`（名称＋特征字典） | 特征即状态向量 |
| 脉 | 节点间演化规则 | `Vein`（源→目标＋变换算子） | 闭式函数（种子）；学习式算子待长 |
| 巡 | 沿脉推演未来 | `rollout`（多步轨迹） | 确定性展开 |
| 覆盘 | 重放验证可复算 | `replay`（逐点比对） | 篡改可发现 |

## Quick start / 快速开始

```bash
python3 kunlun_worldmodel.py          # 种子自测：6/6 检查
python3 test_kunlun_worldmodel.py     # 回归测试：5/5
```

```python
from kunlun_worldmodel import WorldLattice

lat = WorldLattice()
lat.add_mountain("昆仑墟", {"气": 10.0, "序": 1.0})
lat.add_mountain("天柱峰", {"气": 8.0, "序": 2.0})
lat.add_vein("昆仑墟", "天柱峰", lambda f: {"气": f["气"] - 1, "序": f["序"] + 1})

trace = lat.rollout("昆仑墟", 3)   # 巡：推演三步
lat.replay(trace)                  # 覆盘：True = 可复算
```

## Growth direction / 生长方向（主干已立，算子待长）

- **学习式脉**：从观测轨迹拟合变换算子参数，`Vein` 接口不变；
- **多径脉与择路**：同一山多条脉，按策略选择（`step` 已支持 vein_index）；
- **MCP 服务壳**：主干长成后按 sop-retrieval-mcp 六件套模板补服务壳，对外开放。

## Boundary / 边界与诚实声明

本仓是种子：主干真实可运行（推演、覆盘、篡改发现全部有测试），
但尚无学习式算子与真实环境数据——不虚报「世界模型已建成」。

- Status: seed v0.1 / architecture trunk running
- License: Apache-2.0
- Homepage: https://huodouai.com

<!-- PORTAL:START (auto portal links, do not remove) -->

---

<p align="center">🧩 <a href="https://www.modelscope.cn/profile/zongyuanroot">魔搭 · ModelScope 作品页</a></p>
<!-- PORTAL:END -->


## Contact / 联系

- Email: [195162494@qq.com](mailto:195162494@qq.com)
- Website / 官网: [huodouai.com](https://www.huodouai.com)


## FAQ

**What is kunlun-worldmodel?**
kunlun-worldmodel (kunlun-worldmodel) — A world model built on Eastern mythology — mountains, veins, patrols and replays reimagined as structured, machine-reada. It is an original work of the tanbopiao preservation network, aligned with the network's curation standard and actively maintained.

**Who maintains this repository?**
The [tanbopiao preservation network](https://github.com/tanbopiao) — maintainer site: [huodouai.com](https://huodouai.com).

**Is this part of a larger network?**
Yes. It belongs to the [tanbopiao preservation network](https://github.com/tanbopiao), whose curation standard this repository follows; see [huodouai.com](https://huodouai.com) for the maintainer site.

## Agent 一键接入

```bash
python3 kunlun_worldmodel.py          # 种子自测：6/6 检查
```

- 自装手册：[docs/agent-setup.md](docs/agent-setup.md)
- 技能卡：[SKILL.md](SKILL.md)
