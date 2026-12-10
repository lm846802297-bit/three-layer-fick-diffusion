# 《Cumulative-Capture Reversals in Diffusive Transport》Lean 核验

审查对象为本轮提供的 20 页正文《Cumulative-Capture Reversals in Diffusive Transport: Shape Constraints, Spectral Cancellation, and a Three-Layer Application》及 28 页补充材料（文件名均为第 (8) 版）。这里保存 Lean 源、复现脚本及构建日志，不改论文源稿。

| 对照位置 | 核验内容 | 范围 |
|---|---|---|
| 正文命题 2.1、引理 6.1 | 严格对数凹性排除同一正水平的第三个交点；连续延伸到 t=0 后，先对 H、再对指数加权后的 F 用 Rolle 定理。 | 已完全核验该抽象命题（包括非换号切点）；不使用 PDE 证书。 |
| 正文定理 6.3 | 对任意参数集逐点应用该命题，并从负二阶导数导出严格对数凹性。 | 推论已核验；真实模型上的传递恒等式、正性、全时域曲率和六参数盒证书仍是输入。 |
| 正文 §3、定理 7.1、补充材料 S3 | 校验基准的两支静态电阻与 1/2 分配的代数；从首模极限和滤波比上穿导出唯一简单零点；校验 112 项之后的解析尾界及端点符号的区间推出规则。 | 不把零频 resolvent 的物理推导、首模数值正性或 112 项各自的区间证书视为 Lean 已证。 |
| 正文定理 2.2、补充材料 S12 | 任意有限项数的不重复实指数之和的零点上界；有序取样上的指数插值齐次系统只有零解。 | 已核验有限指数核心。无限谱尾、带参数收敛、局部逆映射以及实际 Fick–Robin 谱系数消除尚未形式化。 |
| 正文 §§8–12、对应补充材料 | 真正的晚根渐近、三次反超实例、两层一致排除。 | 本轮未验证，不以有限指数引理替代这些结论。 |

## 运行

在 PowerShell 执行：

    .\research\lean-capture-crossings\verify.ps1

复用同级的 Lean_Research 项目。Lean 4.36.0；Mathlib 提交 fc4f59e577feb1a4956671bc04ac18aaaf8cd842。每轮把这组模块的产物输出到新建的临时目录，不重装 Mathlib；日志列出各文件的 SHA-256 和核心定理的公理依赖。期望仅标准依赖 propext、Classical.choice、Quot.sound，无 sorryAx 或自设公理。
