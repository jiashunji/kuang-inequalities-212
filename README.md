# 《常用不等式》第四版附录问题的文献与解法

[**阅读全文（PDF）**](inequalities.pdf)　·　[下载 PDF](https://github.com/jiashunji/kuang-inequalities-212/raw/refs/heads/main/inequalities.pdf)　·　[按题号查阅](report.md)

匡继昌《常用不等式》第四版附录收有 212 个问题。本文沿用附录编号，结合第五版与相关文献，讨论若干猜想的证明、反例和适用范围。文末的题号索引可直接跳转到相应条目。

## 选读

- **第 93 题**　随机大圆怎样给出球面距离总和的精确上界？见第 6 页。
- **第 116 题**　三角函数幂平均不等式的临界指数。见第 8 页。
- **第 78、83 题**　两组三角形不等式的反例。见第 26、28 页。
- **第 139 题**　用正态矩的递推关系证明数列的单调性。见第 34–35 页。

## 附录与代码

[题解与反例](derivations.md)　·　[证明附记](notes.md)　·　[逐题数据（TSV）](questions.tsv)　·　[离线检索页（HTML）](https://github.com/jiashunji/kuang-inequalities-212/raw/refs/heads/main/report.html)

[第 54、57、65 题的核验程序](verify_a.py) 使用 SymPy。第 139 题的[多项式系数计算](coefficients139.py)与[另一证的整数核验](check139.py)仅依赖 Python 标准库。
