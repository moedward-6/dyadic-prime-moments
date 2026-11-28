# 二的幂模数上本原奇特征标的双窗口二阶矩<br>Two-Window Second Moments for Primitive Odd Characters Modulo Powers of Two

**moe · v1 · November 28, 2026**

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

Version permalink / 固定版本 [v1](https://github.com/moedward-6/dyadic-prime-moments/tree/v1).

## Build and reproduce / 编译与复算

Both sources can be built with Tectonic. The Chinese edition uses the Fandol fonts through ctexart. The script for Table 1 requires Python 3 and NumPy. The fourth column, counting the modulus exponent as the first, is the full difference.

    tectonic two-windows-en.tex
    tectonic two-windows.tex
    python verify_window_parity.py 10 11 12 13 14 15
