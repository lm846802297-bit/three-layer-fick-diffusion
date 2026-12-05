# 三层 Fick 扩散中累计捕获次序的反转

这是一篇中文数学论文，附英文题名和摘要。源点位于区间中点，界面理想，两壁采用相同的正 Robin 反应性。论文给出两层介质的全时间排序、三层介质恰好反超三次的定理，以及三个晚时零点的精确指定定理。对一个静态打平试样，附录 D 还给出反向风险率的全时间导数比较、壁面导数比的单峰性与唯一实际反超。全三层参数族的反超总数上界仍然开放。

## 阅读和修改

`three_layer_capture.pdf` 是成稿。主文件为 `three_layer_capture.tex`，其余五个 `.tex` 文件为正文后半部、证明附录与参考文献。`figures/` 保存两幅可缩放的矢量图。稿件未指定作者和投稿期刊。

从全新解压的源码开始，在包含主文件的 `manuscript/` 目录连续运行以下命令三遍，以稳定交叉引用。

```console
xelatex -interaction=nonstopmode -halt-on-error three_layer_capture.tex
```

需要支持 XeLaTeX 的 TeX Live 发行版，以及 `ctex`、Fandol 字体、AMS、`mathtools`、`booktabs`、`tabularx`、`hyperref` 等标准组件。编译直接使用随包矢量图。

## 复算

从包含 `research/` 和 `manuscript/` 的根目录运行

```console
python -m pip install -r manuscript/requirements.txt
python manuscript/reproduce.py
python manuscript/make_figures.py
```

已安装所列包的环境可直接执行后两行。复算入口将每个脚本放在单独的 Python 进程运行，保留断言，任一项失败即返回错误。本次环境是 Windows、CPython 3.14.7。源码包中的 `validation/` 保存原始输出，根目录的 `SHA256SUMS` 列出归档文件摘要。

| 结果 | 计算入口（均在 `research/`） | 范围 |
| --- | --- | --- |
| 固定有理试样恰有三个简单零点 | `verify.py`、`upper.py`、`check_manuscript_brackets.py` | 有理变换符号和全时间区间计数 |
| 有限时间相切及一个早根加两个晚根 | `certify_folds.py`、`certify_late_pair.py` | 固定几何与指定临界邻域 |
| 三个晚根的临界点 | `late_triple.py`、`check_manuscript_brackets.py` | Krawczyk 包含、谱编号、全时间覆盖和晚时上界 |
| 1.02、1.04、1.06 附近的显式有理试样 | `design_prescribed_example.py`、`certify_prescribed_example.py` | 前者确定 54 位十进制输入。后者独立认证全时间恰有三根，每个时间夹区半宽为 10⁻¹² |
| 静态打平试样的辅助曲率零点 | `certify_theta_one_edge.py` | κ=4、θ=1、t≥0.01。加入解析谱尾后，曲率恰好上穿一次 |
| 同一静态打平试样的全时间导数比较与单峰性 | `certify_benchmark_comparison.py` | κ=4，全部正时间。两端反向风险率满足严格导数次序，壁面导数比在正值区间严格对数凹，实际累计捕获量恰好反超一次 |
| 时间反演复核 | `times.py`、`manuscript_inversion_check.py` | 对未展开的传递函数作高精度数值反演，仅作为交叉核对 |

## 静态打平阈值的独立核对

`research/robin_static_tie_resolvent_check.py` 使用未展开的双侧传递矩阵预解核，并以 de Hoog 与 Cohen 两种逆 Laplace 算法独立核对壁面导数比的零点。结果和运行环境见 `research/robin_static_tie_resolvent_check_output.json` 与 `research/robin_static_tie_resolvent_check_provenance.json`。该检查确认本稿附录 D 的阈值，并指出 continuation 分支另一份 CDF 矩证书的阈值不一致；对应分析见 `research/ROBIN_STATIC_TIE_THRESHOLD_DISCREPANCY_2026-12-05.md`。

## 来源

原始基准证书见[固定主线版本](https://github.com/lm846802297-bit/three-layer-fick-diffusion/tree/00511a77257512932e38227f0adf34dff0a236a0/research)，辅助曲率的先前有限乘积诊断见[固定研究分支版本](https://github.com/lm846802297-bit/three-layer-fick-diffusion/tree/4a2aded17caae02874a31135aa946fc4640693d1/research)。[原研究问题](https://github.com/lm846802297-bit/three-layer-fick-diffusion/blob/3cefdbec26423fdbea61807e3ab3d7a7e602a534/research/FOLLOWUP_INDEX.md)中固定试样的中间时间缺口由附录 D 的直接壁面比较封闭，短时界也从传递函数重新导出。对整个插值族的符号猜想及整个三层族的最大反超次数仍待证明。
