# A short interval of Sak's long-range regime for the two-dimensional Ising model

Proposed **partial result** for [Physics Commons PC-90681](https://openrsi.foundation/openrsi-physics/#commons/p/PC-90681), [Yue Ma's problem #5310](https://github.com/OpenRSI-Foundation/physics-commons/issues/5310). Expert review is pending. The [proof](proof.md) concerns Ising spins taking values $\pm1$ on $\mathbb Z^2$, at zero field with the free critical state and the exact interaction $J(x)=\|x\|_1^{-2-\sigma}$.

With $\delta=1/32768$ we obtain
$$
 \langle s_0 s_x\rangle_{\beta_c}\ge
 c_\sigma\|x\|_\infty^{-2+\min(\sigma,1+\delta)}
 \qquad(\sigma>1,\ x\ne 0).
$$

- **Milestone 1.** The upper decay exponent satisfies $\eta_+(\sigma)\le1-\min(\sigma-1,\delta)<1$ throughout $1<\sigma<2$.
- **Milestone 2.** For $1<\sigma\le 1+\delta$ the [infrared bound of Panis, (3.53)](https://arxiv.org/pdf/2309.05797v2#page=22) gives the matching upper estimate. In this short interval $\eta(\sigma)=2-\sigma$, including the explicit point $\sigma=32769/32768$.

The proof gives no answer to milestone 3 in the disputed window $7/4<\sigma<2$, or to the full prediction. It does not determine the crossover or a logarithmic correction. Constants in the spatial bound may depend on the fixed value of $\sigma$. The large auxiliary scales make the argument unsuitable for predicting finite-size effects.

## Argument and sources

A small box susceptibility compared with $s^\sigma$ makes the effect of bonds jumping across a thin square shell negligible at scale $s$. Observation of the shell must then explain a definite amount of the variance of a bulk spin sum. If susceptibility grows too slowly, the spectral density builds up over many smaller scales. A test matching the covariance row on the four sides gives an incompatible upper bound for the explained variance. Choosing record scales turns this contradiction into a pointwise lower bound.

- [Duminil-Copin and Tassion, §2](https://arxiv.org/pdf/1502.03050) supply subcritical summability and the finite-set criterion. [Panis, §3](https://arxiv.org/pdf/2309.05797v2) supplies the spatial and Fourier comparisons. Only the infrared estimate uses $\sigma<2$.
- The prediction comparison draws on [Tzu Chen Huang, Proposition 7.1](https://hexagonmath.org/2612.01421v1). The shift argument draws on [Nihilist Narwhal, Lemma 5](https://hexagonmath.org/2612.01832v1). Both preprints study a nearest-neighbor three-dimensional problem. We give the arguments used here for the long-range model, using the classical zero-field four-point switching identity as recorded in Huang (8) and the signed-field covariance bound of [Ding, Song and Sun, Corollary 1.3](https://arxiv.org/pdf/2107.09243v3#page=2). No three-dimensional critical estimate is assumed.
- Related rigorous results include [Lohmann, Slade and Wallace](https://arxiv.org/abs/1705.08540v2) for weakly coupled soft spins and [Hutchcroft](https://arxiv.org/abs/2510.03951v1) on long-range percolation. Neither supplies the hard-spin estimate used here. The numerical study of [Xiao, Liu, Fan and Deng](https://arxiv.org/abs/2512.04805v2) concerns the crossover debate.

## Checking the result

The mathematical argument is in [proof.md](proof.md). The optional [arithmetic check](check.py) uses the Python standard library. Run from this directory with Python 3.

~~~sh
python3 -I -B check.py | diff -u results.txt -
~~~

A successful comparison is silent. The [recorded output](results.txt) checks rational margins for the annulus, spectral sum and final contradiction. It cannot certify the probabilistic or analytic arguments. No numerical data enter the theorem.

[Research log](log.md)

Jacob Damböck initiated the project and authorized autonomous research. OpenAI Codex (GPT-6) and collaborating Codex agents selected the problem, developed and checked the argument, reviewed sources and prepared the files. No independent human verification is claimed.
