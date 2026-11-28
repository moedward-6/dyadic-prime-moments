# 二的幂模数上本原奇特征标的双窗口二阶矩<br>Two-Window Second Moments for Primitive Odd Characters Modulo Powers of Two

[![Reproduce the preprint](https://github.com/moedward-6/dyadic-prime-moments/actions/workflows/reproduce.yml/badge.svg)](https://github.com/moedward-6/dyadic-prime-moments/actions/workflows/reproduce.yml)

**moe · v1 · November 28, 2026** · [v1 Release / 定稿附件](https://github.com/moedward-6/dyadic-prime-moments/releases/tag/v1) · [v1 preprint DOI / 预印本版本 DOI](https://doi.org/10.5281/zenodo.24628803)

[All versions / 最新归档版本](https://doi.org/10.5281/zenodo.24628802)

- **Proved / 已证（Thm. 4.1）** GRH + S ⇒ Δ_f(q) → 0 for every fixed f / 对每个固定 f 成立。
- **Reduced / 归约（Thm. 5.1）** Δ_f(q) = H_{Y₂}(u_R,u_R) − H_{Y₁}(u_R,u_R) + O(L^{-1/8}).
- **Open / 开放（Q. 7.1）** Signed cancellation in the full two-window difference / 完整双窗差的带符号抵消。[Issue #1](https://github.com/moedward-6/dyadic-prime-moments/issues/1) · [Discussions](https://github.com/moedward-6/dyadic-prime-moments/discussions)

Preprint and LaTeX / 论文及源码 **CC BY 4.0** · Python code / Python 代码 **MIT** · [LICENSE](LICENSE)

OpenAI Codex assisted with derivations, editing, translation, and computational checks. / OpenAI Codex 辅助推导探索、编辑、翻译和计算核对。

谱假设 S 的一个必要条件及其算术归约<br>A Necessary Condition for Spectral Hypothesis S and Its Arithmetic Reduction

| Edition | PDF | LaTeX source |
|---|---|---|
| English | [Read PDF](two-windows-en.pdf) | [Source](two-windows-en.tex) |
| 中文 | [阅读 PDF](two-windows.pdf) | [源码](two-windows.tex) |

The paper gives a finite arithmetic reduction for the difference of smoothed second moments in two windows along powers of two. Under the relevant GRH and Spectral Hypothesis S, this difference tends to zero for each fixed test function. The signed arithmetic cancellation without S remains Open Question 7.1. The preprint has yet to undergo independent peer review.

本文给出二的幂模数上双窗口二阶矩差的有限算术归约。在相应的 GRH 与谱假设 S 下，每个固定测试权的双窗矩差趋于零。去掉 S 后的带符号抵消列为开放问题 7.1。预印本未经独立同行评审。

## Citation / 引用

moe. *Two-Window Second Moments for Primitive Odd Characters Modulo Powers of Two: A Necessary Condition for Spectral Hypothesis S and Its Arithmetic Reduction*. Research preprint, v1, 2026-11-28.

moe.《二的幂模数上本原奇特征标的双窗口二阶矩：谱假设 S 的一个必要条件及其算术归约》. 研究预印本，v1，2026-11-28。

Zenodo lists this record as a Preprint. The version DOI identifies the archived v1 package, which includes both original PDFs with six numerical rows. The GitHub main branch contains post-v1 reproducibility updates and the expanded fifteen-row table. / Zenodo 将该记录列为预印本。版本 DOI 指向原始 v1 归档包，其中的中英文 PDF 与 Release 附件均为六行数据版，主分支含后续复现改进和扩展至十五行的表格。

## Build and reproduce / 编译与复算

Both sources can be built with Tectonic. The Chinese edition uses the Fandol fonts through ctexart. The script for Table 1 requires Python 3 and NumPy. In the script output, column 2 is ΔA, column 3 is ΔH, and column 4 is ΔV = ΔA − ΔH. The header also identifies the model columns and the real-minus-model residual.

    tectonic two-windows-en.tex
    tectonic two-windows.tex
    python verify_window_parity.py 10 11 12 13 14 15

## Dependencies / 依赖

The spectral argument uses the [Li–Liu preprint dated November 13, 2026](https://mrc.sdu.edu.cn/info/1018/2193.htm). Lemma 5.2 and Proposition 5.4 give the Hardy-space norm and evaluation kernel. Section 7.1, Lemma 4.3 and equations (7.7)–(7.8) give contour and model evaluation. Equation (1.7), Theorem 6.1 and Appendix A give the spectral norm input at fixed c = 1. The cited manuscript is a preprint.

## Resource use / 资源消耗

The six-case check uses k = 10–15. For all 15 rows, run the script with no arguments. At k = 24 the larger window sieves up to about 9.29 billion. The q × 3 array alone is 384 MiB, before temporary arrays. Allow several GiB of available RAM. The full run is CPU- and memory-intensive, and wall time depends on the machine.
