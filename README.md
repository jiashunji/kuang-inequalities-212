# 《常用不等式》第四版附录题解与文献索引

[**212 题索引**](report.md)　·　[**题解与反例**](derivations.md)　·　[**证明附记**](notes.md)

匡继昌《常用不等式》第四版第 838–846 页列出 212 个问题。各题沿用附录编号，列出原书页码、第五版相关条目、文献与适用条件。

## 选读

| 题号 | 问题 | 结论 |
| --- | --- | --- |
| [116](report.md#q116) | 朱灵三角不等式 | 正指数的下限为 ln(3/2) / ln(π/2) |
| [139](derivations.md#q139) | 陈计递推数列的单调性 | 利用正态分布的矩，将偶数情形归结为解析估计与有限枚举 |
| [202](report.md#q202) | 单位正方形内三角形的内切圆 | 最大半径为 (√5 − 1) / 4 |
| [204](report.md#q204) | Malfatti 圆的周长猜想 | Henderson 给出了反例 |

## 数据与代码

[逐题数据（TSV）](questions.tsv)　·　[离线检索页（HTML）](https://github.com/jiashunji/kuang-inequalities-212/raw/refs/heads/main/report.html)

[第 54、57、65 题](verify_a.py) 使用 SymPy 核验整数枚举和多项式系数。[第 139 题](check139.py) 仅依赖 Python 标准库。
