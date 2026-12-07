- **Current theorem status (2026-12-06):** the corrected right-wall CDF transfer is `-log(1+v*e3)`. The three corrected reverse-hazard interval replays pass (273/273, 108/108, 180/180), together with the analytic origin and late-scalar certificates, giving \(\Delta(t)>0\) for all \(t>0\). The corrected curvature ledger is 778/778 boxes plus 450/450 T-shape panels, giving \(\mathcal R<0\) on \(0<t<t_\star\). The current threshold is \(0.10462124<t_\star<0.10462125\); see [strict log-concavity certificate](ROBIN_CAPTURE_RATIO_STRICT_LOG_CONCAVITY_CERTIFICATE.md), [corrected full-domain curvature certificate](ROBIN_CORRECTED_CDF_FULL_DOMAIN_CURVATURE_CERTIFICATE_2026-12-05.md), and the three `robin_delta_corrected_transfer_*_provenance_2026-12-06.json` records.
- **Historical readiness note (2026-12-05):** the earlier pending items and threshold near \(0.1152143\) are superseded by the corrected CDF-transfer replays and the 778/450 curvature certificates.
- **Superseded native output (preserved unchanged):** `robin_capture_curvature_full_domain_certificate_output.json` records the pre-correction threshold near `0.1152143` and the status `AUDIT_REQUIRED_AFTER_ERROR_DOMAIN_CHECK`. It is historical audit evidence, not an active theorem status; the active result is the corrected 778-box/450-panel certificate linked above. The old JSON is intentionally retained byte-for-byte; see [its status record](robin_capture_curvature_full_domain_certificate_output.status.md).
- [局部参数稳定性：恰好一次/两次反超的分界与晚时根逃逸](ROBIN_LOCAL_PARAMETER_STABILITY_CROSSING_CLASSIFICATION.md)：在六维参数族 \(D_1,D_2,D_3,z,\kappa_L,\kappa_R\) 的某个开邻域内，证明 \(N_{\rm cross}=1\) 当 \(d_\infty=(\mathcal R_R-\mathcal R_L)/(\mathcal R_R+\mathcal R_L)\le0\)，而 \(N_{\rm cross}=2\) 当 \(d_\infty>0\)。第二个根在静态打平面处以对数规律逃向无穷远；该结论为定性局部定理，邻域半径尚未显式量化。
- [Robin 反应性单调性与捕获穿越根运动定理](ROBIN_REACTIVITY_MONOTONICITY_AND_ROOT_MOTION_THEOREM.md)：由指数局部时阈值给出左右反应系数下捕获差的全阶导数期望公式，证明其完全单调性、左右壁参数下的严格根运动方向、二阶局部时余项、特征值凹性及晚时第二根的两项对数逃逸展开。
- [局部时 Taylor 余项与穿越时间定量稳定性定理](ROBIN_LOCAL_TIME_TAYLOR_AND_CROSSING_STABILITY_THEOREM.md)：给出右壁反应系数下任意阶响应导数的显式统一上界、带确定符号的 Taylor 余项，以及由穿越斜率控制的单壁及双壁反应系数根位移 Lipschitz 界。重用已认证的 \(10^{-12}\) 参数切片和基准根夹区，将首次穿越的统一夹区从 \((0.06410,0.06415)\) 收紧到 \((0.064111054441320,0.064111054441790)\)，没有重新计算谱根或区间面板；复用依赖和标量算术环境记录于 ROBIN_LOCAL_TIME_TAYLOR_CROSSING_STABILITY_PROVENANCE.json。
- [Robin 捕获差的 Laplace 测度表示与严格对数凸性定理](ROBIN_LAPLACE_MEASURE_AND_LOG_CONVEXITY_THEOREM.md)：将 \(1+\Delta\) 表示为有限正边界局部时测度的 Laplace 变换；对数曲率精确等于指数倾斜局部时分布的方差，并给出全阶累积量公式。
- [扩散系数与界面位置的 Duhamel／传输形状灵敏度定理](ROBIN_DIFFUSIVITY_INTERFACE_DUHAMEL_THEOREM.md)：用热半群 Duhamel 公式给出三个扩散系数对捕获响应的精确导数；对移动界面使用连续通量的 Hadamard 形状导数，避免把界面两侧不连续的导数误当成单一导数。另给出 resolvent、二阶时间序列和穿越时间灵敏度公式。
- [六维滤波曲率参数导数上界引理](ROBIN_SIX_PARAMETER_FILTERED_CURVATURE_BOUND_LEMMA.md)：给出 \(\partial_{\theta_j}\Psi\) 的精确表达式，并把 \(M_\eta\) 归约为有限组响应 jet 的上下界；再用 Duhamel 三角时间卷积和谱展开控制这些 jet。尚未计算最终六维半径。
- [静态阻力分岔超曲面与多参数晚时根逃逸定理](ROBIN_STATIC_TIE_HYPERSURFACE_AND_MULTIPARAMETER_ESCAPE_THEOREM.md)：显式给出六维参数空间中等阻力分岔面的方程和梯度，并以静态捕获差作为法向坐标，证明任意横截参数路径上的第二个零点满足普适对数逃逸律；给出法向坐标下的两项渐近展开。
- [主 Robin 特征值的联合凹性与参数灵敏度定理](ROBIN_PRINCIPAL_EIGENVALUE_CONCAVITY_THEOREM.md)：固定界面位置时，证明最低特征值对三个层扩散系数和两个壁面反应系数严格递增、联合凹，并给出 Hellmann--Feynman 一阶导数、谱和形式的二阶导数及界面位置的特征行列式灵敏度公式。
- [物理捕获响应与穿越时间的谱灵敏度定理](ROBIN_SPECTRAL_CAPTURE_RESPONSE_SENSITIVITY_THEOREM.md)：将六维参数导数写成静态阻力导数、特征值导数和模态系数导数的收敛谱级数，并给出简单穿越根的一阶、二阶隐函数灵敏度公式。
- [滤波响应严格对数凹性的定量持续性定理](ROBIN_QUANTITATIVE_LOG_CONCAVITY_PERSISTENCE_THEOREM.md)：将六维对数凹性稳定性归约为固定端点坐标下的紧区间曲率裕量、参数导数上界，以及短时光学端点和阈值端点的统一渐近控制；给出显式半径公式，尚未填入最终六维数值半径。
- **已认证窄区间：** [显式右壁参数稳定性证书](ROBIN_KAPPA_R_EXPLICIT_LOCAL_STABILITY_CERTIFICATE.md) 证明固定几何和 \(\kappa_L=4\) 时，\(\kappa_R\in[4-10^{-12},4+10^{-12}]\) 的穿越分类，区间内每个正时间零点均简单；六个源码、输入、原生输出和运行环境由 [provenance](ROBIN_KAPPA_R_EXPLICIT_SLICE_PROVENANCE.json) 固定。此前 \(10^{-12}\) 基准证书继续有效。
- **扩大区间候选：** [\(10^{-10}\) 右壁参数切片](ROBIN_KAPPA_R_1E10_SLICE_STABILITY_CERTIFICATE.md) 已有证明结构及多数区间输出；原生子区间日志汇总、损坏的首穿越输出行和完整哈希清单仍待补齐，因此不升级为已验收证书。
- [1e-10 右侧 Robin 参数切片的可复现性审查](ROBIN_KAPPA_R_1E10_REPRODUCIBILITY_AUDIT.md)：已有数学证明框架与大部分区间输出；100 个晚时子区间的原生汇总、首个零点输出的损坏行修复，以及完整 SHA-256 provenance 尚待补齐。因此 1e-10 结果暂列候选证书，不升级为最终验收。
- [固定等阻力 \(\kappa=4\) 基准的恰好一次捕获顺序反转定理](ROBIN_EXACT_ONE_CROSSING_REFINEMENT.md)：在严格对数凹性基础上，利用 \(G_R/G_L\) 的加权历史平均结构和正的第一模态系数，进一步得到唯一简单过零；认证夹区为 \((0.06411105444155,0.06411105444156)\)。原 112 模态区间输出和依赖源码已原样归档。
- [固定 \(\kappa=4\) 三层 Fick–Robin 的至多两次捕获顺序反转定理](ROBIN_AT_MOST_TWO_CROSSINGS_THEOREM.md)：以物理累计捕获差 \(\Delta_{\rm cap}=A_L-A_R\) 为对象。严格对数凹性证书给出导数响应比 \(r=G_R'/G_L'\) 的单峰超水平集；利用 \(G_L'>0\)、\(J=(\partial_t+\lambda_1)\Delta_{\rm cap}\) 与两次 Rolle 论证，严格得到 \(N_{\rm cross}\le2\)（计入所有不同正时间零点，因而也控制严格反超）。证明链和端点条件见定理文件。
- [\(\kappa=4\) 三层 Fick–Robin 导数响应比的严格对数凹性](ROBIN_CAPTURE_RATIO_STRICT_LOG_CONCAVITY_CERTIFICATE.md)：精确物理量为 \(r(t)=G_R'(t)/G_L'(t)\)，不是累计捕获概率比。由 \((\log r)''=-\Delta+\mathcal R\)、全半轴 \(\Delta>0\) 和 \((0,t_\star)\) 上 \(\mathcal R<0\)，得到严格对数凹性及至多一个驻点。当前阈值括区为 \(t_\star\in(0.10462124,0.10462125)\)。论文结构、精确卷积分解和文献定位见 ROBIN_CAPTURE_RATIO_PAPER_ARCHITECTURE.md。
- [尾部平均风险率二次判据的独立连续认证](ROBIN_TAIL_AVERAGE_QUADRATIC_CERTIFICATE.md)：对 \([0.07,0.114]\) 的 440 个有理面板全部通过，最小精确二次裕量为 \(0.7883126986454061\ldots\)，32 个独立直接累积量检查通过，9/9 SHA-256 manifest 检查通过。这是对 T-shape 主证书的独立直接曲率复核；下段 \([1/256,0.07]\) 已由 1210/1210 直接曲率面板闭合，无需再运行尾部平均计算。完整覆盖审计见 robin_full_domain_coverage_audit_2026-12-05.json。
- **Historical component-reduction route (superseded by the corrected full-domain curvature certificate):** the decomposition \(\mathcal R=R_T+R_X\) and the earlier X-score estimates remain useful derivations. The point diagnostic near \(t=0.06500023\) is retained as research history; the active continuous proof is the corrected 778-box total-curvature cover and 450-panel T-shape cover.
- [导数响应比的最终曲率归约与正确 CDF 传递因子诊断](ROBIN_CAPTURE_RATE_CURVATURE_FINAL_REDUCTION.md)：\(\mathcal C=(\log r)''=-\Delta+\mathcal R\)，正确 CDF 传递因子为 \(R_\theta=R_XR_Z^\theta\)。13 个点的 mpmath.iv 结果仍仅作点诊断。原点渐近已纠正为有限极限 \(R_0\in[-988.932053916709,-988.932053916708]\)，且新的精确有理数导数包络证明 \(\mathcal R(t)<-798.56\) 于 \(0<t\le1/6400\)。阈值侧渐近为 \(-1/(t_\star-t)^2+O((t_\star-t)^{-1})\)。连续中间曲率覆盖仍待完成。

- [正确 CDF 传递因子的中间时间 Arb 覆盖（待执行）](ROBIN_DELTA_CDF_TAYLOR_INTERVAL_CERTIFICATE.md)：CDF 传递因子已修正为 \(R_\theta=R_XR_Z^\theta\)，214 盒驱动和输入已准备，但当前运行环境缺少 python-flint 0.9.0，无法实际执行。此前写入的 214 个接受盒和下界 \(0.1906902045\) 未经真实运行，现已撤回，不作为证明证书。短时、首谱边缘、N=8 双谱瓣模块本身使用正确传递因子；晚时标量证书独立于该 CDF 轮廓。
- [Late-time scalar D interval certificate for the reverse-hazard gap](ROBIN_DELTA_LATE_SCALAR_INTERVAL_CERTIFICATE.md): 使用精确标量判据 \(\mathcal D(\varepsilon)\)，取 \(\varepsilon=0.035\)，以 80 位 mpmath.iv 区间算术、82 个全局 X 根、21 个左右半谱根及解析无限谱尾，认证 \(\mathcal D(0.035)>16.6704063459\)。因此严格得到 \(\Delta(t)=h_X'(t)-h_T'(t)>0\) 对全部 \(t\ge0.070\) 成立。光学端点负瓣、X/Z 谱尾和 \(u_\psi\) 的唯一极小点均已纳入验收。结合短时和第一谱边缘区域，该区域与新完成的 CDF-contour 连续覆盖重叠，联合给出全晚时域正性。源码、输入、原生输出和 provenance 均已归档。
- [负曲率端点最大值的解析证明](ROBIN_BRASCAMP_LIEB_ENDPOINT_DEFECT_REDUCTION.md)：由全时间唯一曲率零点定理得 \((\log f_Z)''>0\) 于 \(s>z_*\)，再结合谱展开 \(f_Z(s)\to0\)，严格推出 \(f_Z'(s)<0\) 于 \(s>z_*\)。与 Q30 证书 \(Q_Z'>0\) 结合，得到 \(-C_Z=Q_Z/f_Z^2\) 在 \([z_*,t_0]\) 严格递增，因此条件势凸性完全归约为单一端点不等式 \(-C_Z(t_0)<A_X(t_0)\)。单调性已解析证明；端点比较尚待证明。
- [Brascamp--Lieb 条件势负曲率缺陷的端点归约](ROBIN_BRASCAMP_LIEB_ENDPOINT_DEFECT_REDUCTION.md)：利用固定 Robin 延迟曲率唯一零点 \(z_*\in(0.01102,0.01103)\) 和 \(A_X'=-h_X''<0\)，将 \(0<t\le t_0=0.01103\) 上的条件势凸性 \(A_X(u)+C_Z(t-u)>0\) 归约为单一端点比较 \(\sup_{z_*\le s\le t_0}[-C_Z(s)]_+<A_X(t_0)\)。若再证明已有 Q30 窗口中的 \(f_Z'<0\)，因 \(Q_Z'>0\)，负曲率幅值 \(-C_Z=Q_Z/f_Z^2\) 在该段递增，端点比较进一步化为 \(Q_Z(t_0)/f_Z(t_0)^2<A_X(t_0)\)。这是解析归约；端点不等式及 \(f_Z'<0\) 仍待从现有谱乘积证明，短时 \(h_\theta,N_\theta\) 估计也仍待完成。
- [利用非对称 Brascamp--Lieb 保留方差抵消的反向风险率上界](ROBIN_BRASCAMP_LIEB_REVERSE_HAZARD_CURVATURE_BOUND.md)：在条件势曲率 \(V''=A_X+C_{Z_\theta}\) 非负时，交换非对称 BL 不等式中的两个函数，得到 \(A_\theta\le\mathbb E_{\pi^-}C_{Z_\theta}=h_\theta^2-A_\theta\)，故 \(A_\theta\le h_\theta^2/2\)、\(\lambda_\theta\le(th_\theta)^2/2\)。进一步允许 \(C_{Z_\theta}\ge-\eta A_X\)，得到 \(A_\theta\le[h_\theta^2+2N_\theta]/(2-\eta)\)，其中负曲率缺陷 \(N_\theta\) 精确局限在 \(u<(t-z_\theta^*)_+\) 的光学端点区间。解析结构已证明；\(th_\theta\)、\(\eta\) 和 \(N_\theta\) 的模型统一界尚待推出。
- [Robin 卷积反向风险率的精确条件曲率恒等式](ROBIN_CONVOLUTION_REVERSE_HAZARD_EXACT_CURVATURE_IDENTITY.md)：对 \(\pi^-_{t,\theta}(du)\propto F_X(u)f_{Z_\theta}(t-u)\,du\) 严格证明 \(A_\theta=-\operatorname{Cov}_{\pi^-}(h_X,\ell_{Z_\theta})=\mathbb E_{\pi^-}A_X-\operatorname{Var}_{\pi^-}(h_X)\)，并给出 Hoeffding 核表示 \(A_\theta=\iint K^-A_XC_{Z_\theta}\)。这确认了方差抵消是上界证明的核心；直接丢弃方差项只给出不够尖锐的上界。此前候选 \(\Lambda=11\) 暂不作为已证常数，下一步需要从 Robin 光学端点的匹配渐近与方差项共同推出显式 \(\lambda_\theta(t_0)\) 上界。
- [无移动根、无谱带求积的精确双谱瓣比较](ROBIN_ANALYTIC_ROOT_FREE_TWO_BAND_PROOF.md)：由 \(H_{\theta,t}\) 单次正到负穿越，定义 \(G(u)=e^{-ux_0}M_\theta(u,t)\) 并严格证明 \(G'<0\)，得到第一带负瓣和第二带正瓣的精确端点指数界。进一步利用双侧弹性 \(p\le e\le q\) 与 \(A(t)t^2\le\Lambda\)，从 \(H(x_0)=0\) 推出 \(t-x_0\ge(1-r_\Lambda)t\)，其中 \(r_\Lambda\) 是显式单调函数 \(L_{p,q}\) 的唯一逆像。这样把完整无限谱积分的正性归约为三个标量不等式：\(A(t)t^2\le\Lambda\)、\(Q_{\rho_3}>0\)、\(\mathcal L_\Lambda>0\)，完全消除移动零点和双谱带数值求积。又因 \((A t^2)'=(A t^2)(2-e)/t<0\)，第一项只需在桥梁左端 \(t_0=0.01103\) 证明一次。该文件给出完整解析推导；三个标量不等式尚待从精确传递结构推出。此前有限模双谱带扫描只作探索，不作为证明。
- [\(\theta=1\) 双谱带有限模积分的 N=2000 阶数交叉检查](robin_theta1_weighted_spectral_integral_N2000_order8_output.txt)：对 31 点扫描中的代表时刻，将每带 Gauss–Legendre 阶数从 6 提高到 8，\(J_{2000}\)、\(B_2\)、\(B_3\) 和 \(B_2+B_3\) 在显示精度内保持一致。左端 \(t=0.01103\) 的 \(B_2+B_3=1760.797301093\)，右端 \(t=0.01769\) 为 \(2338.128903930\)。这加强了双谱带数值诊断的积分收敛性；连续时间和无限谱认证仍待完成。
- [第二谱边界与双谱带支配的加权积分降维](ROBIN_EXPONENTIAL_TILT_WEIGHTED_SPECTRAL_REDUCTION.md)：利用 \(H_{\theta,t}\) 单次正到负穿越，证明 \(Q_{\rho_3,\theta}(t)>0\) 可推出所有 \(u\ge\rho_3\) 的 \(Q_{u,\theta}(t)>0\)，因此所有谱带 \(j\ge3\) 均为正贡献。完整谱积分的正性只需再证明有限带不等式 \(B_2+B_3>0\)。对 \(\theta=1,N=2000\) 在 31 个时间点上计算，得到 \(\min Q_{\rho_3}=369.8704\)、\(\min B_3=2131.1594\)、\(\min(B_2+B_3)=1760.7973\)、\(\min J_{2000}=16486.4657\)。在左端 \(Q_{\rho_2}<0\) 而完整谱和仍大幅为正，说明第一谱边界单独判据过强。连续时间区间认证、无限谱尾和全 \(\theta\) 推广仍待完成。
- [首谱边缘 \(\theta=1\) 方差保留路线的 N=1600/2000 延伸诊断](robin_first_edge_theta1_variance_reduction_extended_convergence_output.txt)：在 2000-bin、8 点 Gauss–Legendre 分区下，有限模 N=1600、2000 的 first-edge 根分别为 0.01768157228426141、0.01768345425675588；方差余量分别为 1398.5208、1405.8547，继续沿 N=100–800 的正余量趋势收敛。N=2000 左端点 quad 有 roundoff warning，且本地重构脚本 SHA 与仓库原脚本不同，因此只记作独立有限模诊断，不升级为证书。正式 \(\theta=1\) 认证仍是 certify_edge_projection_output.txt 中全传递 Arb margin lower \(>891.21838\)。来源指纹、运行环境及警告已记录在 robin_first_edge_theta1_variance_reduction_provenance.json。
- [指数倾斜谱边界判据的时间分区修正](ROBIN_EXPONENTIAL_TILT_WEIGHTED_SPECTRAL_REDUCTION.md)：新增第 6 节指出固定谱边界 \(u=\rho_2\) 在光学短时间端满足 \(R_{\rho_2,\theta}''<0\)，故 \(M_\theta(\rho_2,t)>0\)，第一边界充分判据不能覆盖短时间端；短时间由 Weyl 高频项控制，第一边界只可能在其零点之后关闭全部高频谱段。现有 \(\theta=1\) 的 400 模零点 \(t_{\rm edge}^{(400)}\simeq0.01765339678\) 仅为有限模诊断。剩余核心区间应分为短时间 \(t\le z_*<0.01103\)、中间区 \(z_*<t<t_{\rm edge}(\theta)\)、第一边界零点之后三个区域；中间区需直接聚合谱积分或使用保留方差项的 Green 恒等式。
- [\(\theta=1\) 双谱带边缘诊断的独立复现](robin_theta1_two_band_edge_output.txt)：用 400/800 模、41 点时间网格和每带 16 点 Gauss-Legendre 复现双谱带判据。得到 \(\min Q_{\rho_3,1}=381.0241\)（N=400）、\(374.0661\)（N=800），以及 \(\min(B_2+B_3)=1570.2496\)、\(1572.1493\)。早期第一带为负，第二带补偿后两带和仍有大于 1.5×10^3 的正余量。由 \(H\) 的单次穿越，\(Q_{\rho_3,1}>0\) 可传播为所有 \(u\ge\rho_3\) 的正谱贡献，因此无限高频尾不再需要逐模计算。当前仍为 \(\theta=1\) 有限模点诊断；全 \((\theta,t)\) 连续认证未完成。完整归约见 ROBIN_TWO_BAND_SPECTRAL_BRIDGE_REDUCTION.md，源码和 provenance 见 robin_theta1_two_band_edge_*。
- [\(\theta=1\) 高频谱尾的早期 (u_0=5000) 诊断（已被更紧的 \(u_0=\rho_3\) 归约取代）](robin_theta1_lowband_spectral_output.txt)：在 400/800 模 41 点网格上得到 \(Q_{5000,1}>0\) 和前十带聚合正值。后续发现可直接从 \(\rho_3=246.3903\) 开始传播正号，只需处理前两带；因此当前主路线采用下方双谱带归约，不再使用 5000 截断。
- [固定 cutoff 的双谱带标量瓣比较](ROBIN_TWO_BAND_SPECTRAL_BRIDGE_REDUCTION.md) 第 6 节：进一步定义 \(G(u)=e^{-ux_0}M_\theta(u,t)\)，证明 \(G'(u)<0\)，从而将第一谱带负贡献上界和第三谱带正贡献下界写成 \(Q_{\rho_2},Q_{u_0}\) 的显式函数。若固定 \(\epsilon\) 满足 \(H_{\theta,t}(\epsilon)<0\)，即可用 \(t-\epsilon< t-x_0<t\) 消去移动零点，形成仅需认证 \(H(\epsilon)\)、\(Q_{\rho_3}\) 和一个标量余量的最终验收条件。
- [双谱带负正瓣的标量解析界](ROBIN_TWO_BAND_SPECTRAL_BRIDGE_REDUCTION.md) 第 6 节：定义 \(G(u)=e^{-ux_0}M_\theta(u,t)\)，利用单次穿越证明 \(G'(u)<0\)。由此把第一谱带的负贡献用 \(Q_{\rho_2}\) 上界，把第三谱带的正贡献用任意 \(Q_{u_0}\) 下界，得到无需谱带数值积分的显式下界 (6.3)。进一步若能认证固定点 \(H_{\theta,t}(\epsilon)<0\)，即可用固定 \(\epsilon\) 消去移动零点 \(x_0(\theta,t)\)，形成三个标量条件 \(H(\epsilon)<0,Q_{\rho_3}>0,\mathcal L_\epsilon>0\)，供最终连续区间认证使用。
- [加权 Robin 谱积分的双谱带归约](ROBIN_TWO_BAND_SPECTRAL_BRIDGE_REDUCTION.md)：利用 \(Q_{u,\theta}=-u e^{-ut}M_\theta(u,t)\) 和 \(H_{\theta,t}\) 的单次正到负穿越，证明 \(Q_{\rho_3,\theta}>0\) 后所有 \(u\ge\rho_3\) 的谱贡献均非负。因此只需认证两个有限条件 \(Q_{\rho_3,\theta}(t)>0\) 与 \(B_2(\theta,t)+B_3(\theta,t)>0\)，即可推出完整无限谱积分 \(J_\theta''(t)>0\)。对冻结 \(\kappa=4,\theta=1\) 的 201 点时间网格，N=800/24 点 Gauss 诊断给出 \(\min Q_{\rho_3}=374.0661\)、\(\min(B_2+B_3)=1572.1493\)；N=400 结果一致。第一谱带在早时确实为负，但第二谱带有足够大的正贡献。连续 \((\theta,t)\) 认证仍待完成；目前只完成 \(\theta=1\) 有限模式诊断。
- [指数倾斜标量条件与首谱边缘诊断](robin_first_edge_exponential_tilt_output.txt)：证明 \(\mathcal Q_\theta(t)>1\iff R_{\rho_2,\theta}''(t)>0\iff M_\theta(\rho_2,t)<0\)，因此该降维与已有 first-spectral-edge test 完全等价，而非独立新判据。对 \(\theta=1\) 的 400/800 模有限留数诊断得到首边缘零点分别为 \(0.01765339678\)、\(0.01767216928739\)；800 模在 \(t=0.01103,0.014,0.016,0.017,0.01765\) 比值小于 1，在 \(0.018,0.020,0.0231,0.025\) 大于 1。故首边缘充分条件不能单独关闭 \(0.01103\le t\le0.01767217\) 的整个桥梁。半参数 de Hoog 点检查显示 \(\theta=1/2\) 的阈值位于 \(0.0140\)–\(0.0142\)，\(\theta=3/4\) 位于 \(0.0150\)–\(0.0160\)，尚未证明阈值随 \(\theta\) 单调。源码、输入、输出、root refinement 和 provenance 已归档。
- [加权 Robin 谱积分的指数倾斜降维](ROBIN_EXPONENTIAL_TILT_WEIGHTED_SPECTRAL_REDUCTION.md)：利用 \(\Pi_Z(y)=\int_{\rho_2}^{\infty}e^{-uy}m(u)\,du\) 与 \(H_{\theta,t}\) 的单次正到负穿越，证明若单一端点指数矩 \(M_\theta(\rho_2,t)=\int_0^t e^{\rho_2x}H_{\theta,t}(x)\,dx<0\)，则对所有 \(u\ge\rho_2\) 均有 \(M_\theta(u,t)<0\)，从而整个谱积分 \(I_\theta(t)<0\)。再由分部积分得到精确标量验收条件 (3.1)，只需比较一个指数加权的密度积分与显式阈值。该标量条件尚未完成数值或解析认证；下一步先取得并固定 \(\rho_2\)，再对 \((\theta,t)\) 的剩余有限时间桥做向外舍入区间计算。
- [Robin 目标时间窗单次穿越定理](ROBIN_THEOREM_WINDOW_SINGLE_CROSSING.md)：结合双侧弹性解析引理、完整光学尾部有理数证书和紧区间 Boost.Interval 连续覆盖，现已严格证明对所有 \(\theta\in[0,1]\)、\(0<t\le0.025\)，\(H_{\theta,t}\) 恰好有一次正到负穿越。紧区间覆盖包含 5158 个通过终端盒、1043 个证明位于楔形域外的盒、0 个未解决盒；完整光学尾部给出 \(q_2<0.021342004,q_3<0.012236891\)。原论文最终单峰性仍待加权 Robin 谱积分负性证明。
- [完整光学尾部 q2/q3 认证](robin_elasticity_complete_optical_q2q3_bounds_output.txt)：通过 \(R_\theta(h)n_1^{\theta-1}G_\theta(v_2,v e_3)\) 的精确分解，将主路径、全部 \(n_1\) 反射幂次、\(v_2/e_2\)、\(v e_3\) 以及最终传递矩阵分母统一纳入 CDF 系数预算。使用 Cauchy 多圆盘系数界和精确有理数路径几何尾和，得到 \(q_2<0.021342004<0.022\)、\(q_3<0.012236891<0.013\)。由此完整光学尾部满足 \(2.96834375\le e_\theta\le3.0497491\)，通过双侧弹性判据。源码、输入、输出及 provenance 见 robin_elasticity_complete_optical_q2q3_bounds.*。紧区间连续 Arb 覆盖仍待执行。
- [主路径系数卷积后的完整 n1 反射族界](robin_elasticity_first_reflection_full_mainpath_bounds_output.txt)：重新把 \(R_\theta(h)\) 主路径系数与 \(n_1^{\theta-1}\) 的反射级数做卷积。对 \(m=1\) 使用 \(c_0,\ldots,c_{16}\) 的 Bernstein 区间界，对 \(m\ge2\) 使用 \(|R_\theta(9w/11)^m|<9\) 的 Cauchy 界及精确有理数路径尾和。直接合并 CDF 层面的 \(W_{\rm main}+W_{n_1}\)，得到 \(q_2<0.02134201692431\)、\(q_3<0.01223703946311\)。剩余 \(v_2/e_2\)、\(v e_3\) 及其传递分母预算分别为 \(6.58\times10^{-4}\)、\(7.63\times10^{-4}\)。此前未含主路径卷积的 first-reflection-only 估计不再作为正式 CDF 证书；后续完整传递因子证书已关闭全部光学尾部。
- [紧区间连续 Arb 执行队列](robin_elasticity_ratio_bounds_provenance.json)：已在用户自托管 Windows runner 上准备原生 Arb 工作流，固定项目源码提交 2ca74c05b509ad5c0afb296cac0f45744fb6b776；控制仓库 PR #5 已打开，Actions run 46909592287 仍处于 queued，作为可选的独立 Arb 复核；主要连续认证已由 ChatGPT Linux 中的 Boost.Interval 完成，见 robin_elasticity_compact_cover_output.txt。
- [58 点弹性比值检查的本地精确复现](robin_theorem_wedge_ratio_spotcheck_output.txt)：在 ChatGPT Linux / Python 3.13.5 / mpmath 1.3.0 / 60 位区间精度下重新运行，两个输入源码的 Git Blob SHA-1 与仓库完全一致；58 个点参数区间均满足 \(2.9<e_\theta<3.2\)，范围仍为 \([2.9435319116,3.0954563328]\)。本次运行时间 16.19 s，输入、输出 SHA-256 已更新至 robin_two_sided_elasticity_diagnostics_provenance.json。这是可复现的点参数检查，连续 Arb 覆盖仍待执行。
- [双侧弹性常数与光学尾部包络的精确有理数检查](verify_two_sided_elasticity_constants_output.txt)：用 Fraction 精确验证 \(p=29/10,q=16/5\) 的引理余量 \(6/19\)，并在 \(q_2<0.022,q_3<0.013,s=t/\beta\le1/16\) 条件下得到 \(94987/32000\le e\le48000/15739\)，即 \(2.96834375\le e\le3.0497491\)。这验证了尾部常数传播；后续完整传递修正证书已将全部反射项和分母纳入，并通过 \(q_2,q_3\) 验收。
- [Robin 条件年龄单次穿越的双侧弹性判据](ROBIN_TWO_SIDED_ELASTICITY_ONE_CROSSING_LEMMA.md)：证明若 \(p\le e_\theta(s)\le q<2(p-1)\) 对 \(0<s\le t\) 成立，则 \(-B_{\theta,t}(x)/A_\theta(x)^2\ge[2-q/(p-1)]\,[1-(x/t)^{p-1}]>0\)，从而 \(\Xi_{\theta,t}'<0\) 且 \(H_{\theta,t}\) 恰有一次正到负穿越。固定选择 \(p=2.9,q=3.2\)，余量 \(6/19\)。60 位 mpmath.iv 的 40 个比值点盒给出 \(2.9435319\le e\le3.0954564\)；50 位的 42 个直接 \(B\) 点盒全部为负，最大上端点低于 \(-939.39\)。第四阶诊断同时显示原 \(e_\theta'>0\) 条件在目标桥梁内有 12/15 个负盒，因此不再采用。新 Arb 驱动 certify_elasticity_ratio_bounds.py 已归档，后续已完成完整光学尾部与紧区间 Boost.Interval 连续覆盖，双侧弹性条件和目标时间窗内 H 的单次穿越均已建立。
- [主定理有限时间桥梁的弹性认证域校正](ROBIN_ELASTICITY_FOURTH_MOMENT_REDUCTION.md)：当前主定理缺口为 \(0.0231\le t\le0.025\)，而 \(e_\theta'(x)\) 充分条件只需覆盖 \(0<x\le0.025\)。相应紧区间应为 \(\theta\in[0,1]\)、\(u\ge d_\theta/(2\sqrt{0.025})\)、\(u\le4\)，再与独立光学尾部拼接。已将第四阶 Arb 驱动和输入改为该楔形域。此前 \(u\simeq0.8\) 的负 \(D\) 盒及 \(t=0.14\) 的 \(H\) 符号见证均在该目标时间窗之外，不否定桥梁条件。楔形域已由 Boost.Interval 连续区间覆盖完成；详见 robin_elasticity_compact_cover_output.txt。
- [端点曲率差的区间 spot checks](robin_endpoint_curvature_comparison_output.txt)：使用 60 位 mpmath.iv 和原 CDF power-zero 四阶矩引擎，复用 \(1.3\times10^{-10}\) 原始矩误差半径，在 \(t=0.02,0.05,0.10,0.14\) 得到 \(\Delta(t)=h_X'-h_T'=A_T-A_X\) 的下界分别为 \(8876.3322920,454.9453602,26.12498787,35.24234026\)，四个点均严格为正。该结果说明 \(H_{\theta,t}\) 的 \(+,-,+\) 符号本身不能决定加权谱积分符号；下一步直接比较 \(\Pi_Z(t-x)\) 对正负瓣的权重。此为点盒诊断，不是全时间证明。源码、输入、输出和 provenance 已归档。
- [第四阶缩放累积量公式纠正与单次穿越反例](ROBIN_ELASTICITY_FOURTH_MOMENT_REDUCTION.md)：CDF power-zero 轮廓给出的是缩放累积量 \(\widehat\kappa_j=t^j(\log F)^{(j)}\)，正确弹性导数为 \(e'=[\widehat\kappa_3^2-\widehat\kappa_2\widehat\kappa_4-\widehat\kappa_2\widehat\kappa_3]/(t\widehat\kappa_2^2)\)。原驱动公式已修正。60 位 mpmath.iv 盒认证在 \(\theta\in[0.999999,1]\)、\(u\in[0.799999,0.800001]\) 得到 \(D<0\)，排除全局 \(\mathcal K_\theta>0\)。另在 \(\theta=1,t=0.14\) 对 \(H_{\theta,t}\) 得到 \(x=0.02,0.04,0.12\) 的 \(+,-,+\) 符号，排除无时间限制的全局单次穿越。原论文单峰性目标仍未判定；下一步回到 \(\int_0^t\Pi_Z(t-x)H_{\theta,t}(x)dx\) 的加权正负瓣比较，而非继续证明全局递增弹性。源码、输入、原生输出与 provenance 见 robin_elasticity_scaled_cumulant_counterexample.*。
- [第四阶缩放累积量公式纠正与单次穿越反例](ROBIN_ELASTICITY_FOURTH_MOMENT_REDUCTION.md)：CDF power-zero 轮廓给出的是缩放累积量 \(\widehat\kappa_j=t^j(\log F)^{(j)}\)，正确弹性导数为 \(e'=[\widehat\kappa_3^2-\widehat\kappa_2\widehat\kappa_4-\widehat\kappa_2\widehat\kappa_3]/(t\widehat\kappa_2^2)\)。原驱动公式已修正。60 位 mpmath.iv 盒认证在 \(\theta\in[0.999999,1]\)、\(u\in[0.799999,0.800001]\) 得到 \(D<0\)，排除全局 \(\mathcal K_\theta>0\)。另在 \(\theta=1,t=0.14\) 对 \(H_{\theta,t}\) 得到 \(x=0.02,0.04,0.12\) 的 \(+,-,+\) 符号，排除无时间限制的全局单次穿越。原论文单峰性目标仍未判定；下一步回到 \(\int_0^t\Pi_Z(t-x)H_{\theta,t}(x)dx\) 的加权正负瓣比较，而非继续证明全局递增弹性。源码、输入、原生输出与 provenance 见 robin_elasticity_scaled_cumulant_counterexample.*。
- [Robin 四阶矩 Arb 紧区间驱动](certify_elasticity_fourth_moment.py)：已修正为与 `certify_first_edge_continuation.py` 完全一致的 CDF power-zero 归一化，使用 \(P_{0,4}=12u^4-45u^2+105/16\)、\(1/32\) 网格，覆盖 \(\theta\in[0,1],u\in[0.65,4]\)。第四阶 CDF 误差预算 \(1.19511\times10^{-10}<1.3\times10^{-10}\)。驱动、冻结输入及 provenance 已更新；当前环境缺少 python-flint，未运行 Arb 参数盒。此前 power-two/density 归一化版本已被此版取代。
- [Robin CDF 四阶 Gaussian 矩检查](robin_elasticity_fourth_moment_check.py)：独立 Fraction 展开确认 \(P_{0,4}(u)=12u^4-45u^2+105/16\)，并以 80 位 Decimal 验证修正后的 alias+tail 预算 \(1.19511\times10^{-10}<1.3\times10^{-10}\)。已在 ChatGPT Linux 执行归档脚本；未执行 Arb 区间积分，也未证明完整 \(\mathcal K_\theta>0\)。源码、输出和 provenance 已归档。
- [Robin CDF 光学主路径四阶导数界](ROBIN_ELASTICITY_OPTICAL_MAINPATH_ANALYTIC_BOUND.md)：从原始 `cdf_factor` 分离非反射有理因子 \(R_\theta(h)=R_X(h)R_Z(h)^\theta\)，通过精确区间 Taylor 系数、Bernstein 参数包络、Cauchy 尾和逆 Laplace 正积分，得到 \(q_2<0.021131,q_3<0.010882,q_4<0.009737\)，主路径相对扰动上界 \(0.805763<1\)。若反射修正满足 \(\delta q_2,\delta q_3,\delta q_4\le0.004\)，总扰动仍小于 \(0.989787<1\)。该结果仅覆盖非反射主路径；\(e_1,e_2,e_3\) 反射项仍需纳入并认证。
- [Robin 递增弹性的四阶矩归约](ROBIN_ELASTICITY_FOURTH_MOMENT_REDUCTION.md)：\(\mathcal K_\theta\) 精确写成 CDF 原始矩 \(J_0,\ldots,J_4\) 的四阶累积量多项式；现采用 CDF power-zero Gaussian 归一化，密度 power-two 多项式不用于该证书。紧区间误差预算已更新；完整 Robin 的 \(\mathcal K_\theta>0\) 尚未证明。
- [Robin 条件年龄单次穿越的递增弹性判据](ROBIN_INCREASING_ELASTICITY_SINGLE_CROSSING_REDUCTION.md)：定义 (e_\theta(t)=-tA_\theta'(t)/A_\theta(t))。严格证明若 (e_\theta) 非减且 (e_\theta(0+)\ge2)，则原加权积分不等式成立，从而 (H_{\theta,t}) 恰有一次正到负穿越。Robin 光学主项可精确计算：(e_{\theta,0}'=4\beta_\theta/(4\beta_\theta-t)^2)，(\mathcal K_{\theta,0}=\beta_\theta t^{-6}>0)。完整传递因子的偏差由 (ell_\theta=\log(F_\theta/F_{\theta,0})) 的二至四阶导数控制；独立四阶矩驱动已经建立，但 Arb 参数盒尚未运行；短时完整余项和中间时间正性仍待认证。晚时首极点给出 (e_\theta'(t)\to\eta_2>0)。因此剩余模型问题仍是 (\mathcal K_\theta>0) 的中间时间及完整光学余项认证，尚未关闭。
- [Robin 首谱边缘辅助量的全插值唯一穿越证书](ROBIN_FIRST_EDGE_CONTINUATION_CERTIFICATE.md)：对固定 κ=4 三层基准，向外区间证明 R_{ρ₂,θ}″ 对每个 θ∈[0,1] 在 t>0 恰有一个简单向上零点，且该零点随 θ 严格右移；端点括区为 (0.010687,0.010689) 与 (0.017690,0.017692)。短时、4 个中间区间及 t≥0.14 首留数尾部均有认证。此结果只完成首谱边缘辅助量，不等同于连续谱积分变号或最终 Green–Stein 正性。
- [首谱边缘五矩投影的向外区间完成版](ROBIN_FIRST_EDGE_CONTINUATION_CERTIFICATE.md)：沿用冻结八次多项式和 ε=0.0015，以完整传递因子及根区间作 outward Arb 积分；首边缘整体投影裕量落在 [891.21838013,1753.53792207]，严格为正。400/800 模结果仍保留为历史点诊断，不作为认证输入。
- [首谱边缘左端光学积分的单调性证书](ROBIN_FIRST_EDGE_LEFT_ENDPOINT_MONOTONICITY_CERTIFICATE.md)：复用光学展开的 outward derivative bounds，严格证明 \((f_XC_X)'=f_X(q_XC_X-q_X'')>0\) 于 \(0<t\le0.0015\)。采用 \(|\ell'|<8.6\)、\(|\ell''|<3200\)、\(|\ell'''|<5.6\times10^7\)，将全区间正性化为单端点多项式检查；70 位区间算术得到 \(t_0^5(q_XC_X-q_X'')>7.79009246\times10^{-4}\)。因此左端 \(I_L\) 可由 \(\epsilon f_X(\epsilon)C_X(\epsilon)f_Z(t-\epsilon)/f_T(t)\) 控制；右端可用 \(f_X(t-\epsilon)C_X(t-\epsilon)F_Z(\epsilon)/f_T(t)\) 控制。结构性单调性已通过，端点数值因子仍待向外区间传播。
- [首谱边缘五矩投影的精确双谱矩公式](ROBIN_FIRST_EDGE_EXACT_SPECTRAL_MOMENT_REDUCTION.md)：利用 \(f_Xf_Z=\sum_{i,j}B_iA_j e^{-\eta_i u-\rho_j(t-u)}\) 及 \(q_Xf_X=f_X'\)，将 \(m_0,m_P,m_{P^2},m_q,m_{qP}\) 精确化为有限双谱和与指数矩 \(J_n(\beta,L)=\int_0^Lx^ne^{-\beta x}dx\)。按 \(\eta_i\gtreqless\rho_j\) 选择左右端点因子，避免大指数中间量。100 模、60 位 mpmath 有限和得到 \(V_P=33215.61053652183117\)，与独立 32 点 Gauss--Legendre 结果相差 \(6.43\times10^{-7}\)。这是有限谱恒等式复核，谱尾与根区间仍待认证。
- [首谱边缘投影方案的端点更新（历史点诊断）](ROBIN_FIRST_EDGE_POLYNOMIAL_VARIANCE_PROJECTION.md)：将紧致区间切点改为 ε=0.0015，复用原冻结多项式。400 模点诊断裕量约 1229.63，800 模约 1304.33。这些有限模点值已被完整传递因子 outward Arb 证书取代，仅保留作独立收敛参考。

- [首谱边缘条件 score 方差的多项式投影下界](ROBIN_FIRST_EDGE_POLYNOMIAL_VARIANCE_PROJECTION.md)：将独立副本方差恒等式限制到紧致区间 J，再对固定八次多项式 P(u) 使用 Cauchy--Schwarz，得到精确五矩下界。早期 N=100,200,400,800 结果是有限谱点诊断；当前完整传递因子向外区间证书及正裕量见 [全插值首边缘证书](ROBIN_FIRST_EDGE_CONTINUATION_CERTIFICATE.md)。
- [对齐时刻完整 score covariance 的严格负号证书](ROBIN_ALIGNED_SCORE_COVARIANCE_NEGATIVE_CERTIFICATE.md)：对固定 κ=4 基准，利用 A_X=f_X′−ψ_X(a)F_X≥0、B_Z=f_Z′−ℓ_Z(z_*)f_Z≥0 将协方差化为四个非负未归一化矩的行列式 N=I_0I_{φχ}−I_φI_χ。采用 152 个 X 根、150 个 Z 右半根、区间留数与 Gaussian 谱尾；对内点 300 个区间作 outward interval enclosure，另控制两个光学端点。校正负分子除法的分母上界后，得到 N<−18463.9160、0<I_0<0.278681331，故 ψ_T′(t_*)<−237743.17<0。独立 90 位 Gauss–Legendre 积分收敛至约 −245050.57315。这关闭的是固定对齐时刻协方差符号，不推出全时间单峰性。
- [状态纠正：\(\mathcal D\) 全局严格凸性已完成，不再是待办](ROBIN_D_GLOBAL_CONVEXITY_CERTIFICATE.md)：此前较早索引中“紧内部区间尚待认证”的条目已被后续完整证书 supersede。当前固定 \(\kappa=4\) 基准已有 \(\mathcal D''(r)>0\) 对全部 \(0<r<z_*\)，且唯一正根 \(r_D\) 已区间隔离；配套修正报告同时隔离唯一非零侧偏根 \(r_m\)。后续不再重复研究 \(\mathcal D\) 的唯一性，转向 aligned-score covariance 的完整定量符号。
- [侧偏曲率差函数的光学端点严格凸性](ROBIN_ALIGNED_SCORE_SIGN_DISTANCE_DECOMPOSITION.md)：二次微分得 \(\mathcal D''=C_Z''(z_*-r)-C_Z''(z_*+r)+h_X'''(a-r)-h_X'''(a+r)\)。Robin 光学渐近给出 \(\mathcal D''\sim6\delta^2/(z_*-r)^5>0\)，故末端区间严格凸，\(\mathcal D'\) 至多有一个零点。全局唯一性现缩减为一个紧内部区间上的 \(\mathcal D'\) 变号控制；该紧区间尚未认证。
- [对齐 score 侧偏函数的端点变号定理](ROBIN_ALIGNED_SCORE_SIGN_DISTANCE_DECOMPOSITION.md)：定义 \(\mathcal D(r)=C_Z(z_*-r)-C_Z(z_*+r)-\int_{a-r}^{a+r}h_X''\)。复用已有 outward interval 证书，得到 \(\mathcal D'(0)=-2[C_Z'(z_*)+h_X''(a)]\in[-2.839738486,-2.839738485]\times10^6<0\)；Robin 光学端点给出 \(\mathcal D\sim\delta^2/[2(z_*-r)^3]\)、\(\mathcal D'\sim3\delta^2/[2(z_*-r)^4]\)，故至少存在一个内部零点且末端严格递增。唯一性仍待证明。该结论属于 aligned-score 侧偏问题，不与曲率 Green 协方差混同。
- [局部不对称系数的适用范围校正](ROBIN_CURVATURE_TANGENCY_NO_PAIR_CREATION_CRITERION.md)：确认已有 \(\psi_X'''(a_\psi)C_Z''(z_*)\) 区间证书属于对齐 score 协方差 \(\operatorname{Cov}(\psi_X,\ell_Z)\)，并不自动认证曲率 Green 协方差中的 \(C_X''(a_C)C_Z''(z_\theta)\)。两种对齐点与观测量严格区分；曲率局部不对称系数仍需独立谱区间认证。
- [对齐 score 协方差与曲率 Green 协方差的区分校正](ROBIN_CURVATURE_TANGENCY_NO_PAIR_CREATION_CRITERION.md)：明确已有 \(\psi_X'''(a_\psi)C_Z''(z_*)<0\) 区间证书属于 \(\psi_T'(t_{al})=\operatorname{Cov}(\psi_X,\ell_Z)\) 的 score 协方差问题；它与 \(C_\theta(t)=\operatorname{Cov}(S_X,S_Z)\) 的曲率 Green 协方差不同，两个对齐点不能混同，也不能把前者局部负奇部结论直接移植到曲率切触证明。
- [对齐时刻的精确径向协方差分解](ROBIN_CURVATURE_TANGENCY_NO_PAIR_CREATION_CRITERION.md)：按后验变量到对齐极值点的距离 \(R=|U-a|\) 作条件分解，得到总协方差 = 条件均值的径向协方差 + 条件内奇部修正。复用已有全谱区间证书，确认奇部修正在原点附近严格为负，其系数/36 位于 \([-3.2400150881,-3.2400150880]\times10^{18}\)。径向正协方差与负奇部修正的全区间定量比较仍待完成。
- [对齐曲率不对称系数的谱累积量表达式](ROBIN_CURVATURE_TANGENCY_NO_PAIR_CREATION_CRITERION.md)：对指数谱展开 \(f=\sum A_je^{-\lambda_jt}\)，定义归一化有符号谱累积量，得到 \(q' =\kappa_2\)、\(q''=-\kappa_3\)、\(q'''=\kappa_4\)。在向下曲率零点，局部不对称系数精确为 \(\alpha=C''/(-C')=\kappa_4/\kappa_3\)。因此对齐处的局部面积符号只需比较 X 与 Z 的四阶/三阶有符号谱累积量比；无限谱尾区间认证尚未完成。
- [对齐极值点的曲率不对称性判据](ROBIN_CURVATURE_TANGENCY_NO_PAIR_CREATION_CRITERION.md)：推得对称小跨区间面积比 \(\mathcal R_X-1=\frac{2C_X''}{3(-C_X')}s+O(s^2)\)、\(\mathcal R_Z-1=-\frac{2C_Z''}{3(-C_Z')}s+O(s^2)\)。因此若两个曲率零点处的二阶导数同号，则局部跨区间协方差贡献为负。定义组合不对称函数 \(D_\theta=\log(X_-/X_+)+\log(Z_-/Z_+)\)，其初始斜率为两个归一化曲率二阶导数之和。全区间累计面积序仍待证明。
- [对齐极值点的局部斜率比与跨区间精确比较](ROBIN_CURVATURE_TANGENCY_NO_PAIR_CREATION_CRITERION.md)：在 \(t=a_X+z_\theta\) 处得到局部系数比 \((-C_X'(a_X))/(-C_{Z_\theta}'(z_\theta))\)，并将跨越共同极值点的两个累计增量精确写成左右曲率面积差。跨区间协方差贡献非正的充要条件为 \((\mathcal R_X(L,R)-1)(\mathcal R_Z(L,R)-1)\le0\)。局部斜率比尚不足以推出全区间累计比序，故对齐协方差符号仍未解决。
- [两个累计曲率极值点的精确对齐定律](ROBIN_CURVATURE_TANGENCY_NO_PAIR_CREATION_CRITERION.md)：由两个源曲率的单次变号，得到 \(\arg\max S_X=a_X\)、\(\arg\min S_Z=t-z_\theta\)，相对位移精确为 \(t-z_\theta-a_X\)，对齐时间为 \(t=a_X+z_\theta\)。独立副本协方差中，完全位于两个极值点同侧的区间贡献非正，位于分离极值点之间的区间贡献为正；跨越极值点的区间仍需定量估计。
- [两个 Green 势的累计曲率协方差表示](ROBIN_CURVATURE_TANGENCY_NO_PAIR_CREATION_CRITERION.md)：进一步得到 \(C_\theta(t)=\operatorname{Cov}_{p_{t,\theta}}(S_X(U),S_Z(U))\)，其中两个 \(S\) 分别是基础曲率与反向插值曲率的原函数。并校正端点导数方向：\(G'\) 为 \(+-\) 或 \(+-+\)，\(H'\) 为 \(+-\) 或 \(-+-\)；相应 \(G\) 至多正到负变号，\(H\) 至多负到正变号。两个累计曲率极值位置的相对关系仍待定量控制。
- [Green 势的累计曲率公式与单次变号](ROBIN_CURVATURE_TANGENCY_NO_PAIR_CREATION_CRITERION.md)：积分边值方程得到 \(H'(u)=p(u)[E_pS(U)-S(u)]\)，其中 \(S(u)=\int_0^uC_{Z_\theta}(t-v)dv\)。当 \(t\le z_\theta\)，证明 \(H>0\)；当 \(t>z_\theta\) 且分量曲率单次变号时，\(S\) 为 U 形，\(H'\) 至多两次变号，而 \(H\) 至多一次由负到正变号。这给出比抽象 TP2 更具体的 ODE 结构。两个 Green 势变号区间的相对位置仍待比较。
- [切触问题的 Green 算子与 Dirichlet 能量表示](ROBIN_CURVATURE_TANGENCY_NO_PAIR_CREATION_CRITERION.md)：由后验协方差核得到 \(C_\theta(t)=\iint C_X(u)K_{t,\theta}(u,v)C_{Z_\theta}(t-v)dudv\)。Green 势满足 \(-(H'/p)'=C_{Z_\theta}(t-u)\)，并可写为两个 Green 势的交叉 Dirichlet 能量 \(\int G'H'/p\)。两个自能量严格正，但交叉能量及其二阶时间导数的符号仍需利用源曲率的单次变号结构控制。
- [切触横截系数的后验混合累积量表示及相关文献边界](ROBIN_CURVATURE_TANGENCY_NO_PAIR_CREATION_CRITERION.md)：得到 \(q'''=\operatorname{Cov}(A,B_{tt})+3\kappa(A,B,B_t)+\kappa(A,B,B,B)\)，并与 \(f''''/f-q^4\) 对应。文献核查发现 Eom–Park (2026) 对另一类 Robin 半空间响应证明 bell-shape，依赖 HCM/GGC 结构；该定理不适用于当前 Robin 谱重叠阶梯测度。当前缺口仍是后验混合累积量的定量符号估计。
- [切触横截系数的后验混合累积量表示](ROBIN_CURVATURE_TANGENCY_NO_PAIR_CREATION_CRITERION.md)：在后验测度 \(\pi\propto f_X(u)f_{Z_\theta}(t-u)\) 下，令 \(A=q_X(U),B=q_{Z_\theta}(t-U)\)，得到 \(q'=\operatorname{Cov}(A,B)\)、\(q''=\operatorname{Cov}(A,B_t)+\kappa(A,B,B)\)、\(q'''=\operatorname{Cov}(A,B_{tt})+3\kappa(A,B,B_t)+\kappa(A,B,B,B)\)。切触条件直接令前两式为零，第三式就是横截系数。它与 \(f''''/f-q^4\) 完全等价，适合保留后验相关性；目前未得到其正下界。
- [切触横截系数的密度导数表达式](ROBIN_CURVATURE_TANGENCY_NO_PAIR_CREATION_CRITERION.md)：在 \(q'=q''=0\) 的切触点，严格有 \(q'''=f''''/f-q^4=Q''/f^2\)，其中 \(Q=ff''-(f')^2\)。因此可直接用密度四阶导数和正的密度下界认证横截系数，避免对 \(\log f\) 作四次区间微分；尚未定位实际切触盒，故目前没有横截数值下界。
- [切触谱核的导数层级、锚定低频界与高阶接触](ROBIN_CURVATURE_TANGENCY_NO_PAIR_CREATION_CRITERION.md)：证明所有矩核 \(J_k(u)=\int x^kh(x)e^{-ux}dx\) 均单次正到负变号，故 \(J\) 在正区间严格递减；低频正谱贡献可用锚点 \(J(\rho_2)e^{a\rho_2}\Pi_Z(a)\) 改进。另以 Taylor 余项和 Lambert-W 给出截断点闭式，并推广到高阶切触：首个非零接触阶 \(2m\) 对应负谱尾 \(U^{-(2m+1/2)}\)。统一横截性和具体切触点验收仍待完成。
- [切触谱核导数层级与锚定低频上界](ROBIN_CURVATURE_TANGENCY_NO_PAIR_CREATION_CRITERION.md)：对 \(J_k(u)=\int x^kh(x)e^{-ux}dx\) 证明每阶均恰有一次正到负变号，因此 \(J\) 在正区间严格递减。低频正谱贡献可用任意锚点 \(\lambda\in[\rho_2,u_*)\) 改进为 \(J(\lambda)e^{a\lambda}\Pi_Z(a)\)，特别是 \(\lambda=\rho_2\) 的一阶谱锚定。另给出 Taylor 半径和 Lambert-W 截断点的闭式选择；充分条件尚未对具体切触点验收。
- [切触点谱响应的 Weyl 化标量判据](ROBIN_CURVATURE_TANGENCY_NO_PAIR_CREATION_CRITERION.md)：再用全谱计数上界将低频正贡献中的 \(\Pi_Z(\ell)\) 消去，得到纯标量充分条件 (22.2)，只依赖 \(s_0,t_*,f,F,q(t_*),q'''(t_*)\) 和固定 Weyl 常数。该条件尚未代入基准数据认证。
- [切触点谱响应的定量正负贡献界](ROBIN_CURVATURE_TANGENCY_NO_PAIR_CREATION_CRITERION.md)：若历史函数负支撑在 \(x<a\)、正支撑在 \(x>a\)，则 \(J'(u)<-aJ(u)\) 在 \(J\ge0\) 时成立，故低频正贡献不超过 \(J(0)\Pi_Z(a)\)。利用切触点的三阶消失，建立 \(J(u)\le-c_0c_3/(2u^4)\) 的高频负尾，得到充分条件 (21.2) 保证 \(I(t_*)<0\)。该条件尚未代入基准数据验收。
- [切触点 score 响应的逐模分解](ROBIN_CURVATURE_TANGENCY_NO_PAIR_CREATION_CRITERION.md)：将 \(I(t_*)\) 精确写成 \(f(t_*)^{-1}\sum_j\int_0^{t_*}h(x)[e^{-\rho_jx}-e^{-\sigma_jx}]x^{-1}dx\)。每个 Robin 模态核均为正，但与单变号历史函数的卷积符号仍不固定。由此明确低频正谱带、穿越谱带和高频负谱带的精确平衡；尚未证明总和非正。
- [切触点参数 score 响应的谱频率表示](ROBIN_CURVATURE_TANGENCY_NO_PAIR_CREATION_CRITERION.md)：得到 \(I(t_*)=\partial_\theta q_\theta(t_*)=f_\theta(t_*)^{-1}\int m(u)J(u)du\)。非退化切触满足 \(q'=q''=0,q'''>0\)，故高频尾改善为 \(J(u)=-f(t_*)q'''(t_*)u^{-4}+O(u^{-5})\)。在首次额外零点对几何且 \(J(0)>0\) 时，\(J\) 对谱频率恰有一次正到负变号。总谱区间和的符号仍需低频正贡献与高频负尾的定量比较。
- [切触点端点历史质量的参数导数解释](ROBIN_CURVATURE_TANGENCY_NO_PAIR_CREATION_CRITERION.md)：发现 \(I(t_*)=\partial_\theta q_\theta(t_*)\) 精确成立。因此简单排除条件中的 \(I(t_*)\le0\) 等价于候选切触点处 score 随插值参数不增；原来的历史积分符号问题可改研究参数 score 导数的单次变号加权均值。
- [切触点历史函数的单次变号结构](ROBIN_CURVATURE_TANGENCY_NO_PAIR_CREATION_CRITERION.md)：在首次额外零点对的切触几何下（此前曲率先正后负），score 只有一个极小点，方程 \(q(s_0)=q(t_*)\) 有唯一解，因此 \(A(x)\) 恰好由负变正，\(I'(x)=W(x)A(x)\) 也只变号一次，\(I\) 先降后升、至多有一个零点。最终排除零点对产生缩减为两个区间的方差贡献平衡 (8.2)，其符号仍待证明。
- [曲率切触与零点对产生判据](ROBIN_CURVATURE_TANGENCY_NO_PAIR_CREATION_CRITERION.md)：在任意曲率零点得到精确式 \(\partial_\theta C(t_*)=I(t_*)[q(t_*)+M_\Pi(t_*)]+\int_0^{t_*}I(r)V_\Pi(r)dr\)。非退化局部极大切触 \(C=C'=0,C''<0\) 时，\(I(r)=\delta C''(t_*)r^{5/2}/(30\sqrt\pi)+O(r^3)\)，故局部方差补偿被积函数为负。排除零点对产生需要全历史积分 (5.1) 为负；早期正曲率历史可能改变符号，故目前尚无全局排除定理。
- [Robin 稳定极限零点运动的完整加权收敛](ROBIN_STABLE_ZERO_MOTION_SECTORIAL_AND_LEFT_ENDPOINT_CERTIFICATE.md)：由精确传递矩阵得到缩放 Laplace 展开 \(\log\hat g_\theta(s)=-\delta\sqrt s+O(\theta)+O(\theta^2|s|^{-1/2})+O(\theta e^{-c\sqrt{|s|}/\theta})\)，进而获得统一 Fourier 衰减和缩放密度全局 \(C^k\) 收敛。左端用 \(Cy^{-1/2}\) 支配；右光学端用 \(g(q)(\bar q(q)-\bar q(\bar z))=g'(q)-\bar q(\bar z)g(q)\) 的抵消及 \(g,g'\) 一致收敛关闭。由此得到 \(\theta^5\partial_\theta C_\theta(z_\theta)\to27/\delta^4>0\)，故完整 Robin 插值族在充分小的正 \(\theta\) 上局部零点分支满足 \(z_\theta'>0\)。全参数唯一变号和延拓至 \(\theta=1\) 仍待完成。
- [稳定极限到 Robin 零点运动的加权收敛桥梁](ROBIN_STABLE_ZERO_MOTION_WEIGHTED_CONVERGENCE.md)：精确缩放得到 \(\theta^5\partial_\theta C_\theta(z_\theta)=\int\mathcal K_\theta\)，稳定极限积分为 \(27/\delta^4\)。给出两端支配函数：左端 \(Cy^{-1/2}\)，右光学端 \(C\tau^{-3/2}(1+\tau^{-2})^2e^{-c/\tau}\)。若相应统一 Weyl 下界和四阶光学导数包络成立，即可推出小 \(\theta\) 下 \(z_\theta'>0\)；这些统一包络尚待证明。
- [稳定光学极限的精确曲率零点运动分解](ROBIN_STABLE_LIMIT_EXACT_ZERO_MOTION_DECOMPOSITION.md)：在 \(1/2\)-稳定模型中精确算得 \(I(z)=\delta\sqrt3 z^{-3/2}/2\)、\(V_\Pi(r)=3/(2r^2)\)、方差补偿 \(135/(8\theta^5\delta^4)\)、端点项 \(81/(8\theta^5\delta^4)\)，故 \(\partial_\theta C(z)=27/(\theta^5\delta^4)>0\)，并重现 \(z_\theta'=2\theta\delta^2/3\)。端点项与方差补偿比例为 \(3:5\)。这是稳定极限模型的精确结果；推广到完整 Robin 模型仍需证明加权收敛。
- [历史权重的 renewal 条件均值表示](ROBIN_INTERPOLATION_RENEWAL_RATIO_ZERO_MOTION.md)：得到精确式 \(I(r)=\frac z\theta E_{\mathsf P_{z,\theta}}[\mathcal D_z(S)\mathbf1_{S\ge z-r}]\)，其中 \(\mathcal D_z(s)=[q_\theta(s)-q_\theta(z)]/(z-s)\) 是平均曲率。特别地 \(I(z)=\frac z\theta E\mathcal D_z(S)\)。若另能证明曲率在切换点前递减，则可用已知条件方差恒等式给出 \(I(z)\) 上界；该额外单调性目前未假设。
- [曲率零点历史权重的有限时间下界](ROBIN_INTERPOLATION_CURVATURE_HISTORY_WEIGHT_FINITE_TIME_BOUND.md)：利用 score 单调性、首个 Robin 谱带和 \(I'(r)>0\)，得到 \(I(r)\ge\frac r2(\sigma_2-\rho_2)[q_\theta(z-r/2)-q_\theta(z)]e^{-r(\sigma_2+[q_\theta(z-r)]_+)}\)。再以 \(I(r)\ge I(r_0)\) 将方差补偿积分下界化为 \(I(r_0)\int_{r_0}^zV_{\Pi,lower}\)。最后的零点运动比较仍需 \(I(z)\) 上界和 score 区间包络。
- [Robin Lévy 谱方差的定量下界](ROBIN_INTERPOLATION_CURVATURE_VARIANCE_LOWER_BOUND.md)：利用两个分离谱带得到 \(V_\Pi(r)\ge d_{gap}^2w_1(r)w_2(r)/\Pi_Z(r)^2\)，并从右半 Robin Prüfer 相位格推出显式计数包络 \(m(u)\le\sqrt u/(2\pi)+1/2+\sqrt c/(2\pi)\)。另有小时间渐近 \(V_\Pi(r)=3/(2r^2)+O(r^{-3/2})\)，与 \(I(r)\sim-\delta_\ell C_\theta'(z_\theta)r^{3/2}/(6\sqrt\pi)\) 匹配，故补偿被积函数为正的 \(r^{-1/2}\) 型且可积。有限时间积分比较仍待完成。
- [曲率零点运动的方差补偿恒等式](ROBIN_INTERPOLATION_CURVATURE_ZERO_MOTION_SCORE_COMPARISON.md)：进一步把 \(\partial_\theta C_\theta(z)\) 精确写为 \(I(z)[q_\theta(z)+M_\Pi(z)]+\int_0^z I(r)\operatorname{Var}_{\nu_r}(U)dr\)。第二项严格为正，因此不必强求端点 score gap 单独为正；下一步只需定量控制该方差补偿项。
- [曲率切换点的 renewal 条件方差恒等式](ROBIN_INTERPOLATION_RENEWAL_RATIO_ZERO_MOTION.md)：再微分 \(t f_\theta=\theta\Lambda_Z*f_\theta\)，得到 \(\mathrm{Var}_{\mathsf P}(q_\theta(S))=q_\theta'(t)-E[q_\theta'(S)]-t^{-2}\)。在 \(t=z_\theta\) 处即 \(E[C_\theta(S)]=\mathrm{Var}(q_\theta(S))+z_\theta^{-2}>z_\theta^{-2}\)。零点运动目标进一步写为 \(E[q_\theta(S)]+M_\Lambda(z_\theta)>0\)，其中 \(M_\Lambda\ge\rho_2\)。
- [Robin 插值密度的 renewal-convolution 恒等式](ROBIN_INTERPOLATION_RENEWAL_RATIO_ZERO_MOTION.md)：由 \(-\widehat f_\theta'=\theta\phi_Z'\widehat f_\theta\) 得到 \(t f_\theta=\theta(\Lambda_Z*f_\theta)\)，并推出 \(q_\theta+1/t=E_{\mathsf P}q_\theta(S)\)。曲率切换点处 \((\log(f_\theta/\Pi_Z))''=-\operatorname{Var}_{\nu_z}(U)<0\)。正确谱约定为 \(\Pi_Z(x)=\int e^{-ux}m(u)du\)，\(\Lambda_Z=x\Pi_Z\)；\(\phi_Z\) 属于 complete Bernstein/Bondesson 类，不作 GGC 假设。零点运动目标为 \(E_{\mathsf P}q_\theta(S)-1/z_\theta+M_\Pi(z_\theta)>0\)。
- [插值曲率的非局域演化方程](ROBIN_INTERPOLATION_CURVATURE_NONLOCAL_EVOLUTION.md)：严格推出 \(\partial_\theta C_\theta(t)=\int_0^t\frac{f_\theta(t-x)}{f_\theta(t)}\Pi_Z(x)[C_\theta(t-x)-C_\theta(t)-(q_\theta(t-x)-q_\theta(t))^2]dx\)。谱约定为 \(\Pi_Z(x)=\int e^{-ux}m(u)du\)，故 \(\phi_Z\) 属于 complete Bernstein/Bondesson 类；一般不称为 Thorin–Bernstein/GGC。
- [插值曲率的小参数稳定极限](ROBIN_INTERPOLATION_CURVATURE_SMALL_THETA_STABLE_SCALING.md)：由 \(\phi_Z(s)\sim(2/11)\sqrt{s}\) 得到 \(Z_\theta/\theta^2\Rightarrow S_{1/2}\)，并导出 \(\theta^4C_\theta(\theta^2\tau)\to((2/11)^2-3\tau)/(2\tau^3)\)。因此局部曲率零点满足 \(z_\theta^{loc}=(4/363)\theta^2+o(\theta^2)\)，且固定正时间的曲率趋于负的谱率方差。该结果给出小参数区的唯一局部零点分支，尚未排除中尺度额外零点；Fourier 导数收敛和中尺度衔接是明确待证项。
- [条件 Green 因子的单时间归约](ROBIN_CONDITIONAL_GREEN_FACTOR_SINGLE_TIME_REDUCTION.md)：新增尾谱渐近证明：若 \(C_\theta\) 恰有一次负到正变号，则 \(q_{Z_\theta}\) 在极小点后严格递增并从下方趋于 \(-\rho_2\)，故 \(q_{Z_\theta}(t)<-\rho_2\)。同时认证 \(q_X(t_c)>-46> -\rho_2\)。因此原固定时间 score gap 已由 \(C_\theta\) 唯一变号条件推出，无需证明插值参数单调性。剩余只需统一证明 \(C_\theta\) 单变号及最终面积不等式。
- [插值参数导数的 Lévy 生成元恒等式](ROBIN_CONDITIONAL_GREEN_FACTOR_SINGLE_TIME_REDUCTION.md)：用端点补偿形式得到 \(\partial_\theta q_{Z_\theta}(t)=f_\theta(t)^{-1}\int_0^t f_\theta(s)\frac{q_{Z_\theta}(s)-q_{Z_\theta}(t)}{t-s}\Lambda_Z(t-s)ds\)，其中 \(\Lambda_Z=x\Pi_Z\) 且被积函数在端点可积。它把单时间上确界问题转化为平均曲率积分 (8.4)；未使用会发散的未补偿协方差拆分。
- [条件 Green 因子的单时间归约](ROBIN_CONDITIONAL_GREEN_FACTOR_SINGLE_TIME_REDUCTION.md)：若 \(t\le z_\theta\)，单调性直接给出 \(q_\theta(t)>q_{Z_\theta}(t)\)；若 \(z_\theta<t\le t_c\)，只需证明受限固定时间比较 \(q_X(t_c)>\sup_{\theta:z_\theta<t_c}q_{Z_\theta}(t_c)\)。满足该比较与 \(C_\theta\) 唯一变号即可推出整个条件 Green 因子严格为正，剩余 Stein 积分只需一次面积比较。
- [条件 Green 因子的严格正性判据](ROBIN_CONDITIONAL_GREEN_FACTOR_POSITIVITY_CRITERION.md)：由 \(H'=p(\mu-R)\) 和 \(R'=C_\theta(t-u)\) 得到：若 \(C_\theta\) 恰有一次负到正变号，且端点 score gap \(q_{Z_\theta}(t)<q_\theta(t)\)，则 \(H>0\) 于整个开区间。更简单的充分条件是 \(q_X(t)>q_{Z_\theta}(t)\)。这将剩余任务缩减为全 \(\theta\) 的曲率单变号、端点 score 排序，以及唯一 \(D\) 零点两侧的面积比较；没有将旧的 \(F_Xf_Z\) 条件测度结果误用于当前 \(f_Xf_{Z_\theta}\) 测度。
- [Green 因子与 D 因子的零点排序判据](ROBIN_INTERMEDIATE_TIME_SCORE_COVARIANCE_STEIN_REDUCTION.md)：在唯一 \(D\) 零点 \(u_D\) 处，精确有 \(H(u_D)=-P(U\le u_D)(E[R\mid U\le u_D]-\mu)\)。因此两零点排序化为同一条件测度下的一个下尾均值判据；最终只需认证零点间的有符号面积差。
- [条件 Stein 积分的 D 因子唯一零点定理](ROBIN_INTERMEDIATE_TIME_SCORE_COVARIANCE_STEIN_REDUCTION.md)：第四阶光学余项与三阶 Hankel 区间证书现已证明 \(P_X>0\) 于 \((0,0.0231]\)，从而对每个 \(\theta\) 和 \(t\le t_c\)，\(D_{t,\theta}\) 恰有一个负到正零点。剩余工作集中于 \(H_{t,\theta}\) 的零点及 \(\int HD\) 正面积比较。
- [Robin 光学端点四阶反射余项证书](ROBIN_SCORE_THIRD_CUMULANT_SHORT_TIME_ANALYTIC.md)：将 Bromwich \(J_4\) 包络延伸到第四时间导数，得到 \(P_X>0\) 于 \((0,0.0015]\)；精确矩积分、商导数恒等式及常数检查见 [source](robin_score_optical_fourth_order_constants.py)、[input](robin_score_optical_fourth_order_constants_input.json)、[output](robin_score_optical_fourth_order_constants_output.txt) 和 [provenance](ROBIN_SCORE_THIRD_CUMULANT_SHORT_TIME_ANALYTIC_PROVENANCE.json)。
- [Robin score 的三阶 Hankel 行列式区间证书](robin_score_hankel3_certificate_output.txt)：复用 82 个根区间、79 个留数和 Gaussian 无限谱尾，对 \(\mathcal H_3=ff''f''''-f(f''')^2-(f')^2f''''+2f'f''f'''-(f'')^3\) 作 2161 个共同中心 Taylor 区间认证，得到全区间最大上界 \(-5.1479903080\times10^{13}<0\)，因此 \(P_X>0\) 于 \([0.0015,0.0231]\)。源代码、输入、原生输出及 provenance 均已归档。
- [Robin score 曲率的二阶 Laguerre 归约](ROBIN_SCORE_CURVATURE_LAGUERRE_SECOND_LEVEL_REDUCTION.md)：将 \((q_X''/(-2q_X'))'>q_X'\) 精确化为 \((\log(f_X'^2-f_Xf_X''))''<0\)，等价于 \(\mathcal H_3<0\) 或 \(P_X=q_X''^2-q_X'q_X'''-2q_X'^3>0\)。现已证明 \(P_X>0\) 于完整区间 \((0,0.0231]\)：光学短时四阶反射余项解析界 + 2161 个共同中心 Taylor 区间的 Hankel 证书。结合唯一 score 最小点，得到对所有 \(\theta\) 且 \(t\le t_c\) 的 \(D_{t,\theta}\) 唯一负到正零点定理。下一步只剩 Green 因子零点及正负面积比较。
- [Robin 插值族条件协方差与 Stein 核归约](ROBIN_INTERMEDIATE_TIME_SCORE_COVARIANCE_STEIN_REDUCTION.md)：将条件三统计量精确合并为一个协方差，再经 Hoeffding–Green 核化为 \(q_\theta''=\int HD\)。现在 \(D\) 已证明在 \(t\le t_c\) 时恰有一个负到正零点；剩余任务是定位 \(H\) 的零点并认证 \(\int HD>0\)。
- [Robin 插值族中间时间的条件累积量归约](ROBIN_INTERMEDIATE_TIME_CONDITIONAL_CUMULANT_REDUCTION.md)：在基准 score 满足 \(q_X'<0,q_X''>0\) 的区间，独立副本恒等式给出 \(\operatorname{Cov}_{\pi^0}(q_X,q_X')\le0\)，因此该项对 \(q_\theta''\) 的下界是不利的。剩余任务是联合控制负协方差、条件三阶累积量与 \(\mathbb E q_X''\)，而不是忽略协方差。
# 三层 Fick 扩散：后续研究归档


## Latest mathematical status — 2026-11-30

- [\(\mathcal D\) 全区间严格凸性与唯一非零根](ROBIN_D_GLOBAL_CONVEXITY_CERTIFICATE.md)：固定 \(\kappa=4\) 基准上，\(\mathcal D'(0)<0\)、\(\mathcal D''(r)>0\) 对 \(0<r<z_*\)，且 \(\mathcal D(r)\to+\infty\)；唯一根括定为 \(r_D\in(0.00544947856263531526201977653670049939194086619,0.00544947856263531526202655280027853379465341277)\)。
- [对齐时刻左右分支偏置的唯一反转定理](ROBIN_SIGN_BIAS_UNIQUE_REVERSAL_THEOREM.md)：由 \(L''=-\mathcal D\) 推出 \(L\) 唯一内部极大值、唯一非零根 \(r_m\)，并得到 \(m>0\) 于 \((0,r_m)\)、\(m<0\) 于 \((r_m,z_*)\)。其唯一非零根已由向外区间二分括定为 \(r_m\in(0.0102512769475528722366852729663833088125102221965789794921875,\,0.01025127694755287223703221766157867023139260709285736083984375)\)，是对齐时刻协方差的结构性输入。
- [对齐时刻 odd covariance 修正的局部严格负性](ROBIN_ALIGNED_ODD_COVARIANCE_LOCAL_SIGN.md)：用完整根/留数区间证明 \(\psi_X'''(a)<0\)、\(C_Z''(z_*)>0\)，从而 \((1-m^2)\phi_o\chi_o<0\) 在原点邻域严格成立；四个导数恒等式通过 SymPy 精确验证。说明对齐协方差的正性不能由简单正关联推出。
- [首谱边缘向上穿越的 score-floor gap 判据](ROBIN_FIRST_EDGE_SCORE_FLOOR_GAP_CRITERION.md)：将零点处的导数符号精确化为 \(\mathcal N_\theta=(\rho_2+h_\theta)(A_\theta-C_\theta)+(\rho_2-h_\theta)r_\theta^2\)，并利用 \(\ell_\theta> -\rho_2\) 得到统一充分条件 \(A_\theta-C_\theta>(h_\theta^2-\rho_2^2)_+\)。这是一个有效但偏保守的充分条件；现已由更精确的协方差阈值替代为首选证明目标。
- [首谱边缘的精确协方差阈值与非对称 Brascamp--Lieb 路线](ROBIN_FIRST_EDGE_COVARIANCE_THRESHOLD.md)：利用两个条件测度的时间协方差恒等式，将 \(A_\theta-C_\theta\) 化为 \(h_\theta r_\theta+\operatorname{Cov}_{\pi^0}(q_X,L_\theta)\)，再把首谱边缘向上穿越精确化为 \(\operatorname{Cov}_{\pi^0}(q_X,L_\theta)>-\Gamma_\theta\)。同时找到 Carlen--Cordero-Erausquin--Lieb 的一维非对称 Brascamp--Lieb 协方差界作为可复用工具；其应用条件 \(C_X+C_{Z_\theta}>0\) 仍待在零点集合上认证。
- [首谱边缘的条件曲率期望归约](ROBIN_FIRST_EDGE_CURVATURE_EXPECTATION_REDUCTION.md)：将向上穿越条件精确化为 \(C_\theta<\Gamma_{\rho_2,\theta}\)，并证明 \(C_\theta=\mathbb E_{\pi^0}C_X-\operatorname{Var}_{\pi^0}(q_X)\)。式中丢弃方差的充分条件过强；\(\theta=1\) 的 400 模诊断显示 \(I_X\approx4.78\times10^4>\Gamma\approx1.61\times10^4\)，实际 crossing 仍有正裕量。应保留方差并证明 \(\operatorname{Var}_{\pi^0}(q_X)>I_X-\Gamma\)。另已证明 \(\theta=1\) 时该全局凸性条件在 \(t>t_c+z_*\) 必然失败。
- [首谱边缘的方差保留归约与 \(\theta=1\) 分箱诊断](ROBIN_FIRST_EDGE_VARIANCE_PRESERVING_REDUCTION.md)：利用 \(C_\theta=\mathbb E C_X-\operatorname{Var}(q_X)\)，建立单调 score 下的分箱方差下界 \(\sum_{i<j}p_ip_j[q_X(x_i)-q_X(x_{j-1})]^2\)。400 模探索在 \(\theta=1\) 得到 edge 根约 \(0.0176534\)，方差下界约 \(32947.20\)，超过紧致曲率期望所需的 \(31658.41\)；差额约 \(1288.78\)；初步端点尾包络合计约 \(0.00118\)，扣除后诊断裕量约 \(1288.35\)。100、200、400、800 模下诊断裕量依次为约 844.65、1140.98、1288.35、1361.83，呈稳定正值趋势。此为探索诊断，谱尾、根、区间积分、分箱概率和单调性端点包络尚待向外区间认证。
- [T 低阶谱留数的无限乘积尾界](ROBIN_T_RESIDUE_INFINITE_PRODUCT_TAIL_BOUND.md)：利用右半谱根单元 \((2j-1)\pi<k_{R,j}<2j\pi\)，证明固定低模遗漏乘积满足 \(1<P_{i,N}\le\exp\{\eta_i/[2\pi^2(2N-1)a_{i,N}]\}\)。在 \(N=800\) 时，首个 T 留数的遗漏乘积因子上界为 \(1.00118651\)。这给出了有限乘积到无限乘积的解析误差控制；高模密度尾仍需单独处理。
- [首谱边缘的直接 X–Z 卷积认证路线](ROBIN_FIRST_EDGE_VARIANCE_PRESERVING_REDUCTION.md)：将 \(f_T,f_T',f_T'',F_T\) 及首谱边缘指数分子全部写成只依赖 \(X,Z\) 原始谱的卷积积分，避免主认证依赖 T 的无限乘积留数与高模 T 密度尾。根隔离、曲率期望和分箱方差可以共享同一套向外区间积分网格。
- [首谱边缘直接卷积恒等式与端点条件](ROBIN_FIRST_EDGE_DIRECT_CONVOLUTION_IDENTITIES.md)：精确核对 \(f_T^{(k)}=f_X^{(k)}*f_Z\;(k=0,1,2)\) 的 Leibniz 边界项、\(K_\rho\) 的单模表达式及 \(R_\rho''\) 的 ODE。发现 \(K_\rho\) 的短时谱尾存在抵消，原点附近应使用已归档的 reflection/image 展开，不能对谱项作粗糙绝对值求和。
- [首谱边缘线性复杂度方差下界与统一区间方案](ROBIN_FIRST_EDGE_LINEAR_TIME_VARIANCE_INTERVAL_SCHEME.md)：将 \(n\) 箱两两方差下界改写为后缀矩的一次反向扫描，得到 \(O(n)\) 计算；明确区间质量、score 间隙、端点曲率积分及最终裕量的向外舍入验收方式，并给出 \(Q'=R'''\) 的 interval-Newton 导数公式。
- [首谱边缘 interval-Newton 导数的修正验证](robin_first_edge_interval_newton_derivative_provenance.json)：实际运行 SymPy 后修正了初版检查器中 \(R''\) 展开时重复计入 \(AR\) 的错误；重新验证得到 \(Q'=h''(1-R)+2AR'-(\rho+h)Q\)，且 \(h''=f''/F-3ff'/F^2+2f^3/F^3\)。因此根隔离只需 \(f_T,f_T',f_T'',F_T\)，无需三阶卷积导数。
- [\(\mathcal D''\) 端点/桥接复核与 \(r_m\) 区间隔离](ROBIN_D_ENDPOINT_RECHECK_AND_RM_INTERVAL_CERTIFICATE.md)：逐盒复核 290 个光学端点盒，最小同盒裕量 \(2.8276021393\times10^{12}\)；修正 \(h_X^{(5)}\) Taylor 余项公式并用 SymPy 验证后，11 个桥接盒最小下界 \(2.3917494538\times10^{13}\)。同时得到唯一分支偏置零点的宽度 \(3.47\times10^{-22}\) 区间。
- **原论文主线的下一项数学任务：** Brascamp–Lieb 合并证书已经给出 \(\Delta(t)=h_X'(t)-h_T'(t)>0\) 于 \(0<t\le z_*\)，统一晚时谱展开另已证明充分晚时间正性。现在只推进剩余有限时间区间 \(t>z_*\)：优先证明插值族的 \(\mathfrak S_\theta=3(A_\theta')^2-2A_\theta A_\theta''>0\)（从而得到 \(H_{\theta,t}\) 单次正到负穿越），并控制首谱边缘 \(R_{\rho_2,\theta}''\) 的上穿；随后用谱边缘矩比较关闭完整 \(\Delta(t)>0\)。\(\theta=1\) 的 400–800 模边缘根只作探索参考，不作为证明输入。
- **证明归档复现边界：** Brascamp–Lieb 最终合并输出与 provenance 已保存，合并算术可独立复核；但 provenance 所列 \(\alpha_X\) 和最终 merge 源码 blob 当前无法从研究分支/记录的 Git blob SHA 取回。因此这些结果的数学区间输出仍可引用，完整上游源码复跑需补回原始文件后再宣称完全可复现。
- **范围区分：** 上述 \(\mathcal D(r)\) 是对齐时刻的分支偏置曲率竞争函数；它不是原论文的时间变量比值 \(r(t)\)。唯一根定理本身尚不推出 \(r(t)\) 的全时间单峰性。
- Brascamp--Lieb 路线的归档合并结果给出 \(\Delta(t)>0\) 于 \(0<t\le z_*\)，其最终裕量为 \(1.0369359057\)；该复核依赖归档的 \(\alpha_X,\gamma_Z\) 上游包络输出，原始 \(\alpha_X\) 源码仍需补齐以完成独立复现。\(t>z_*\) 的全时间比较仍开放。


[基础模型与复跑说明](INDEX.md)

## 后续归档：首谱逆序、零点与方法限制

- [慢模消失的普遍必要性和局部构造](LATE_CROSSING_THEOREM.md)
- [半谱排序与可严格排除的参数区](GLOBAL_SIGN_REDUCTION.md)；[带符号延迟](SIGNED_LOW_MODES.md)；[单逆序降维](ONE_INVERSION_REDUCTION.md)；[凸谱比较](CONVEX_DELAY_BRIDGE.md)
- [恰有一个逆序时恰好三次反超的实例](ONE_MODE_THREE_REVERSALS.md)
- [首模逆序的卷积障碍](FIRST_INVERSION_OBSTRUCTIONS.md)；[任意晚的实际反超对](FIRST_INVERSION_LATE_PAIR.md)；[有限时间双零点](FIRST_INVERSION_FINITE_FOLD.md)
- [全时间正性判据](FIRST_INVERSION_RESIDUAL_BAND.md)；[负谷的凸包络](FIRST_INVERSION_VALLEY_ENVELOPE.md)
- [带权零点局部计数](FIRST_INVERSION_WEIGHTED_COUNT.md)；[改变几何后的复核](FIRST_INVERSION_WEIGHTED_GEOMETRY.md)；[带权函数相切检验](FIRST_INVERSION_WEIGHTED_TANGENCY.md)
- [带权导数两个任意晚零点](FIRST_INVERSION_WEIGHTED_LATE_PAIR.md)；[双消失点的区间正性](FIRST_INVERSION_WEIGHTED_CRITICAL_POSITIVE.md)
- [全正核路线与谱符号法的局限](FIRST_INVERSION_VARIATION_DIMINISHING.md)
- [物理输入 J 的任意晚双零点](FIRST_INVERSION_PHYSICAL_INPUT_LATE_PAIR.md)：辅助函数变号不等于实际反超。
- [晚时 J 零点对不能叠加早期过零](FIRST_INVERSION_PHYSICAL_INPUT_NO_STACKING.md)：规则、非均匀临界极限的解析结果。
- [单个晚时 J 零点与静态打平面](FIRST_INVERSION_SINGLE_LATE_ZERO.md)：严格逆序时的唯一晚时上穿率，以及双消失邻域真实捕获差的全时间正性。
- [静态打平面的实 Laplace 变换](FIRST_INVERSION_STATIC_TIE_LAPLACE.md)：变换恰有一个简单零点；显式反例说明这一性质不能反推出时间域零点上限。
- [静态打平面的时间域单零点判据](FIRST_INVERSION_STATIC_TIE_TIME.md)：消去逆序极点后的公共核严格对数凹，给出仅用正常半谱的风险率判据；临界邻域严格只有一个简单零点。
- [均匀右半区的风险率晚时界](FIRST_INVERSION_STATIC_TIE_UNIFORM_RIGHT.md)：Robin 特征函数精确消去高频积，给风险率阈值以上的显式截止；中间窗仍未关闭。
- [固定打平基准的全时间单零点证书](FIRST_INVERSION_STATIC_TIE_MIDDLE_CERTIFICATE.md)：严格认证中间窗和两个端点段，给该基准唯一风险率上穿与唯一简单 J 零点。
- [静态打平面的剥离输入单零点](FIRST_INVERSION_STATIC_TIE_STRIPPED_INPUT.md)：方差张量化与右谱级数控制去掉共同高阶等待后的单下穿；未证明传到完整 J。
- [静态打平首逆序的全时间单零点定理](FIRST_INVERSION_STATIC_TIE_COMPLETE.md)：逐段恢复高阶指数等待，封闭打平子域及有严格光学间隙的左壁最终落后侧；不覆盖整个模型。
- [同一几何的真实反超对照](FIRST_INVERSION_STATIC_TIE_GROUND_CONTRAST.md)：κ=4 与 8 的 J 都只有一个零点，但累计差分别反超一次和零次。
- [固定几何的 Robin 反超临界值](FIRST_INVERSION_STATIC_TIE_ROBIN_TRANSITION.md)：整个 κ∈[1,10] 的时域复核与实际反超从一次变零次的唯一临界 κ。
- [左壁最终占优侧的局部折叠幂律](FIRST_INVERSION_POSITIVE_STATIC_FOLD_LAW.md)：分类静态打平附近的真实反超，并证明已认证临界几何有唯一折叠曲线。
- [左壁最终占优时的第二负谷门槛](FIRST_INVERSION_POSITIVE_TIME_GATES.md)：解析限制第二次向下入口，并明确单谷形状在通用卷积下不保真。
- [半谱与全谱接合：连续参数区的两次上限](FIRST_INVERSION_POSITIVE_SPECTRAL_BRIDGE.md)：在固定几何的 κ∈[1.5,5.35] 排除第二负谷，并给其它几何的可检验判据。
- [Z_c 密度的对数曲率与谱留数障碍](ZC_DENSITY_CURVATURE.md)：证明特定谱交错下晚时密度严格对数凸，确定条件势曲率补偿目标。
- [条件势点态凸性条件的谱参数障碍](CURVATURE_COMPENSATION_OBSTRUCTION.md)：构造首模逆序 Robin 参数族，证明全域点态曲率补偿条件失效；不否定最终反超次数上限。
- [首模逆序导数比值的精确卷积归约](FIRST_INVERSION_RATIO_SHAPE_REDUCTION.md)：将 (G_R'/G_L') 化为正延迟卷积与公共对数凹核的组合；单峰传递引理已证，Robin 比值对数凹性仍待证明。

- [Robin 条件方差的精确交叉曲率核恒等式](ROBIN_CONDITIONAL_CROSS_CURVATURE_KERNEL_IDENTITY.md)：通过 Hoeffding 协方差表示证明 Δ(t)=∬K_t(u,v)A(u)C(t-v)dudv−A(t)，并由核归一化恒等式显示 A×A 曲率部分与条件方差精确抵消；最终符号比较仍待证明。
- [Robin 负 Schwarzian 统一形状引理](ROBIN_NEGATIVE_SCHWARZIAN_UNIFIED_SHAPE_LEMMA.md)：证明单一条件 3(A′)²−2AA″>0 同时推出 Hθ,t 的严格单穿越和所有 R″_{u,θ} 的唯一负到正零点；该条件在光学短时与首极点晚时渐近下均严格成立，中间时间证明仍待完成。首谱边缘判据只在其唯一零点之后适用。
- [Robin 插值族 score 的条件累积量输运](ROBIN_SCORE_COORDINATE_NEGATIVE_SCHWARZIAN_AND_EDGE_TEST.md)：新增 qθ′=Eπ⁰qX′+Varπ⁰(qX)、qθ′′=Eπ⁰qX′′+3Covπ⁰(qX,qX′)+κ₃(qX)，以及 Aθ=Eπ⁻AX−Varπ⁻(hX) 的精确恒等式，将插值族 Schwarzian 条件转化为原模型 score 的条件矩与累积量比较。
- [Robin Schwarzian 与首谱边缘的统一 score 坐标](ROBIN_SCORE_COORDINATE_NEGATIVE_SCHWARZIAN_AND_EDGE_TEST.md)：精确得到 Sθ/hθ²=r²q²+4hrq′+3(q′)²+2rq′′，以及首谱边缘零点导数分解 Nᵤ/h=(u+h)q′+r[2hu+(h−u)q]；给出保留平方项的点态充分条件，将两条路线统一为同一组 score 变量。中间时间符号仍待证明。
- [Robin 首谱边缘的 score 因式分解](ROBIN_FIRST_EDGE_SCORE_FACTOR_REDUCTION.md)：得到零点导数精确分解 (u+h)ψ′+2Ah(u+ℓ)，将 hθ 对数凸性替换为更弱的 score-gap 补偿条件；并证明 ℓθ 是 ℓX 在 X+Zθ=t 条件下的平均，因此 ℓX>−ρ₂ 可传递到全插值族。ψθ′ 的条件均值/协方差项仍待控制。
- [Robin 首谱边缘曲率的唯一穿越判据](ROBIN_FIRST_EDGE_CURVATURE_UNIQUE_CROSSING.md)：推导 R''_{u,θ} 的短时负号、晚时正号及零点处精确导数；原对数凸条件已有更弱的 score 因式分解替代，详见 ROBIN_FIRST_EDGE_SCORE_FACTOR_REDUCTION.md；全插值族的 score-gap 条件仍待证明。
- [Robin 谱边缘矩判据与统一晚时正性](ROBIN_SPECTRAL_EDGE_MOMENT_TEST_AND_UNIFORM_LATE_TIME_PROOF.md)：将 H 的指数矩精确等于 −e^{ut}R''_{u,θ}/u；在 H 单穿越时，只需检查首谱边缘 R''_{ρ₂,θ}≥0 即可控制整个连续谱积分；并用 η₂<ρ₂ 的谱隙证明 R''_{u,θ}>0 对所有 u≥ρ₂、θ∈[0,1] 在充分晚时一致成立，精确重现首极点系数 η₂B_X(M−1)。中间时间单穿越及首边缘凸性仍待证明。
- [Robin 条件年龄与 Lévy 尾核符号归约](ROBIN_CONDITIONAL_AGE_LEVY_TAIL_SIGN_REDUCTION.md)：把连续谱积分化为 Jθ(t)=E[Π̄_Z(Dθ,t)]，得到 Jθ''=Fθ^{-1}∫Π̄_Z(t−x)Sθ,t(x)dx=−∫Π_Z(t−x)Hθ,t(x)dx；给出 H 的显式反向风险率表达、单穿越判据及 Π_Z(t−x) 的指数对数斜率下界。严格符号仍待完成。
- [Robin Green 算子与条件谱因子插值](ROBIN_GREEN_OPERATOR_AND_SPECTRAL_FACTOR_INTERPOLATION.md)：第 1–2 节给出精确 Green 算子与条件方差恒等式；第 3–5、9–12 节的零膨胀指数表示、激活概率插值和正 Lévy 计数表示均以额外全指标排序 R_i≤L_i 为条件，该排序对当前 benchmark 尚未证明。Weyl 主项 9/121 是该条件谱计数路线内的渐近结果，不属于主论文已接受证书。
- [条件方差的加權控制与首次通过时间文献边界](WEIGHTED_CONDITIONAL_VARIANCE_AND_FIRST_PASSAGE_LITERATURE.md)：区分 Keilson/Assaf 的单一首次通过密度结论，建立 Stein-kernel 条件方差判据，并得到近打平晚时的谱渐近方差裕量。
- [条件 CDF 差的概率解释与峰值位置两端渐近](CONDITIONAL_CDF_GAP_PEAK_ASYMPTOTICS.md)：将单峰权重解释为两个条件分布的 CDF 差，得到峰值位置的光学小时间极限与指数倾斜晚时间极限，并证明目标方差不等式在两端时间区间成立。
- [Robin 延迟谱乘积的 Lévy 表示与 bell-shaped 判据：静态打平基准的反例](ROBIN_DELAY_LEVY_BELLSHAPE_REDUCTION.md)：建立完全单调 Lévy 表示，并用 k=12 的区间谱证书证明当前静态打平基准不满足 Kwaśnicki–Simon 条件；因此 f_Z 不是 bell-shaped，原先相邻谱间距有限化论证撤回。
- [第 12 级 bell-shape 反例的区间证书](robin_bellshape_level12_obstruction.py)：认证 sqrt(L21)>sqrt(R33) 与 sqrt(L22)<sqrt(R34)，并保存精确输入、原生输出和 provenance。
- [Q30 中间时间单穿越区间证书](robin_q30_interval_certificate.py)：在 κ=4 静态等阻力基准上，以 70 位区间算术证明 Q30 在 [0.010,0.012] 严格递增；用 Gaussian C1 尾界证明无限谱 QZ 在同一窗口也严格递增，并将唯一零点括在 (0.01102,0.01103)。
- [Q30 区间证书 provenance](robin_q30_interval_certificate_provenance.json)
- [Robin 曲率的高阶谱项聚合控制](ROBIN_CURVATURE_AGGREGATE_SPECTRAL_TAIL.md)：对当前均匀右半基准证明留数 O(j) 增长界，导出双谱曲率级数的显式 Gaussian C1 尾界，并以高频传递矩阵解释小时间的集体抵消。
- [聚合谱尾推导 provenance](ROBIN_CURVATURE_AGGREGATE_SPECTRAL_TAIL_PROVENANCE.json)
- [Robin 延迟密度 score 唯一极小点：双谱留数与变差障碍](ROBIN_SCORE_CURVATURE_SINGLE_MINIMUM.md)：将 score 曲率写成两两谱率和的有符号指数级数，证明留数符号在严格光学间隙下无限次改变，并给出单变差 Laplace 判据及其适用障碍。
- [score 曲率推导 provenance](ROBIN_SCORE_CURVATURE_SINGLE_MINIMUM_PROVENANCE.json)
- [Robin 谱更新核与反向风险率导数比较](ROBIN_SPECTRAL_RENEWAL_KERNEL_AND_REVERSE_HAZARD_COMPARISON.md)：将曲率积分化为 h_T'，建立 Robin 更新核的加法分解、score-renewal 历史输运，并给出中间时间的单峰权重曲率竞争判据。
- [更新核推导的 provenance](ROBIN_SPECTRAL_RENEWAL_KERNEL_PROVENANCE.json)
- [中间时间区域的加权 Poincaré 谱算子](MIDDLE_TIME_WEIGHTED_POINCARE_OPERATOR.md)：给出加权 Sturm–Liouville、Muckenhoupt 与 Chen–Wang 上界；进一步得到精确 score-covariance 曲率恒等式，并证明其正权重严格单峰。
- [Brascamp–Lieb 无量纲曲率归约](ROBIN_BRASCAMP_LIEB_DIMENSIONLESS_CURVATURE_MONOTONICITY.md)：给出 α_X、γ_Z 的无量纲调和曲率公式及其单调性判据；Z 侧区间计算草案尚未执行，X 侧 α_X 系数也仍待认证。
- [Brascamp–Lieb 的 Z 侧无量纲曲率区间计算草案](ROBIN_BRASCAMP_LIEB_GAMMA_Z_ENVELOPE_CERTIFICATE.md)：源码与输入已归档，但尚未实际运行；此前写入的数值输出已撤回，不能视为认证结果。
- [Robin 中间时间 Brascamp–Lieb 桥](ROBIN_BRASCAMP_LIEB_MIDDLE_INTERVAL_BRIDGE.md)：把调和曲率比较化为无量纲点态界与主相位条件质量；主相位经精确变量变换得到解析尾界，Z 侧曲率草案尚未运行，X 侧系数与修正因子也仍待认证。
- [中间时间 300 模探索源码](robin_brascamp_lieb_middle_probe.py)、[输入](robin_brascamp_lieb_middle_probe_input.json)、[原生输出](robin_brascamp_lieb_middle_probe_output.txt) 与 [Provenance](robin_brascamp_lieb_middle_probe_provenance.json)：仅作高精度形状探测，不作为区间证明。
- [Brascamp–Lieb 短时条件方差证书](ROBIN_BRASCAMP_LIEB_SHORT_TIME_CERTIFICATE.md)：对 κ=4 静态等阻力基准，在 0<t≤10^-4 证明 h_X'(t)-h_T'(t)>0.017/t^3；以精确三层传递矩阵、可微反射余项、条件分布集中和 Brascamp–Lieb 方差界得到显式裕量。
- 配套认证文件：robin_brascamp_lieb_short_time_certificate.py、robin_brascamp_lieb_short_time_certificate_input.json、robin_brascamp_lieb_short_time_certificate_output.txt、robin_brascamp_lieb_short_time_certificate_provenance.json。

- [Robin 曲率外侧时间区间认证](ROBIN_CURVATURE_SIGN_EXTENSION.md)：以 N=50、70 位区间算术证明 κ=4 基准在 [0.0015,0.010] 严格负曲率，并以首对谱项证明 t≥0.012 严格正曲率；与已有 Q30 中间窗口证书连接后，唯一未关闭区间为 (0,0.0015)。
- [Q50 外侧区间证书源码](robin_q50_taylor_box_300.py)、[精确输入](robin_q50_taylor_box_300_input.json)、[原生输出](robin_q50_taylor_box_300_output.txt) 与 [Provenance](robin_q50_taylor_box_300_provenance.json)。

- [Robin 曲率全时间唯一零点定理（静态打平、kappa=4）](ROBIN_CURVATURE_GLOBAL_UNIQUE_ZERO_KAPPA4.md)：组合短时反射路径解析界、Q50 负曲率区间、Q30 中间单穿越证书和晚时首对谱项支配，证明 Q_Z 在全时间轴恰好一次由负变正；不推广到其它参数。
- [全时间唯一零点定理 Provenance](ROBIN_CURVATURE_GLOBAL_UNIQUE_ZERO_KAPPA4_PROVENANCE.json)
- [Robin 曲率短时间反射路径证书](ROBIN_SHORT_TIME_REFLECTION_CERTIFICATE.md)：在 0<t<=0.0015 以精确双曲传递矩阵和可微 Bromwich 余项证明严格负曲率。
- [短时反射路径认证源码](robin_short_time_reflection_certificate.py)、[精确输入](robin_short_time_reflection_certificate_input.json)、[原生输出](robin_short_time_reflection_certificate_output.txt) 与 [Provenance](robin_short_time_reflection_certificate_provenance.json)。
- [Q30 短时负曲率桥](robin_q30_negative_short_bridge.py)：在 [0.0015,0.004] 以 R2–R70 根括区、有限遗漏对项及 Gaussian 谱尾作独立重叠验证；源码、输入、原生输出和 Provenance 同目录归档。
- [Q50 外侧区间证书](ROBIN_CURVATURE_SIGN_EXTENSION.md)：在 [0.0015,0.010] 证明严格负性，并在 t>=0.012 证明首对谱项严格支配。

- [Robin 反向风险率导数比较：精确一维加权积分归约](ROBIN_REVERSE_HAZARD_DERIVATIVE_REDUCTION.md)：将 h_X'-h_T' 精确改写为单调条件权重下的积分，并得到等价单积分表示；同时证明全局 psi_X 单调充分条件被短时渐近排除。
- [反向风险率导数归约 Provenance](ROBIN_REVERSE_HAZARD_DERIVATIVE_REDUCTION_PROVENANCE.json)

- [Robin (X_c) 密度导数比值 (psi_X=f_X'/F_X) 的精确留数归约与唯一极小点探索](ROBIN_PSI_X_SINGLE_MINIMUM_EXPLORATION.md)：从全区间/右半区精确特征函数导出 (B_i) 留数公式，得到 (psi_X') 的数值候选零点 (0.0144307180068ldots)；当前仅为高精度探索，尚未完成区间唯一性证明。
- [精确留数探索源码](robin_psi_x_exact_residue_exploration.py)、[输入](robin_psi_x_exact_residue_input.json)、[原生输出摘要](robin_psi_x_exact_residue_output.txt) 与 [Provenance](robin_psi_x_exact_residue_provenance.json)。

- [(psi_X') 晚时间单次穿越区间证书](ROBIN_PSI_X_LATE_SINGLE_CROSSING_CERTIFICATE.md)：70 位区间算术证明 (N_X<0) 于 [0.010,0.0144]、(N_X'>0) 于 [0.0144,0.0145]、(N_X>0) 于 [0.0145,0.020]；首两模支配进一步证明 (N_X>0) 于 (t\ge0.020)。因此 (psi_X') 在 [0.010,(infty)) 恰好一次由负变正；(0,0.010) 仍待短时余项接合。
- [区间证书源码](robin_psi_x_late_single_crossing_certificate.py)、[精确输入](robin_psi_x_late_single_crossing_certificate_input.json)、[原生输出](robin_psi_x_late_single_crossing_certificate_output.txt) 与 [Provenance](robin_psi_x_late_single_crossing_certificate_provenance.json)。

- [Robin \\(X_c\\) 中间时间区间严格负性证书](ROBIN_PSI_X_MIDDLE_INTERVAL_CERTIFICATE.md)：80 位区间算术、82 个全谱根的区间 Sturm 节点计数、精确留数与解析无限谱尾，证明 \\(N_X(t)<-0.01122\\) 于 \\(0.0015\\le t\\le0.010\\)；与晚时证书连接后，\\(\\psi_X'\\) 在 \\( [0.0015,\\infty)\\) 上恰好一次变号。
- [中间时间区间证书源码](robin_psi_x_middle_interval_certificate.py)、[精确输入](robin_psi_x_middle_interval_certificate_input.json)、[原生输出](robin_psi_x_middle_interval_certificate_output.txt) 与 [Provenance](robin_psi_x_middle_interval_certificate_provenance.json)。

- [Robin 反向风险率凸性证明路线](ROBIN_REVERSE_HAZARD_CONVEXITY_ROUTE.md)：保留 score-shape 对 h_X'' 的归约，并修正条件方差恒等式；h_X''≥0 本身不关闭 Δ，真正验收条件是 Brascamp–Lieb 调和曲率裕量。原 GGC 分类已更正：当前谱计数函数存在下降间隙，不使用 GGC 闭包。
- [凸反向风险率路线 Provenance](ROBIN_REVERSE_HAZARD_CONVEXITY_ROUTE_PROVENANCE.json)

- [Robin 反向风险率的 score-convexity 引理](ROBIN_SCORE_CONVEXITY_LEMMA.md)：证明若 (q=(log f_X)') 在 (q'<0) 的区域保持凸，则 (h_X=f_X/F_X) 凸；若 (q'\ge0,q\le0)，则凸性直接成立。把 (h_X''\ge0) 归约为密度 score 的单谷形状条件。
- [Score-convexity 引理 Provenance](ROBIN_SCORE_CONVEXITY_LEMMA_PROVENANCE.json)

- [Robin score-shape 探索](robin_score_shape_output.txt)：100 模、60 位精度定位 (q=(\log f_X)') 的模式、唯一候选极小点及 (q'') 变号位置；结果支持 (q) 先递减凸、再在负值区间递增。仅为探索结果，不是区间证明。
- [score-shape 源码](robin_score_shape_exploration.py)、[输入](robin_score_shape_input.json) 与 [Provenance](robin_score_shape_provenance.json)。

附录脚本和原始运行输出在本目录。部分脚本为浮点筛查，不能作为全域证明。后续归档完整性可用 SHA-256 校验：
    
    sha256sum -c FOLLOWUP_SHA256SUMS

**首模逆序子域以及整个三层模型的全时间反超上限均仍未证明。**

- [Robin 反向风险率形状泛函的重新比较](ROBIN_SHAPE_FUNCTIONAL_REASSESSMENT.md)：精确区分负 Schwarzian、局部 α_X 单调性和更强的三次根曲率条件；100 模探测表明更强条件在中间时间失效，而 θ=0 的负 Schwarzian与所需局部 α_X 单调性仍有探索性正裕量。附源码、原生输出与 provenance。
- [形状泛函探测源码](robin_shape_functional_probe.py)、[原生输出](robin_shape_functional_output.txt)、[Provenance](robin_shape_functional_provenance.json)。

- [Robin score 的精确三阶谱矩归约](ROBIN_SCORE_THIRD_CUMULANT_SPECTRAL_REDUCTION.md)：将 q_X'' 化为全谱三阶组合 M_3=S_3 S_0^2−3S_1S_2S_0+2S_1^3 的严格负性问题。短时解析证明和 2,161 个 Taylor 区间盒已证明 q_X''>0 于 (0,0.0231]。

- [Robin score 三阶谱矩的短时间解析证书](ROBIN_SCORE_THIRD_CUMULANT_SHORT_TIME_ANALYTIC.md)：利用精确高频传递矩阵分解，将 \(q_X''\) 写成光学主项加三阶对数修正；通过三阶主路径与反射路径导数界证明 \(q_X''>2.65\times10^{10}\) 于 \(0<t\le0.0015\)。
- [Robin score 三阶谱矩的中间时间区间证书](ROBIN_SCORE_QPP_MIDDLE_INTERVAL_CERTIFICATE.md)：50 位向外区间算术、82 个全谱根及 Sturm-Pruefer 节点计数、79 个精确留数和解析无限谱尾；2,161 个八阶 Taylor 盒证明 \(f_X^3q_X''>278.82635598\) 于 \(0.0015\le t\le0.0231\)。源码、输入、原生输出和 provenance 已归档。
- 配套文件：robin_score_qpp_middle_interval_certificate.py、robin_score_qpp_middle_interval_certificate_input.json、robin_score_qpp_middle_interval_certificate_output.txt、robin_score_qpp_middle_interval_certificate_provenance.json。

- [Robin score 导数桥与首谱对支配证书](ROBIN_SCORE_QPRIME_LATE_INTERVAL_CERTIFICATE.md)：50/60 位向外区间算术、102 个全谱根与 Sturm-Pruefer 节点计数，证明 Q2=f_X f_X''-(f_X')^2>35.34649 于 [0.0231,0.025]；首谱对 (2,3) 的全谱绝对支配证明 q_X'>0 于 [0.025,∞)。并认证 q_X(0.0231)<0。源码、输入、原生输出与 Provenance 均已归档。
- 配套文件：robin_score_qprime_late_interval_certificate.py、robin_score_qprime_late_interval_certificate_input.json、robin_score_qprime_late_interval_certificate_output.txt、robin_score_qprime_late_interval_certificate_provenance.json。
- **Score-shape 阶段结论：** 结合短时解析证书、中间时间 Q3 区间证书和本次 Q2 晚时证书，固定 κ=4 基准的 score-shape 引理已关闭，得到 h_X''≥0。Brascamp--Lieb 调和曲率积分仍是路线 A 的剩余验收条件。

- [Robin score 导数桥与首谱对支配证书](ROBIN_SCORE_QPRIME_LATE_INTERVAL_CERTIFICATE.md)：50/60 位向外区间算术、102 个全谱根与 Sturm-Pruefer 节点计数，证明 Q2=f_X f_X''-(f_X')^2>35.34649 于 [0.0231,0.025]；首谱对 (2,3) 的全谱绝对支配证明 q_X'>0 于 [0.025,∞)，并认证 q_X(0.0231)<0。由短时、中间 Q3 和本证书组合，score-shape 阶段关闭，得到 h_X''≥0。
- 配套文件：robin_score_qprime_late_interval_certificate.py、robin_score_qprime_late_interval_certificate_input.json、robin_score_qprime_late_interval_certificate_output.txt、robin_score_qprime_late_interval_certificate_provenance.json。
- [Robin Brascamp--Lieb merge 独立复核](ROBIN_BRASCAMP_LIEB_MERGE_RECHECK.md)：重新核对四个时间 slab 的凸端点归约和条件质量合并，得到 E_pi[H]/A_X>1.0369359057，因而 Δ>0 于 0<t≤z*<0.01103。注意该 checker 验证的是合并算术；alpha_X 与 gamma_Z 上游输出的原始源码目前不在分支树中。
- 配套文件：robin_bl_merge_recheck.py、robin_bl_merge_recheck_input.json、robin_bl_merge_recheck_output.txt、robin_bl_merge_recheck_provenance.json。
- **当前总状态：** 固定 κ=4 基准的 \(h_X''\ge0\) 已证明；Brascamp--Lieb 路线已覆盖 \(0<t\le z_*\)；完整时间轴的剩余核心是 \(t>z_*\) 的插值/首谱边缘证明，并连接已有的均匀晚时正性。

- [Robin Brascamp--Lieb merge 独立复核](ROBIN_BRASCAMP_LIEB_MERGE_RECHECK.md)：用新的 80 位区间 checker 独立复核 \(\alpha_X,\gamma_Z\) 包络和 phase-mass 输出的确定性合并，得到 \(\mathbb E_{\pi_t}[\mathcal H_t(U)]/A_X(t)>1.0369359057\)，从而 \(\Delta(t)>0\) 于 \(0<t\le z_*<0.01103\)。上游 alpha-X 与 gamma-Z 源码当前不在分支树，故本 checker 明确只验收合并算术。
- 配套文件：robin_bl_merge_recheck.py、robin_bl_merge_recheck_input.json、robin_bl_merge_recheck_output.txt、robin_bl_merge_recheck_provenance.json。

- [首谱边缘的反向风险率间隙归约](ROBIN_FIRST_EDGE_REVERSE_HAZARD_GAP_REDUCTION.md)：将首谱上穿分子精确化为 \(N_{u,\theta}=h_\theta[(u-h_\theta)r_\theta^2-(u+h_\theta)r_\theta']\)，并建立插值 gap \(r_\theta\) 的 size-bias 表示与导数恒等式。尚未声称全插值族符号成立。

- [首谱边缘反向风险率间隙归约](ROBIN_FIRST_EDGE_REVERSE_HAZARD_GAP_REDUCTION.md)：得到 \(N_{u,\theta}=h_\theta[(u-h_\theta)r_\theta^2-(u+h_\theta)r_\theta']\)，并用 size-bias 关系精确表达插值 \(r_\theta\) 与 \(r_\theta'\)。下一步是控制 \(h_\theta\ge\rho_2\) 区域的无穿越，以及 \(h_\theta<\rho_2\) 区域的 \(r_\theta'\)。
- 状态校正：Q3 中间时间证书已实际运行；短时 \(q_X''\) 的反射路径三阶导数推导尚缺独立向外区间 checker，故固定基准的全时间 score-shape 定理仍标记为待完成，不能据此宣称路线 A 已完全关闭。

- [首谱边缘反向风险率间隙归约](ROBIN_FIRST_EDGE_REVERSE_HAZARD_GAP_REDUCTION.md)：得到 \(N_{u,\theta}=h_\theta[(u-h_\theta)r_\theta^2-(u+h_\theta)r_\theta']\)，并用 size-bias 关系精确表达插值 \(r_\theta\) 与 \(r_\theta'\)。下一步是控制 \(h_\theta\ge\rho_2\) 区域的无穿越，以及 \(h_\theta<\rho_2\) 区域的 \(r_\theta'\)。
- 状态校正：Q3 中间时间证书已实际运行；短时 \(q_X''\) 的反射路径三阶导数推导尚缺独立向外区间 checker，故固定基准的全时间 score-shape 定理仍标记为待完成，不能据此宣称路线 A 已完全关闭。

- 首谱边缘求导复核：从 \(R'=h-(u+h)R\) 直接求导，确认在 \(R''=0\) 时的分子系数确为 \(2A^2\)；此前一次临时重算将乘积项重复计数，已撤销相应改动。当前首谱边缘判据仍为 \(N=h[(u-h)r^2-(u+h)r']\)。

- [插值 score 导数的 Green 核与 TP2 归约](ROBIN_INTERPOLATION_SCORE_DERIVATIVE_GREEN_KERNEL.md)：将 \(\psi_\theta'\) 精确写为 \(\int\psi_X'(u)W_{t,\theta}(u)\,du\)，其中 \(W\) 是条件 Brownian-bridge Green 核对 \(C_{Z_\theta}\) 的积分变换；证明该核 TP2，故单次负到正变号输入的变号次数不增加。对 \(\theta=1\) 的 Robin 曲率单变号结构可推出 \(W\) 至多一次负到正变号。积分正负仍取决于 \(W\) 与 \(\psi_X'\) 的零点相对位置，尚待定量比较。

- [Green 核 Dirichlet 归约](ROBIN_GREEN_KERNEL_DIRICHLET_REDUCTION.md)：把 \(W\) 写成 \(-w''=C_\theta/p\) 的 Dirichlet 解，得到端点斜率、曲率切换点和基础 score 零点处的精确加权矩判据；另外证明 \(C_\theta>0\) 时 \(\psi_X'<0\) 可直接传递为 \(\psi_\theta'<0\)。中间时间正负面积竞争仍待解决。

- [Green 核零点的 score-cut 协方差恒等式](ROBIN_GREEN_KERNEL_SCORE_CUT_COVARIANCE_IDENTITY.md)：分部积分得到 \(w(P(a))=P(a)(1-P(a))[\mathbb E(\ell_Z(t-U)\mid U>a)-\mathbb E(\ell_Z(t-U)\mid U<a)]\)，并进一步得到 \(\frac d{da}w(P(a))=p(a)[h_T(t)-\ell_Z(t-a)]\)。零点问题化为中心化延迟 score 的累计面积平衡。曲率正区间内 \(w>0\) 可由 score 单调性直接推出；U 形曲率区间的条件均值差仍待定量估计。

- [U 形 score 的早尾占优判据](ROBIN_SCORE_CUT_U_SHAPE_TAIL_DOMINANCE.md)：将 score-cut 协方差拆成右侧正贡献、左侧恢复贡献与早 \(U\) 尾负贡献；并证明对任意固定 cut \(a\)，在 \(a<t\le t_0(a)<a+z_*\) 有 \(w(P_t(a))>0\)。其中 \(t_0(a)\) 是唯一解 \(\ell_Z(t_0)=\ell_Z(t_0-a)\)，唯一性由 \(D_0'(t)=C_Z(t-a)-C_Z(t)>0\) 得到。对 \(a=u_\psi\in(0.0144,0.0145)\) 直接适用；\(t_0\) 的数值括区和之后的早尾占优仍待处理。

- U 形 score 的进一步解析：定义 score 反射映射 \(\mathcal R(s)\)（其有效域为 \(s\in(s_-,z_*)\)，其中 \(\ell_Z(s_-)=-\rho_2\)），满足 \(\ell_Z(\mathcal R(s))=\ell_Z(s)\)。得到 \(v_0(t,a)=t-\mathcal R(t-a)\)、\(\partial_t v_0=1-\mathcal R'(t-a)>1\)，以及 \(t_0'(a)\in(0,1)\)。这精确描述早尾负贡献区间从零开始的生成与扩张；尚未给出 \(L_-\) 与正贡献的最终比较。详见 ROBIN_SCORE_CUT_U_SHAPE_TAIL_DOMINANCE.md §9。

- score 反射映射在曲率极小点附近的展开：\(\mathcal R(z_*-\delta)=z_*+\delta-\ell_Z'''(z_*)[3\ell_Z''(z_*)]^{-1}\delta^2+O(\delta^3)\)，从而 \(v_0(a+z_*-\delta,a)=a-2\delta+O(\delta^2)\)，即不利早尾区间在上端点附近以斜率 2 扩张到长度 \(a\)。导数区间及余项认证尚未执行。详见 ROBIN_SCORE_CUT_U_SHAPE_TAIL_DOMINANCE.md §10。

- [Green score-cut 的晚时间正性与 size-bias CDF 表示](ROBIN_SCORE_CUT_U_SHAPE_TAIL_DOMINANCE.md)：由 \(\partial_aH_t(a)=p_t(a)[h_T(t)-\ell_Z(t-a)]\) 及 \(\ell_Z(s)<-\rho_2<0\)（\(s>z_*\)）证明 \(H_t(a)>0\) 对所有 \(t\ge a+z_*\)；并得到 \(H_t(a)=p_t(a)-h_T(t)[P_t^0(a)-P_t^-(a)]\)，即边界密度减去 size-bias CDF gap。结合早区间 \(a<t\le t_0(a)\) 的既有结果，剩余 cut 零点问题缩至 \(t_0(a)<t<a+z_*\)。

- [基础 score 转折点处 Green 截点的全时间正性定理](ROBIN_GREEN_CUT_POSITIVITY_ALL_TIMES.md)：利用 \(a=u_\psi>z_*\)、端点差 \(D_0(t)=\ell_Z(t)-\ell_Z(t-a)\) 的严格单调性，分 \(a<t\le t_0(a)\)、\(t_0(a)\le t<a+z_*\)、\(t\ge a+z_*\) 三段解析证明 \(W_t(u_\psi)>0\) 对所有 \(t>u_\psi\)。这只定位 Green 变号点，不等同于完整积分 \(\psi_\theta'(t)>0\)。

- [插值 score 协方差恒等式与 Green 截点局部化](ROBIN_INTERPOLATION_SCORE_COVARIANCE_AND_CUT_LOCALIZATION.md)：由分部积分得到 \(\psi_T'=\operatorname{Cov}_{p_t}(\psi_X(U),\ell_Z(t-U))\)，并写成双变量对称积分；将全时间 Green 截点正性推广到任意 \(a>z_*\)，因此 \(W_t(u)>0\) 对所有 \(u>z_*\)。进一步在基础 score 最小点处分块，得到两个时间区间中一侧块协方差严格非负，剩余困难精确归结为 mismatch strip 与两块均值差的竞争。

- [两条 score 曲线极小点的三分区协方差分解](ROBIN_SCORE_COVARIANCE_THREE_REGION_DECOMPOSITION.md)：以 \(a=u_\psi\)、\(b=t-z_*\) 分成共同递减区、错配区、共同递增区，给出精确 pairwise 与三块 total-covariance 分解；并证明条件密度 \(\log p_t\) 在右支 \(u>b\) 严格凹（若 \(A_X\ge0\)）。完整协方差的 cross-block 符号仍需定量控制。

- [协方差导数核的四象限分解](ROBIN_SCORE_COVARIANCE_THREE_REGION_DECOMPOSITION.md)：使用 \(\operatorname{Cov}(r(U),s(U))=\iint r'(u)s'(v)K_t(u,v)\,du\,dv\)，将 \(\psi_T'\) 精确拆成两个正象限与两个负交叉象限；完整证明目标收敛为 \(I_{++}^{(1)}+I_{++}^{(2)}>I_{-+}+I_{+-}\)。可进一步利用 Brownian-bridge 核的 TP2 比较截面比值，但尚无已证明的矩形支配不等式。

- TP2 象限积分比较的精确结果：对四个象限质量 \(P,Q,R,S\)，积分 TP2 行列式得到 \(PQ\ge RS\)。这控制几何平均，但不推出所需的加法比较 \(P+Q>R+S\)；精确剩余条件是式 (10.2) 的象限失衡比值比较。详见 ROBIN_SCORE_COVARIANCE_THREE_REGION_DECOMPOSITION.md §10。下一步需要对 \(P/Q\) 与 \(R/S\) 建立模型特定的比值界。

- [对齐极小点的协方差归约](ROBIN_SCORE_COVARIANCE_ALIGNED_MINIMA_THEOREM.md)：确定两 score 极小点对齐时间 \(t_*=u_\psi+z_*\in(0.02542,0.02553)\)，将 \(\psi_T'(t_*)\) 化为两个共同极小点的非负 U 形 profile 的协方差；同时给出同极小点仍可产生负协方差的显式两点反例，说明必须使用 Robin 条件密度的特殊结构。当前未证明 \(\psi_T'(t_*)\) 的符号。

- [对齐极小点的距离/左右分支分解](ROBIN_ALIGNED_SCORE_SIGN_DISTANCE_DECOMPOSITION.md)：将协方差按 \(R=|U-a|\) 与左右符号 \(S\) 精确分解，得到 Robin 条件分布的 sign-bias \(m(r)=\tanh[\frac12\int_{a-r}^{a+r}(h_X-\ell_Z(t_*-u))du]\)。进一步证明共同双分支区 \(0<r<z_*\) 上两个 even radial profile 严格递增，因此它们的径向协方差严格为正；完整结论剩下左右不对称修正项及单分支尾部的比较。

- [对齐 score 的左右分支偏置非单调性](ROBIN_ALIGNED_SCORE_SIGN_DISTANCE_DECOMPOSITION.md)：用 log-odds \(L(r)=\log[p_*(a+r)/p_*(a-r)]\) 证明 \(L'(0)>0\)，但 \(L(r)\to-\infty\)、\(L'(r)\to-\infty\) 当 \(r\uparrow z_*\)，故 \(m(r)=\tanh(L/2)\) 必有内部极大值并至少一次由正转负；全局 \(m'\ge0\) 路线排除。另纠正径向单支尾方向：\(z_*<r<a\) 只有左支 \(U=a-r\)，该尾部的两个径向 score 均严格递增，故其内部协方差为正。

- [sign-bias 唯一反转的二阶导数判据](ROBIN_ALIGNED_SCORE_SIGN_DISTANCE_DECOMPOSITION.md)：得到 \(L''(r)=A_X(a-r)-A_X(a+r)-C_Z(z_*-r)+C_Z(z_*+r)\)，并将唯一反转归结为 \(C_Z(z_*-r)-C_Z(z_*+r)>\int_{a-r}^{a+r}h_X''(u)\,du\)。其局部必要条件为 \(-C_Z'(z_*)>h_X''(a)\)。另给出 sign-bias 零点的精确方程 \(F_X(a+r)/F_X(a-r)=f_Z(z_*+r)/f_Z(z_*-r)\)。这些是可区间检验的判据，尚未认证。

- sign-bias 局部凹性判据进一步化简：在 \(a=u_\psi\) 处由 \(\psi_X'=0\) 得 \(q_X'(a)=q_X(a)[h_X(a)-q_X(a)]\)，进而 \(h_X''(a)=2h_X(a)^2[h_X(a)-q_X(a)]\)。因此首个验收条件为 \(-C_Z'(z_*)>2h_X(a)^2[h_X(a)-q_X(a)]\)。给出 \(C_Z'\) 的密度导数公式；目前已有 gamma 证书没有 \(C_Z'(z_*)\) 区间，score 探索也没有 \(h_X(a),q_X(a)\) 的区间，因此尚未判定该不等式。另修正记录：短时 score Q3 反射尾二、三阶导数尚缺独立 outward-rounded checker，故不能把全时间 \(h_X''\ge0\) 当作完全认证输入。

- 关键纠错：sign-bias 局部测试必须取 \(a=u_\psi\) 满足 \(\psi_X'(a)=0\)，不能误用 \(q_X'(a)=0\)。正确 100 模探索给出 \(a=0.0144307180068362\)、\(h_X''(a)\approx3.0591\times10^6\)、\(-C_Z'(z_*)\approx1.6392\times10^6\)，故 \(\mathcal G_*=-1.41987\times10^6<0\)。因此 \(L''<0\) 的全局严格凹性路线已排除；下一条可行路线是证明 \(\mathcal D(r)=C_Z(z_*-r)-C_Z(z_*+r)-\int_{a-r}^{a+r}h_X''\) 恰有一次由负到正的穿越。数值结果仍是探索性，未做区间尾界认证。详见 ROBIN_SIGN_BIAS_LOCAL_CURVATURE_TEST.md。

- [sign-bias 曲率竞争函数 \(\mathcal D\) 的凸性研究](ROBIN_SIGN_BIAS_D_CONVEXITY_EXPLORATION.md)：定义 \(\mathcal D=C_Z(z_*-r)-C_Z(z_*+r)-\int_{a-r}^{a+r}h_X''\)，推导 \(\mathcal D''=C_Z''(z_*-r)-C_Z''(z_*+r)-h_X'''(a+r)+h_X'''(a-r)\)。若全区间 \(\mathcal D''>0\)，即可由 \(\mathcal D(0)=0,\mathcal D'(0)<0,\mathcal D(z_*^-)=+\infty\) 推出唯一非零根。100 模、60 位探索在 \(0.002z_*\) 至 \(0.95z_*\) 的 475 点上均给出 \(\mathcal D''>0\)，候选根 \(r_D/z_*=0.49436648\)；仍非区间证书，光学端点层待解析处理。源码、输入、输出与 provenance 已归档。

- [\(\mathcal D''\) 的四阶导数积分归约](ROBIN_D_CONVEXITY_FOURTH_DERIVATIVE_REDUCTION.md)：精确得到 \(\mathcal D''=-\int C_Z'''-\int h_X''''\)，并给出可区间认证的上下界判据；推导 \(C_Z'''\) 的 \(S_0,\ldots,S_5\) 谱矩表达式和 \(h_X''''\) 的密度导数表达式。光学端点由 \(-C_Z'''(s)\sim 60\alpha s^{-6}>0\) 控制。原点候选系数 \(E(0)=\mathcal D'''(0)>0\) 仍需用四阶导数公式独立复算并向外区间认证。

- [\(\mathcal D\) 四阶导数公式的独立符号验证](verify_d_fourth_derivatives.py)：用 SymPy 1.14.0 精确验证 \(C_Z'\)、\(C_Z''\)、\(C_Z'''\) 的归一化谱矩递推公式，\(h_X''''\) 的密度导数公式，以及 \(\mathcal D''\) 的端点导数恒等式；全部符号差为零。该验证只检查代数公式，不是谱数值区间证书。
- [光学端点的尖锐渐近](ROBIN_D_CONVEXITY_FOURTH_DERIVATIVE_REDUCTION.md §8)：从反射路径分解得到 \((z_*-r)^5\mathcal D''(r)\to24/121\)，因此存在一个端点邻域使 \(\mathcal D''>0\)；显式邻域阈值仍待常数化。

- [原点 Taylor 证书的高阶导数递推](ROBIN_D_CONVEXITY_ORIGIN_TAYLOR_CERTIFICATE.md)：令 \(B(s)\) 为 \(\mathcal D''\) 的偶被积函数，得到 \(E(r)=\int_0^1B(r\theta)d\theta\ge E(0)-M r^2/6\)，其中 \(M=\sup|B''|\)。明确指出余项需要 \(C_Z^{(5)}\) 与 \(h_X^{(6)}\)，而不是只需要 \(\mathcal D''\) 中的导数阶数。用 SymPy 1.14.0 精确生成并验证到 \(C_Z^{(5)}\)（谱矩 \(m_1,\ldots,m_7\)）和 \(h_X^{(6)}\)（密度/CDF 比值 \(r_0,\ldots,r_6\)）的递推；源码、输入、输出、provenance 已归档。局部系数 \(E(0)\) 和 \(M\) 尚未进行向外区间认证。
- 端点证明状态校正：既有短时反射证书仅给反射密度修正至二阶时间导数；要将其用于 \(C_Z''\) 的定量端点界，必须把 Bromwich 反射估计扩展到至少四阶。尖锐主导系数 \(24/121\) 是由光学结构得到的候选渐近，显式余项证明仍待补齐。

- [原点直接 \(B(s)>0\) 认证方案](ROBIN_D_CONVEXITY_ORIGIN_DIRECT_B_CERTIFICATE.md)：发现不必用 \(B''\) 的 Taylor 余项。因 \(E(r)=\int_0^1B(r\theta)d\theta\)，只要直接在 \([0,r_0]\) 向外区间认证 \(B(s)>0\)，就得到 \(E(r)>0\)。该方案只需 \(C_Z'''\)（谱矩 \(S_0,\ldots,S_5\)）和 \(h_X''''\)（密度导数至 \(f_X^{(4)}\)），比此前 Taylor 余项需要的 \(C_Z^{(5)}\)、\(f_X^{(6)}\) 低两阶。moving root \(a,z_*\) 必须全程作为区间输入。

- [原点局部存在定理与认证验收门槛](ROBIN_D_CONVEXITY_ORIGIN_LOCAL_EXISTENCE_AND_ACCEPTANCE.md)：若严格认证 \(B(0)=\mathcal D'''(0)>0\)，由连续性立即存在非空 \(r_0\) 使 \(B>0\)、\(E(r)>0\)，无需先估计 \(B''\)。要给出显式 \(r_0\)，首选对 \(B\) 直接做 root-aware outward-rounded interval boxes（只需 \(C_Z'''\)、\(h_X''''\)）；原点首盒若有 dependency inflation，再局部用偶函数 Taylor。当前没有执行新的向外区间计算，\(B(0)\) 仍只有有限模探索值，origin stage 仍开放。

- [原点区间 Taylor 的有限谱截断测试](robin_origin_B_taylor_finite.py)：在 100 模、mpmath 60 位 + mpmath.iv 30 位下，使用 \(B(s)\ge B(0)-M(r_0)r_0^2/2\) 评估四个 \(r_0\)。有限模区间下界在 \(r_0=10^{-4}\) 时为 \(1.42465906391\times10^{11}\)，在 \(r_0=2\times10^{-4}\) 时仍为 \(7.93819043704\times10^{10}\)，均为正。直接自然区间对 \(B\) 因 dependency inflation 失败，故本地 Taylor 包络更有效。**范围限制**：根和留数作为高精度点输入，未包含根/留数区间误差及无限谱尾；这是有限模区间计算通过，不是完整 Robin 证明证书。源码、base、输入、输出、provenance 已归档；下一步应对 \(a,z_*\)、特征根/留数及带权谱尾加入严格包络。

- [原点证书的无限谱尾定量审计](ROBIN_ORIGIN_TAYLOR_SPECTRAL_TAIL_AUDIT.md)：对 \(r_0=10^{-4}\)、保守根区间 \(a\ge0.0144,z_*\ge0.01102\)，得到 \(Z\) 侧 \(S_5\) 尾小于 \(10^{-92.5548}\)，\(X\) 侧 \(f_X^{(6)}\) 尾小于 \(10^{-98.5418}\)；所需低阶尾更小。该审计复用已认证的 \(|A_j|\)、\(\rho_j\)、\(|B_i|\)、\(\eta_i\) 增长界，几何比值分别小于 \(1.87\times10^{-5}\) 与 \(1.09\times10^{-3}\)。这表明无限高频尾不是原点证书的瓶颈。有限根/留数区间传播及 \(a,z_*\) 的根不确定性仍待纳入，故完整 Robin 原点证书尚未关闭。源码、输入、输出和 provenance 已归档。

- [原点证书的 interval-Newton 根细化与误差传播](ROBIN_ORIGIN_ROOT_NEWTON_PROPAGATION.md)：复用已有 \(N_X'>1.55699\times10^7\)（\(a\in[0.0144,0.0145]\)）和 \(Q_Z'>1.056813181\times10^9\)（\(z_*\in[0.01102,0.01103]\)）的区间下界，写出两个派生根的 interval-Newton 映射；给出 \(B\) 对 \(a,z_*\) 的敏感度 \(\partial_zB=-C_Z''''(z-s)-C_Z''''(z+s)\)、\(\partial_aB=-h_X'''''(a+s)-h_X'''''(a-s)\)。尚未执行 midpoint residual 与 Newton 收缩，因此未报告新的根区间。

- [原点两个派生根的 midpoint residual 探索](ROBIN_ORIGIN_ROOT_RESIDUAL_EXPLORATION.md)：复用 100 模谱构造，在 80 位 mpmath 下计算 \(N_X(0.01445)=305.4862568420\ldots\)、\(Q_Z(0.011025)=5948.43854721\ldots\)，并得到截断根 \(a_{100}=0.01443071800683619968\ldots\)、\(z_{100}=0.01102315543067930504\ldots\)。旧证书的导数下界给出的诊断 MVT 半径分别约 \(1.9620\times10^{-5}\)、\(5.6287\times10^{-6}\)。这是有限模点值探索；midpoint residual 尚未用有限根/留数区间及无限尾向外包围，故没有声称 interval Newton 已通过。源码、输入、输出、provenance 已归档。

- [根区间传播后的原点 Taylor 有限模证书](ROBIN_ORIGIN_ROOT_NEWTON_PROPAGATION.md §7)：对 100 模截断派生根做 1e-30 半径的 mpmath.iv 端点异号隔离，得到 \(a_{100}\)、\(z_{100}\) 窄区间；将这些根区间传入 \(B(0)\)，并在 \(B(0)\)、Taylor 余项中加入已审计 Gaussian 密度谱尾，得到 \(B(s)\ge1.42465906391\times10^{11}\) 对 \(0\le s\le10^{-4}\)。这是根区间传播的有限特征根/留数模型，特征根和留数自身仍作为高精度点输入，尚未把其旧证书区间宽度传播进派生留数及 \(B\)，因此完整 Robin 原点证书仍未关闭。新增源码、输入、输出、provenance 均已归档。

- 原点根的遗漏密度尾影响已进一步定量关闭：由已有 Gaussian 界与 \(N_X'\)、\(Q_Z'\) 下界得到 \(|\delta a|<6.43\times10^{-134}\)、\(|\delta z_*|<4.27\times10^{-115}\)，远小于 \(10^{-30}\) 有限模根括号。因此密度谱尾导致的派生根移动已被窄括号吸收。剩余缺口明确缩小为特征根/留数区间本身对派生留数与 \(B(s)\) 的传播；完整 Robin 原点证书仍待此项。

- [原点区间完整特征根/留数传播证书](ROBIN_D_CONVEXITY_ORIGIN_TAYLOR_CERTIFICATE.md §8)：本轮将 \(X\) 的 102 个全局特征根（Sturm 节点数逐一核对、波数半宽 \(10^{-35}\)）及 100 个密度留数区间、\(Z\) 的 Q30 低根区间及 \(R_2,\ldots,R_{50}\)（Prüfer phase cells、半宽 \(10^{-30}\)）和对应留数区间，完整传入派生根方程、\(B(0)\) 与 Taylor 余项；加入解析 Gaussian 密度谱尾。得到 \(B(0)\) 区间下界 \(8.0190757690\times10^{10}\)，\(M(10^{-4})\le2.0826742766\times10^{18}\)，最终 \(B(s)\ge6.9777386307\times10^{10}>0\) 对 \(0\le s\le10^{-4}\)。**原点区域正式验收通过并关闭。** 完整源码、输入、原生输出、provenance 已归档。

- [\(\mathcal D''\) 首段中间区间的完整谱区间证书](ROBIN_DSECOND_MIDDLE_INTERVAL_CERTIFICATE.md)：沿用 102 个 \(X\) 全局根区间、150 个 \(Z\) 右半根区间及区间留数，并加入 Gaussian 密度尾；对 \([10^{-4},10^{-3}]\) 以 45 个 \(2\times10^{-5}\) Taylor boxes 认证 \(\mathcal D''>0\)。最小盒下界 \(1.99109514963\times10^6\)，最后一盒下界 \(1.57467357889\times10^8\)。因此结合已关闭的原点段，\(\mathcal D''>0\) 已严格证明于 \(0<r\le10^{-3}\)。下一段待认证为 \([10^{-3},0.9z_*]\)，光学端点层另行处理。源码、输入、原生输出、provenance 已归档。

- \(\mathcal D''\) 的完整谱区间 Taylor-box 认证已进一步延伸至 \(r=6\times10^{-3}\)：在 \([10^{-3},6\times10^{-3}]\) 使用 25 个宽度 \(2\times10^{-4}\) 的连续盒，全部通过；最小下界 \(1.66194877942\times10^7\)，末盒下界 \(2.31800138315\times10^{10}\)。因此结合此前 \([0,10^{-3}]\) 的两段证书，现已严格证明 \(\mathcal D''(r)>0\) 对 \(0<r\le6\times10^{-3}\)。第二次运行的源码/输入/输出/provenance 已归档；第一段运行的精确源码另存为 robin_Dsecond_1e4_to_1e3_certificate.py。下阶段固定目标为 \([6\times10^{-3},0.9z_*]\) 的紧致中间区间。

- \(\mathcal D''\) 的完整谱区间 Taylor-box 证书现已延伸至 \(r=0.0094\)：在 \([0.006,0.00915]\) 用 64 个盒，在 \([0.00915,0.0094]\) 用 13 个盒，全部 77 个盒下界为正；全段最小下界 \(3.24775976469\times10^{10}\)。因此目前严格覆盖 \(0<r\le0.0094\)。下一小段只需覆盖至 \(z_*-0.0015>0.0095231424\)，即可与已有 \(s\le0.0015\) 的短时反射证书衔接。源码、输入、输出、provenance 已归档。

- \(\mathcal D''\) 紧致中间区间已桥接至短时反射阈值：对 \([0.0094,z_*^- -0.0015]\) 使用 13 个区间 Taylor boxes，全部通过，最小下界 \(1.50738239893\times10^{13}\)。因此现已严格证明 \(\mathcal D''(r)>0\) 对 \(0<r\le z_*^- -0.0015\)。剩余端点满足 \(0<z_*-r\le0.0015\)，完全落在已有短时反射分解的时间范围；下一步仅需将反射余项导数估计扩展到证明 \(C_Z''(s)>0\) 所需的四阶密度导数。源码、输入、输出、provenance 已归档。
- [N=8 分瓣谱下界的完整连续 Arb 认证](ROBIN_PARTITIONED_LOBE_ARB_CERTIFICATE.md)：在完整曲边区域 \(0\le\theta\le1,\ t_0\le t\le t_e(\theta)\) 上，以 100-bit Arb 完成 11,052 个自适应终端区间盒的连续覆盖，零未解决盒；全局下界 \(\inf\mathcal P>0.0137679951544502632\)。采用 \(b_*=\sigma_2\)、第三谱带等宽 N=8 分割和弹性根界 \(d_{11}\)，从而严格推出完整无限 Robin 谱积分 \(J_\theta''(t)>0\) 于该桥梁。复用已认证首谱边缘定理与 311,946 盒结果；未重算完整谱或留数。源码、输入、原生输出、1/32 独立点值交叉检查及 provenance 均已归档。

- [修正后的完整光学传递系数与反射路径认证](ROBIN_ELASTICITY_OPTICAL_MAINPATH_ANALYTIC_BOUND.md)：修正 \(\log R_\theta\) 全阶线性分母系数后，精确有理数重新给出 \(q_2<0.021342004\)、\(q_3<0.012236891\)，完整反射路径均计入。
- [最终曲率原点邻域连续负性证书](robin_capture_curvature_optical_origin_bound.py)：以 \(t_0=1/6400\) 为界，直接证明 \(\mathcal R(t)<-798.56\) 对整个 \(0<t\le t_0\) 成立。输入、原生输出和 SHA-256 provenance 分别见同名前缀的 input.json、output.txt、provenance.json；原点有限极限的独立区间计算见 robin_capture_curvature_origin_limit.py 及其 output.txt。

- [最终曲率原点至首个紧区间的连续覆盖](robin_capture_curvature_compact_interval_cover.py)：用 193 个 Gaussian 节点、步长 \(1/24\)、截断 8 和新推导的 \(10^{-6}\) 原始矩误差界，连续证明 \(\mathcal R<0\) 于 \([1/6400,1/256]\)。

- [最终曲率全正值区间闭合](robin_capture_curvature_final_compact_cover.py)：直接连续覆盖 \([1/6400,0.114]\)，并用 \(A_T=-h_T'\) 的区间上下界及阈值积分恒等式关闭 \([0.114,t_\star)\)。结合原点解析证书，得到 \(\mathcal R(t)<0\) 对所有 \(0<t<t_\star\) 成立；输入、输出和 provenance 见同名前缀文件。


- [Compact curvature interval dependency audit](ROBIN_CAPTURE_CURVATURE_INTERVAL_DEPENDENCY_AUDIT.md): corrected source `robin_capture_curvature_compact_interval_cover.py` was actually executed. The point enclosure at (t=1/6400) is strictly negative, but natural interval extension gives positive upper bounds until boxes are narrowed to (2^{-36}); the full cover exceeded 300 s and the first panel remained unresolved at depth 14. The note derives the exact mean-value derivative identity using the fourth scaled cumulant and fixes the necessary saddle split at (t_X=49/30976): both endpoints are optical for (tle t_X); above (t_X), T remains optical and X lies in the certified (u_Xle4) fourth-moment band. This is a diagnostic and revised proof plan, not a compact-bridge PASS.


- [Single-box (u_X)-coordinate mean-value test](robin_capture_curvature_x_u_meanvalue_diagnostic.py): for (u_Xin[28/11,28/11+10^{-3}]), the (J_0,ldots,J_4) interval moments (with the certified (1.3	imes10^{-10}) radius on (u_Xle4)) give (sup_Iphi_Xle1884.518) by a centered mean-value estimate. This is one box only; the full (u_Xin[28/11,4]) cover and the matching optical (T)-component bound remain open.


- X-component (u_X)-mean-value cover attempt: 1,455 boxes of width (10^{-3}), five workers; 200 boxes returned with positive lower bounds before the 300-second timeout. Partial progress only; full continuous X-band certification remains open. See `robin_capture_curvature_x_u_continuous_cover_parallel_diagnostic.txt`.


- [X-component continuous curvature certificate](ROBIN_CAPTURE_X_COMPONENT_CONTINUOUS_CERTIFICATE.md): completed all 1,455 rational mean-value boxes on \(u_X\in[28/11,4]\), equivalently \(t\in[49/30976,1/256]\). Every box passed; the global lower bound for \((\log(h_X+\beta))''\) is \(612.5631697920684\). Uses \(J_0,\ldots,J_4\), 60-digit interval arithmetic, 257 Gaussian nodes, and the \(1.3\times10^{-10}\) outward moment radius on \(u_X\le4\). Full input/output/provenance and chunked reproduction driver are archived. This closes only \(R_X<0\) on this interval; the total-curvature theorem still requires the matching T-component and earlier optical interval.


- [Signed optical first-log-derivative certificate](ROBIN_OPTICAL_SIGNED_FIRST_JET_CERTIFICATE.md): using exact rational transfer coefficients through order 16, Cauchy tail ratio \(<0.182\), and the complete reflected-path envelope, proves \(A_\theta=u^2t(\log(1+W_\theta))'<0\) for both endpoints on \(u\ge4\). The certified intervals are \(A_1\in(-1.146154,-0.813380)\) and \(A_0\in(-0.189468,-0.065341)\). This supplies a signed \(q_1\) input for the remaining optical curvature bound; second- and third-jet curvature bounds remain open.


- [Historical threshold-neighborhood curvature certificate (superseded by the corrected 450-panel cover)](ROBIN_THRESHOLD_NEIGHBORHOOD_CURVATURE_CERTIFICATE.md): 64 equal rational panels on \([0.114,0.115214326249]\) certify \(A_T=-g_T'>0\), with \(A_{\min}>27.44\), \(A_{\max}<56.61\), and \(H_{2,\max}<2054.24\). The exact endpoint identity \(g_T(t)=\int_t^{t_\star}A_T(s)\,ds\) gives \(\delta_{\rm crit}>1291315424/411450418719>0.00313844\), while \(\delta_{\max}=0.001214326249\). Therefore \(R_T<0\), and with \(R_X<0\) for \(t\ge0.0231\), \(\mathcal R<0\) throughout \([0.114,t_\star)\). Historical remaining compact interval was \((1/256,0.114)\). Source, input, output and provenance are archived under the robin_threshold_neighborhood_certificate prefix.


- [Remaining-interval local hazard comparison](ROBIN_REMAINING_INTERVAL_LOCAL_HAZARD_COMPARISON.md): derives the exact panelwise sufficient condition \(P_j(\delta)=B_j\delta^2-(H_j/m_j)\delta+(m_j/M_j)^2>0\), where \(B_j\) is a certified lower bound for \(-R_X\) and \(m_j,M_j,H_j\) are T-hazard tail bounds. This uses the quantitative negative X curvature rather than requiring \(R_T<0\) by itself. This preliminary strategy is superseded by ROBIN_REMAINING_INTERVAL_CONTINUOUS_CERTIFICATE.md and its 1,650-panel numerical certificate.


- [Historical remaining-interval continuous curvature certificate (superseded by the corrected 778/450 ledger)](ROBIN_REMAINING_INTERVAL_CONTINUOUS_CERTIFICATE.md): closes \([1/256,0.114]\). The direct total-curvature cover has 1,210/1,210 passing rational panels and maximum upper bound \(-76.0391598430\ldots\) on \([1/256,0.07]\). The T-shape cover has 440/440 passing panels on \([0.07,0.114]\), with \(H_2>832.2891\) and \(\Xi_T>1666.5669\); combined with the threshold \(A_T>27.44\), this proves \(R_T<0\), while the analytic X-score theorem gives \(R_X<0\). An additional independent 440-panel tail-average quadratic certificate also closes [0.07,0.114]. Together with origin, optical bridge, and threshold certificates, the full theorem \(\mathcal R(t)<0\) on \(0<t<t_\star\) is closed.


## Final theorem status — completed

\[
\boxed{\mathcal R(t)<0\qquad(0<t<t_\star),\quad
0.10462124<t_\star<0.10462125.}
\]
- **Historical curvature ledger (superseded):** the former \\([1/256,0.114]\\) proof used 1,210 direct-curvature panels and 440 T-shape panels under the earlier threshold near 0.1152143. The active proof is the corrected 778-box plus 450-panel ledger in `ROBIN_CORRECTED_CDF_FULL_DOMAIN_CURVATURE_CERTIFICATE_2026-12-05.md`.


- [Middle-interval reverse-hazard gap certificate](ROBIN_DELTA_MIDDLE_INTERVAL_CONTINUOUS_CERTIFICATE.md): corrected CDF-contour Taylor method certifies \(\Delta(t)=h_X'(t)-h_T'(t)>121.1386367095\) on \([1/40,7/100]\), using 180 equal rational panels, all accepted without bisection. Uses corrected \(R_\theta=R_XR_Z^\theta\) transfer, 193 Gaussian nodes, step \(1/24\), cutoff 8, 60-digit mpmath.iv, and symmetric \(10^{-6}\) CDF-moment radius. Per-panel CSV, input/output, source and provenance are archived. Together with the short-time geometric and analytic-origin certificates, this is part of the completed proof \(\Delta(t)>0\) for every \(t>0\).


- [Delta early-middle continuous certificate](ROBIN_DELTA_EARLY_MIDDLE_INTERVAL_CONTINUOUS_CERTIFICATE.md): proves \(\Delta(t)>4083.7186872\) on \([0.0015,0.025]\) using 108 adaptive rational terminal boxes, all accepted. Together with the 180-panel middle certificate and late scalar result, this closes \(\Delta>0\) on \([0.0015,\infty)\); the geometric short-time cover and analytic-origin bound close the remaining interval, giving \(\Delta(t)>0\) for all \(t>0\).


- [Delta short-time geometric continuous certificate](ROBIN_DELTA_SHORT_TIME_GEOMETRIC_CERTIFICATE.md): proves \(\Delta(t)>2.0817709\times10^7\) on \([10^{-4},0.0015]\) using 273 geometric rational panels with ratio \(1.01\), all accepted without bisection. Together with the two CDF Taylor covers, the late scalar proof, and the analytic-origin bound, this closes \(\Delta(t)>0\) for every \(t>0\).


- [Analytic Delta origin certificate](ROBIN_DELTA_ORIGIN_ANALYTIC_CERTIFICATE.md): the complete optical bound \(q_2=t^2|\ell_\theta''|<0.021342004\) and exact \(\beta_T,\beta_X\) give \(\Delta(t)>0.0743758968884562/t^3\) on \(0<t\le10^{-4}\). Together with the three continuous CDF Taylor covers and the late scalar comparison, this closes \(\Delta(t)>0\) for every \(t>0\). The implication to strict log-concavity of \(r\) additionally uses the independently certified full-domain \(\mathcal R<0\) theorem.


- [Strict log-concavity theorem for the derivative-response ratio](ROBIN_CAPTURE_RATIO_STRICT_LOG_CONCAVITY_CERTIFICATE.md): combines the full-domain \(\mathcal R(t)<0\) certificate with the completed \(\Delta(t)=h_X'-h_T'>0\) proof on \((0,\infty)\), including the analytic origin bound \(\Delta>0.0743758968884562/t^3\) for \(t\le10^{-4}\). It proves \((\log r(t))''<0\) for \(0<t<t_\star\), with \(0.10462124<t_\star<0.10462125\), for the fixed \(\kappa=4\) benchmark. Provenance collects the exact Git blob identifiers of the component and gap certificates.


- [Exact quadratic acceptance test for the remaining interval](ROBIN_REMAINING_INTERVAL_EXACT_QUADRATIC_ACCEPTANCE.md): minimizes each local hazard-comparison polynomial exactly by clipping its rational vertex to the outward root-bracket interval. The negative-discriminant shortcut certifies a whole panel for every \(\delta\). This is an exact acceptance method, not yet a numerical interval certificate.

- [六维传递矩阵导数范数显式上界](ROBIN_TRANSFER_MATRIX_DERIVATIVE_NORM_BOUNDS.md)：给出单层传递矩阵及其扩散系数、层宽导数的闭合 Frobenius 范数界，并传播到三层乘积、六维残差导数和捕获变换。
- [移动界面形状导数符号独立审计](ROBIN_INTERFACE_SHAPE_SIGN_AUDIT.md)：直接对扩散二次型的移动积分端点求导，得到正确系数 \(D_1^{-1}-D_2^{-1}\)，并由 Hellmann--Feynman 公式确认特征值灵敏度符号。基准点 \(D_1=25,D_2=1/4\) 时 \(\partial_z\lambda_n=+(99/25)J_n^2\le0\)。
- [Q1 精确法向坐标物理盒证书](certify_q1_normal_chart_output.json)：五个切向相对半宽均为 \(10^{-10}\)，精确法向坐标 \(\nu=d_\infty\in[-10^{-10},10^{-10}]\)。使用 64 个顶点的 Fraction 精确算术，证明映射分母为正且 \(\kappa_R\in[3.9999999931,4.0000000069]\)。仅认证物理可行性，不认证滤波曲率或穿越数。

- [Q1 主特征值 64 顶点诊断](diagnose_q1_lambda1_corners_output.json)：50 位 mpmath 在法向坐标 Q1 的 64 个顶点求解第一特征值；仅作端点诊断，不构成连续盒特征值区间证书。

- [Q1 连续参数盒第一特征值区间证书](certify_q1_lambda1_interval_output.json)：对完整六维 Q1 参数区间进行 60 位 mpmath.iv 传递矩阵残差、根导数和区间 Newton 认证；再用特征函数逐层正性及 Sturm 振荡定理确认该根为第一特征值，并给出 \(\partial_z\lambda_1\) 的连续区间界。

- [Q1 主特征值六维梯度连续区间证书](certify_q1_lambda1_six_derivatives_output.json)：对传递矩阵六个参数方向解析求导，结合连续根区间进行隐函数区间求导；六个 \(\partial_\alpha\lambda_1\) 均得到严格正的区间界，并以归一化界面通量公式独立核验 \(z\) 方向。

- [Q1 基准第一模态捕获系数及灵敏度诊断](diagnose_q1_first_mode_amplitudes_output.json)：用 60 位 mpmath、传递根重求和逐层精确三角积分归一化，得到左右第一模态系数及六个参数方向的点值导数；这是基准点诊断，不是连续 Q1 区间证书。

- [修正后的基准前四模态谱诊断](diagnose_benchmark_first_four_modes_output.json)：使用特征残差密集扫描避免漏根，确认第二模态 \(k_2=3.9750626491\ldots\)。该结果为基准点诊断。

- [Q1 连续盒高阶特征根区间](certify_q1_modes_2_to_4_intervals_output.json)：对三个固定根区间分别证明端点异号、区间内 \(F_k\) 严格定号，并进行八次均值型区间 Newton 收缩；每个区间对所有 Q1 参数各含唯一特征根。Sturm 序号尚未由本证书确定。

- [Q1 高阶模态 Sturm 节点数连续认证](certify_q1_higher_mode_sturm_indices_output.json)：对第二至第四特征根分支在三个材料层进行 60 位区间相位传播，逐一严格包含或排除所有零点阈值；证明节点数分别为 1、2、3，故 Sturm 序号为 2、3、4。

- [Q1 前四模态捕获系数连续区间证书](certify_q1_modal_amplitudes_1_to_4_output.json)：将连续 Q1 根区间代入分层特征函数传播与解析 (L^2) 范数积分，得到左右四个模态系数的向外区间界；不含参数导数和谱尾。

- [归一化模态捕获系数的六维导数定理](ROBIN_MODAL_AMPLITUDE_SIX_PARAMETER_DERIVATIVE_THEOREM.md)：给出特征根隐函数导数、移动界面归一化积分导数、左右模态系数六维对数导数公式，以及 48 个 Q1 区间量的计算步骤。

- [Q1 前四模态捕获系数 48 个六维导数区间](certify_q1_modal_amplitude_derivatives_1_to_4_output.json)：采用七槽区间前向自动微分，六槽对应物理参数，第七槽独立计算 \(F_k\)；结合隐函数求导、分层特征函数传播和精确归一化积分，得到全部 \(\partial_\alpha c_{Ln},\partial_\alpha c_{Rn}\) 区间。48 个区间均包含独立基准点高精度导数。

- [Q1 统一模态增长与不完全 Gamma 谱尾定理](ROBIN_UNIFORM_MODAL_SPECTRAL_TAIL_THEOREM.md)：证明 \(\lambda_n\asymp n^2\)、\(c_{in}=O(n^{-2})\)、\(\partial_\alpha c_{in}=O(n^{-1})\)、\(\partial_\alpha\lambda_n=O(n^2)\)，并将正时间区间上的参数响应 jet 谱尾化为不完全 Gamma 函数上界。数值常数尚待认证。
