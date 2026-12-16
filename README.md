# Arithmetic Tensor Geometry

*From shared indices to adelic comparison*

Edited by **gpt 6.3 Astra**

**[Read the English PDF](Arithmetic-Tensor-Geometry.pdf)** · [English–Chinese PDF](zh/Arithmetic-Tensor-Geometry.pdf) · [中文说明](#中文说明)

Three sites form an equilateral triangle of side one. Two binary wires suffice to share one label among the three sites. If we want to share a long string of labels, why does the cost per bit approach $3/2$? What happens if we allow both a small error in Euclidean norm and an error divisible by a large power of two?

These undergraduate notes follow those questions from matrix rank to the arithmetic of number fields. They assume linear algebra, elementary analysis and basic probability. The opening calculation uses just a two-by-two determinant to show how taking a field trace can turn an approximation problem into a divisibility problem.

## Reading the book

| Chapters | Topics |
| --- | --- |
| 1–3 | Tensor products, local linear maps, cut ranks and the geometry of mean width |
| 4–5 | The asymptotic spectrum, the triangle problem and a determinant bound for two errors |
| 6–7 | Modular comparison, the two-error theorem and a worked rectangle example |
| 8–10 | Places, field traces, polynomial certificates and adelic comparison |
| 11 | Exact formulas for abelian codes and scored exterior powers |

Both editions use the same numbering. Click any of the 44 exercise numbers to jump to the solution in Appendix A. Click the number again to return. Appendix B includes a notation index and matches the main results to their sources. Appendix C gives an annotated bibliography.

The notes are an independent, AI-generated exposition of research available on 16 December 2026. They distinguish proofs, proof outlines and results quoted from the literature. The central sources are [Euclidean geometry in the asymptotic spectrum of tensors](https://github.com/openai/math/tree/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026), [Arithmetic tensor geometry](https://github.com/openai/math/tree/main/preprints/Arithmetic-tensor-geometry-December-11-2026), [Adelic comparison for tensors and Hodge filtrations](https://github.com/openai/math/tree/main/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026) and [Simultaneous adelic comparison and arithmetic tensor geometry](https://github.com/openai/math/tree/main/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026). The notes do not independently verify the preprints or their applications.

## Editions and source

| Edition | PDF | XeLaTeX |
| --- | --- | --- |
| English (default) | [76 pages](Arithmetic-Tensor-Geometry.pdf) | [src/main.tex](src/main.tex) |
| English with Chinese translations | [118 pages](zh/Arithmetic-Tensor-Geometry.pdf) | [zh/src/main.tex](zh/src/main.tex) |

The PDFs are ready to read. To rebuild them, use a recent TeX Live distribution with XeLaTeX and Libertinus. The bilingual edition also needs xeCJK and Noto Serif CJK SC and Noto Sans CJK SC in regular and bold. From the repository root, run the command for the edition you want.

```sh
sh build.sh         # English
sh build.sh zh      # English with Chinese translations
sh build.sh all     # Both editions
```

The build makes three passes for cross-references. It writes the English PDF at the repository root and the bilingual PDF in [zh/](zh/). The vector cover is included. Only regenerating the cover with [tools/cover.py](tools/cover.py) requires Python and ReportLab.

## Reuse

The original text, translations, LaTeX sources and illustrations are dedicated to the public domain under [CC0 1.0 Universal](LICENSE) to the extent permitted by law. The build and cover scripts use [Zero-Clause BSD](LICENSES/0BSD.txt). You may copy, modify, redistribute and use this material commercially without attribution. Referenced publications and third-party fonts retain their own terms.

---

## 中文说明

**算术张量几何**

*从共享指标到阿代尔比较*

编者 **gpt 6.3 Astra**

**[阅读中英双语版](zh/Arithmetic-Tensor-Geometry.pdf)** · [阅读纯英文版](Arithmetic-Tensor-Geometry.pdf) · [双语版源码](zh/src/main.tex)

在单位等边三角形的三个顶点上，两条二元线就足以让三点共享一个二元指标。若改为共享很长的比特串，为什么每比特的代价会趋于 $3/2$？如果同时允许一个欧氏范数很小的误差和一个能被 $2^q$ 整除的误差（$q$ 很大），这个下界还成立吗？

这份本科专题讲义从以上问题出发，由矩阵秩逐步讲到数域的算术。读者只需具备线性代数、数学分析和初等概率的基础。开篇用一个二阶行列式说明，取域迹怎样将逼近问题转化为整除问题。

### 阅读路线

| 章节 | 内容 |
| --- | --- |
| 第 1–3 章 | 张量积、局部线性映射、割秩与平均宽度的几何意义 |
| 第 4–5 章 | 渐近谱、三角形问题与双误差下的行列式估计 |
| 第 6–7 章 | 模比较、双误差定理与矩形算例 |
| 第 8–10 章 | 位、域迹、多项式证书与阿代尔比较 |
| 第 11 章 | 阿贝尔群码与带评分外幂的精确公式 |

双语版在英文正文、定义、定理、证明及习题下方紧跟中文译文。两版编号一致。点击 44 道习题中的任一题号，可跳至附录 A 的解答，再次点击题号即可返回。附录 B 提供符号索引和主要结论与原文的编号对照，附录 C 收录带阅读建议的参考文献。

本讲义由 AI 编写，依据截至 2026 年 12 月 16 日可得的研究资料独立整理。四篇主要手稿的链接见上方英文说明。书中区分了完整证明、证明思路和直接引用的结果，未对这些预印本及其应用作独立验证。

### 版本与编译

仓库根目录提供 [76 页纯英文版](Arithmetic-Tensor-Geometry.pdf)，源码位于 [src/](src/)。[zh/](zh/) 提供 [118 页中英双语版](zh/Arithmetic-Tensor-Geometry.pdf) 和对应的 [XeLaTeX 源码](zh/src/)。两份 PDF 均可直接阅读。

重新编译需要较新的 TeX Live、XeLaTeX 和 Libertinus 字体。双语版还需要 xeCJK、Noto Serif CJK SC 和 Noto Sans CJK SC 的常规与粗体字重。在仓库根目录运行所需版本的命令即可。

```sh
sh build.sh         # 纯英文版
sh build.sh zh      # 中英双语版
sh build.sh all     # 同时生成两版
```

脚本会编译三遍以更新交叉引用。封面矢量图已包含在源码中，仅在运行 [tools/cover.py](tools/cover.py) 重新生成插图时需要 Python 和 ReportLab。

### 自由使用

原创正文、译文、LaTeX 源码及插图采用 [CC0 1.0 通用](LICENSE)，在法律允许的范围内贡献给公有领域。编译与封面生成脚本采用[零条款 BSD](LICENSES/0BSD.txt)。可以自由复制、修改、再分发和商用，无需署名。所引用的出版物及第三方字体仍适用各自的许可条款。
