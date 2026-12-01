# 三层 Fick 扩散中累计捕获次序的反转

这是一篇中文数学论文，附英文题名和摘要。源点位于区间中点，界面理想，两壁采用相同的正 Robin 反应性。论文给出两层介质的全时间排序、三层介质恰好反超三次的定理，以及三个晚时零点的精确指定定理。全三层参数族的反超总数上界仍然开放。

## 阅读和修改

`three_layer_capture.pdf` 是成稿。主文件为 `three_layer_capture.tex`，其余四个 `.tex` 文件为正文后半部、证明附录与参考文献。`figures/` 保存两幅可缩放的矢量图。稿件未指定作者和投稿期刊。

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
| 时间反演复核 | `times.py`、`manuscript_inversion_check.py` | 对未展开的传递函数作高精度数值反演，仅作为交叉核对 |

## 来源

原始基准证书见[固定主线版本](https://github.com/lm846802297-bit/three-layer-fick-diffusion/tree/00511a77257512932e38227f0adf34dff0a236a0/research)，辅助曲率的先前有限乘积诊断见[固定研究分支版本](https://github.com/lm846802297-bit/three-layer-fick-diffusion/tree/4a2aded17caae02874a31135aa946fc4640693d1/research)。本稿在这些结果上给出晚时精确插值证明、明确的晚时有理试样及其区间认证，并以特征函数直接计算 θ=1 的完整谱留数。
