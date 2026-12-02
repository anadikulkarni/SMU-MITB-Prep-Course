# MITB-DSA Prep Course: 60-hour edition

A shorter version of [COURSE.md](COURSE.md) for when you have about **60 hours** left before term. It starts where you are now, with Module 1 finished, and is designed around SMU's recommended preparation list for Data Science & Analytics students: **Python basics, linear algebra, introductory statistics and SQL**.

It uses the same books and the same rules as the full course: **PDA** (*Python for Data Analysis*, 3rd edition), **HOML** (*Hands-On Machine Learning with Scikit-Learn and PyTorch*), *Think Stats* 3rd edition (**TS**), *OpenIntro Statistics* 4th edition (**OIS**), ISLP, 3Blue1Brown and StatQuest. Every link is in [Appendix A of COURSE.md](COURSE.md#appendix-a-resource-directory).

---

## Contents

1. [How this edition was cut](#how-this-edition-was-cut)
2. [Coverage map](#coverage-map)
3. [Schedule](#schedule)
4. [Part 1: The Python data toolkit (13 h)](#part-1-the-python-data-toolkit)
5. [Part 2: Linear algebra (10 h)](#part-2-linear-algebra)
6. [Part 3: Statistics (22 h)](#part-3-statistics)
7. [Part 4: SQL (13 h)](#part-4-sql)
8. [Part 5: Final project (2 h)](#part-5-final-project)
9. [After this edition](#after-this-edition)
10. [Progress tracker](#progress-tracker)

---

## How this edition was cut

**What decided what stays:** SMU's four preparation topics, broken down topic by topic in the [coverage map](#coverage-map). Every topic on that list is either already done in Module 1 or taught in a unit below. Beyond that list, this edition keeps only what you need to *do* those topics in Python: NumPy and pandas.

**What's already done:**

- **Module 0** (setup) and **Module 1** (Python core) are finished. The Python-basics topics are all inside Module 1, so this edition has no Python-basics units; the map shows where each one was taught.
- MySQL 8.4 with the Sakila and employees databases is already installed, so Unit S4.1 skips the install unless you need it.

**What's left out, and what it costs you.** These are in the full course and are worth doing later, but they're not on the preparation list:

| Left out | Where it lives in COURSE.md | What you lose by skipping it now |
|---|---|---|
| OOP and full regex | Module 2 | Reading scikit-learn's class-based code. A 30-minute regex primer stays, in Unit S1.4, because pandas cleaning needs it. |
| Shell and Git practice | Module 3 | Fluency for group projects. You already commit and push every session, which covers the basics. |
| Indexes and query plans | Unit 6.8 | A preview of Query Processing. |
| Logistic regression, power analysis | Units 7.10, 7.12 | Both come back in the term's statistics and ML courses. |
| Excel decision modelling | Module 9 | Practice for the spreadsheet modelling course. |
| Machine learning with scikit-learn | Unit 8.5 (second half) and Module 10 | **The biggest loss.** Applied ML assumes you've seen pipelines, cross-validation and the bias–variance trade-off. If you have any time left after this edition, do Module 10 next. |
| Capstone | Module 11 | Replaced by a 2-hour final project. |

**Be realistic about 60 hours.** The full course gives these same topics about 80 hours. You keep the hours down here by doing fewer drills per topic, not by skipping topics. That means the checkpoints matter even more: **if you fail one, redo the weak units before moving on**, and take the time out of the buffer.

**The rules from COURSE.md still apply:** type, don't paste; struggle for 20 minutes before looking; predict, then run; commit every session; write your log entry. Put your work in `work/s1/` to `work/s5/`.

---

## Coverage map

Every topic on the preparation list, and the unit that teaches it.

**Python basics: done in Module 1.**

| Topic | Where it was taught |
|---|---|
| Why we program: hardware, memory, input → process → output | Unit 1.1, step 1 |
| Installing Python | Unit 0.1 |
| Variables, expressions, operators, reserved words, `input()` | Unit 1.1 |
| Conditional code, `try`/`except` | Unit 1.2 |
| Functions, returning vs printing | Unit 1.5 |
| Loops and iteration, loop patterns (counting, summing, largest/smallest) | Unit 1.2 |

**Linear algebra**

| Topic | Unit |
|---|---|
| Introduction: why data science needs linear algebra | S2.1 |
| Vectors: length, dot product, projection, basis, linear independence | S2.1 |
| Matrices operating on vectors: transformations, solving systems, elimination, inverses, determinants | S2.2 |
| Matrices as linear mappings: change of basis, orthogonal matrices, Gram–Schmidt, reflection, Einstein summation | S2.3 |
| Eigenvalues and eigenvectors, diagonalisation, PageRank | S2.4 |
| Eigenvectors applied to data: PCA | S2.5 |

**Statistics**

| Topic | Unit |
|---|---|
| Descriptive statistics for exploring data | S3.1 |
| Producing data and sampling | S3.2 |
| Probability | S3.3 |
| Normal approximation and the binomial distribution | S3.4 |
| Sampling distributions and the central limit theorem | S3.5 |
| Regression | S3.6 |
| Confidence intervals | S3.7 |
| Tests of significance | S3.8 |
| Resampling | S3.9 |
| Analysis of categorical data | S3.10 |
| One-way analysis of variance (ANOVA) | S3.11 |
| Multiple comparisons | S3.11 |

**SQL**

| Topic | Unit |
|---|---|
| Getting started: relational databases, data models, ER diagrams | S4.2 |
| Selecting and retrieving data | S4.1 |
| Filtering, sorting and calculating | S4.1 |
| Subqueries and joins | S4.3 |
| Modifying data: creating tables, inserting, updating, deleting | S4.4 |
| Analysing data: text and date functions, `CASE`, views, data profiling and governance | S4.5 |

---

## Schedule

**32 units, about 2 hours each, one per weekday evening. That's about 6 weeks, plus a buffer week.** Weekends are off.

There are two tracks, so you're never on one subject for more than three evenings in a row:

- **Main track** (Mon–Wed): Part 1 (pandas) → Part 3 (statistics). Statistics runs on pandas, so pandas goes first.
- **Second track** (Thu–Fri): Part 2 (linear algebra) → Part 4 (SQL). Linear algebra finishes before regression in Unit S3.6, which uses it.

| Week | Mon | Tue | Wed | Thu | Fri |
|---|---|---|---|---|---|
| 1 | S1.1 | S1.2 | S1.3 | S2.1 | S2.2 |
| 2 | S1.4 | S1.5 | S1.6 | S2.3 | S2.4 |
| 3 | **S1.7 checkpoint** | S3.1 | S3.2 | **S2.5 checkpoint** | S4.1 |
| 4 | S3.3 | S3.4 | S3.5 | S4.2 | S4.3 |
| 5 | S3.6 | S3.7 | S3.8 | S4.4 | S4.5 |
| 6 | S3.9 | S3.10 | S3.11 | S4.6 | **S4.7 checkpoint** |
| 7 | **S3.12 checkpoint** | **S5.1 final project** | Buffer | Buffer | Buffer |

**If you fall behind:** drop the (stretch) items first, then halve the drill lists. **Never skip a checkpoint**, Units S3.5–S3.8 (the core of inference), or Units S2.1–S2.2 (the rest of linear algebra builds on them).

**If a unit runs long:** finish it the next evening and push everything back a day. The buffer week exists for this.

---

## Part 1: The Python data toolkit

**About 13 h, 7 units. Main text: PDA chapters 4–10.**

Module 1 gave you core Python. Part 1 gives you the two libraries that every analysis runs on: **NumPy** (fast arithmetic on whole arrays of numbers at once) and **pandas** (tables with labelled rows and columns). It ends with the course's main Python readiness test: *clean a messy CSV, group it and plot it without constant lookups.*

Save your work in `work/s1/`.

#### Unit S1.1: NumPy arrays and vectorisation (2 h)

1. **Read and code along with** PDA 4.1 (The NumPy ndarray: creating arrays, dtypes, arithmetic, indexing and slicing, boolean and fancy indexing, transposing) and 4.2 (`np.random.default_rng`).
2. **Read** PDA 4.3 (universal functions) and 4.4 (array-oriented programming: `np.where`, maths and statistics methods, the `axis` argument, `any`/`all`, sorting, `unique`).
3. **Key gotcha:** slices are *views*, so changing a slice changes the original array. Fancy indexing returns a *copy*. Prove both in a cell.
4. **Read** PDA Appendix A.3 (Broadcasting). Predict the result shapes of `(3,1) + (1,4)`, `(5,3) - (3,)` and `(2,3) * (2,)`, and explain why the last one fails.
5. **Exercise**: make a 6×6 array of 0–35. Select the border elements, every other row, and all elements greater than 20. Replace the even numbers with −1 without a loop.
6. **Exercise**: simulate 5,000 random walks of 1,000 ±1 steps at once, with no loops. What fraction ever reach ±30? Then read PDA 4.7 and compare.

**Done when** you can explain views vs copies and predict a broadcast shape without running it.

#### Unit S1.2: Series, DataFrames and selection (2 h)

1. **Read and code along with** PDA 5.1 (Series, DataFrame and Index) and the first half of 5.2 (reindexing; dropping entries; indexing, selection and filtering).
2. **Key ideas:** `loc` selects by *label* and `iloc` by *position*. Integer indexes are a trap: know why `ser[-1]` fails when the index is made of integers.
3. **Exercise**: build a DataFrame of 6 Singapore MRT lines with the columns `colour`, `stations`, `length_km` and `opened`. Select the rows where `stations > 20`, once with `loc` and once with a boolean mask. Add `km_per_station`, drop a column, and sort by two columns.

**Done when** you can choose between `loc`, `iloc` and a boolean mask without thinking.

#### Unit S1.3: pandas essentials and loading data (1.5 h)

1. **Read** the rest of PDA 5.2 (arithmetic and data alignment, function application, sorting and ranking) and PDA 5.3 (descriptive statistics, correlation, `unique`, `value_counts`, `isin`).
2. **Read** PDA 6.1 (reading text files). Know the `read_csv` arguments `sep`, `header`, `names`, `index_col`, `na_values`, `nrows` and `dtype`. Skim 6.2.
3. **Mini-checkpoint** (30 minutes, no searching). Use `examples/tips.csv` from the pydata-book repo (3rd-edition branch):
   1. Print the shape and dtypes, and add `tip_pct = tip / total_bill`.
   2. Find the mean `tip_pct` overall, then for smokers and non-smokers, using boolean masks.
   3. Show the day, time and size of the 5 largest bills.
   4. Show `day` as proportions with `value_counts(normalize=True)`.
   5. Find the correlation between `total_bill` and `tip`.
   6. Save the table to CSV without the index, read it back, and check it round-trips with `pd.testing.assert_frame_equal`.

**Done when** you finish the mini-checkpoint in 30 minutes.

#### Unit S1.4: Cleaning data, and a regex primer (2 h)

1. **Read and code along with** PDA 7.1 (handling missing data) and 7.2 (data transformation: duplicates, `map`, `replace`, renaming, `cut`/`qcut`, outliers, `get_dummies`).
2. **Regex primer** (30 minutes). A *regular expression* (regex) is a small pattern language for matching text, such as "one or more digits" (`\d+`). Module 1 didn't cover it, and pandas needs it for cleaning text columns.
   - Do [RegexOne](https://regexone.com/) lessons 1–10.
   - Read the "Regular Expressions" subsection of PDA 7.4.
   - Test every pattern at [regex101.com](https://regex101.com/) with the Python flavour selected. Always write patterns as raw strings, `r"..."`, so Python doesn't treat the backslashes itself.
3. **Read** the rest of PDA 7.4, focusing on the pandas `.str` methods: `.str.strip`, `.str.title`, `.str.contains`, `.str.extract` with groups, and `.str.replace(..., regex=True)`. Then PDA 7.5 (categorical data).
4. **Exercise**: on `tips.csv`, bin `total_bill` into 4 equal-width and 4 equal-count bins, and compare their `value_counts`. Then make a Series `["$1,234.50", " USD 99 ", "12.5", None]` and turn it into floats with one `.str.replace` and `astype(float)`.

**Done when** you can explain the difference between `cut` and `qcut`, and strip currency formatting with a regex.

#### Unit S1.5: Merging, reshaping and GroupBy (2 h)

1. **Read** PDA 8.2 (combining and merging datasets) and 8.3 (reshaping and pivoting). Skim 8.1.
2. **Exercise**: make `customers` (5 rows) and `orders` (8 rows, including one order from an unknown customer and one customer with no orders). **Predict the row count** of each join (inner, left, right, outer) before running it. Use `indicator=True` and `validate="one_to_many"`. These are SQL joins in pandas form; you'll meet them again in Unit S4.3.
3. **Read** PDA 10.1–10.3 (split-apply-combine, aggregation, `apply`) and 10.5 (pivot tables and cross-tabulation).
4. **Exercise**: on the tips data, write one expression per question:
   - The mean and median `tip_pct` and the count by `day` × `time`, using named aggregation: `agg(mean_tip=("tip_pct", "mean"), ...)`.
   - The top 2 tips per day.
   - A `pd.crosstab` of `day` × `smoker`, as row proportions.

**Done when** your row-count predictions are right, and you can write a named aggregation from memory.

#### Unit S1.6: Visualisation and dates (1.5 h)

1. **Read and code along with** PDA 9.1 (matplotlib: figures and subplots, labels, legends, saving) and 9.2 (plotting with pandas and seaborn).
2. **Exercise**: one 2×2 figure of the tips data: a histogram of `tip_pct`, a box plot of `tip_pct` by day, a scatter of bill vs tip coloured by `time`, and a bar chart of mean tip by party size. Label every axis, give the figure a title that states a finding, and save it to `work/s1/tips_overview.png` at 150 dpi.
3. **Good-chart rules:** label axes with units, put the point in the title ("Dinner tips are higher on weekends", not "Tips by day"), avoid 3-D and pie charts, and sort bars by value.
4. **Skim** PDA 11.1–11.3 and 11.6 (dates, time series, resampling). Then load `examples/spx.csv` with the dates as the index, resample to monthly closes with `.resample("ME").last()`, and plot them.

**Done when** your 2×2 figure follows every good-chart rule.

#### Unit S1.7: Checkpoint: clean, group and plot a messy CSV (2 h)

This is the same checkpoint as Module 5 of the full course. **Follow [Unit 5.8 of COURSE.md](COURSE.md#unit-58-module-5-checkpoint-clean-group-and-plot-a-messy-csv-2-h) exactly**: it has the data dictionary, the eight questions, the four plots and the hints. Generate the data from the repository root:

```bash
python checkpoints/module5/make_messy_sales.py
```

**You pass when** everything matches `messy_sales_answers.json` within 2 hours, with only the [pandas docs](https://pandas.pydata.org/docs/) open. If you don't pass, redo the units for the rules you got wrong, then try a fresh dataset in the buffer week:

```bash
python checkpoints/module5/make_messy_sales.py --seed 7
```

---

## Part 2: Linear algebra

**About 10 h, 5 units.**

**Why this matters:** machine learning runs on linear algebra. A dataset is a matrix, a regression fit is a projection, PCA is an eigenvector problem, and a neural network is a chain of matrix multiplications. You have no background here, so each unit builds a picture first (3Blue1Brown), then works small examples by hand, then in NumPy.

**Resources:** 3Blue1Brown's *Essence of Linear Algebra* (10–17 minutes per video), and HOML's free [`math_linear_algebra.ipynb`](https://github.com/ageron/handson-mlp/blob/main/math_linear_algebra.ipynb) notebook. Matrices here are written row by row, so [[0, −1], [1, 0]] has first row [0, −1].

Save your work in `work/s2/`.

#### Unit S2.1: Why linear algebra, and vectors (2 h)

1. **Why vectors?** Each row of a table is a vector, and so is a model's set of parameters. Fitting a model means searching that *parameter space* for the point with the smallest error. **Warm-up** (15 minutes): draw 1,000 heights from Normal(170, 8) and plot a density histogram. For a grid of (μ, σ) values, compute the sum of squared differences between the bar heights and the normal curve, and plot it as a heat map. The lowest point should be near (170, 8).
2. **Watch** 3Blue1Brown chapters 1 (Vectors), 2 (Linear combinations, span and basis vectors) and 9 (Dot products and duality).
3. **Work through** the *Vectors* part of `math_linear_algebra.ipynb`, typing the code.
4. **Get these straight:**
   - **Length** (norm, or modulus): |r| = √(r·r).
   - **Dot product**: r·s = Σ rᵢsᵢ = |r||s|cos θ. It's zero exactly when the vectors are at right angles (*orthogonal*).
   - The **scalar projection** of r onto s is r·s / |s|, and the **vector projection** is (r·s / s·s) s.
   - Vectors are **linearly independent** when none of them is a combination of the others. A **basis** is a set of linearly independent vectors that span the space. Test independence with `np.linalg.matrix_rank`.
   - **Changing basis with projections**: if the new basis vectors are orthogonal to each other, the new coordinate along bᵢ is v·bᵢ / bᵢ·bᵢ.
5. **Exercises**, pen and paper first, then checked in NumPy:
   1. For r = [3, −4] and s = [1, 2], find |r|, r·s, the angle between them, and the scalar and vector projections of r onto s.
   2. Show that [1, 1] and [1, −1] are orthogonal. Write v = [5, 1] in that basis using projections, and check that the coordinates rebuild v.
   3. Are [1, 2, 3], [4, 5, 6] and [7, 8, 9] linearly independent? If not, write one as a combination of the others.
   4. Write `cosine_similarity(a, b)`. Turn three short sentences into word-count vectors over a shared vocabulary, and compare each pair.

   <details>
   <summary>Check your answers</summary>

   1. |r| = 5, r·s = −5, the angle is about 116.6°, the scalar projection is −√5 ≈ −2.24, and the vector projection is [−1, −2].
   2. [1, 1]·[1, −1] = 0. The coordinates are 3 and 2, because 3·[1, 1] + 2·[1, −1] = [5, 1].
   3. No. The rank is 2, and [7, 8, 9] = 2·[4, 5, 6] − [1, 2, 3].

   </details>

**Done when** you can explain what a dot product of zero means, and change basis by projection.

#### Unit S2.2: Matrices: transformations, systems, inverses and determinants (2 h)

1. **Watch** 3Blue1Brown chapters 3 (Linear transformations and matrices), 4 (Matrix multiplication as composition), 6 (The determinant) and 7 (Inverse matrices, column space and null space). Use 1.25× speed if you like.
2. **Work through** the *Matrices* part of `math_linear_algebra.ipynb`, up to and including *Composing linear transformations*.
3. **Get these straight:**
   - A matrix is a transformation, and its columns show where the basis vectors land.
   - **Order matters**: applying A and then B is the matrix BA, which is usually different from AB.
   - **Gaussian elimination** solves Ax = b: subtract multiples of rows until there are zeros below the diagonal (*row echelon form*), then solve from the bottom up (*back-substitution*).
   - The **determinant** is the factor by which the transformation scales areas (or volumes). If it's 0, the matrix squashes space into fewer dimensions: it's **singular**, it has no inverse, and Ax = b has no unique solution.
   - In code, solve systems with `np.linalg.solve`, not `inv(A) @ b`. It's faster and more accurate.
4. **Exercises**:
   1. By hand: 3 coffees and 2 toasts cost $17, and 2 coffees and 4 toasts cost $18. What does each cost?
   2. By hand, using elimination: x + y + z = 6, 2y + 5z = −4, and 2x + 5y − z = 27.
   3. Write `gaussian_solve(A, b)`, with row swaps when a pivot is zero, and test it against `np.linalg.solve` on random 4×4 systems.
   4. Write the 2×2 matrices that rotate 90° anticlockwise, reflect in the x-axis, and shear (x, y) to (x + y, y). Apply each to the corners of a unit square and plot the results. Show that "rotate, then reflect" differs from "reflect, then rotate".
   5. Find the determinants of [[2, 1], [1, 3]] and [[1, 2], [2, 4]], and say what each does to areas. Try to invert the second and read the error.

   <details>
   <summary>Check your answers</summary>

   1. Coffee costs $4.00 and toast $2.50.
   2. x = 5, y = 3, z = −2.
   5. 5, so areas grow 5 times; and 0, so the plane collapses onto a line and there's no inverse.

   </details>

**Done when** `gaussian_solve` matches NumPy, and you can say what a zero determinant means geometrically.

#### Unit S2.3: Matrices as linear mappings: change of basis, orthogonality and projection (2 h)

1. **Watch** 3Blue1Brown chapters 8 (Nonsquare matrices) and 13 (Change of basis).
2. **Get these straight:**
   - If the columns of B are new basis vectors written in standard coordinates, then v(standard) = B · v(new) and v(new) = B⁻¹ · v(standard).
   - To apply a transformation R (described in standard coordinates) to a vector written in the new basis, use B⁻¹ R B. Read it right to left: translate in, transform, translate back.
   - An **orthogonal matrix** Q has orthonormal columns (unit length, at right angles). Then Qᵀ Q = I, so Q⁻¹ = Qᵀ, and Q preserves lengths and angles.
   - The **Gram–Schmidt process** turns linearly independent vectors into an orthonormal basis: take each vector in turn, subtract its projections onto the ones already done, and normalise what's left.
   - **Einstein summation** writes a matrix product as a sum over the repeated index: Cᵢₖ = Σⱼ AᵢⱼBⱼₖ. NumPy's `np.einsum("ij,jk->ik", A, B)` uses the same notation.
   - The matrix P = A(AᵀA)⁻¹Aᵀ projects any vector onto the space spanned by A's columns. **That's exactly what least-squares regression does**, which you'll use in Unit S3.6.
3. **Exercises**:
   1. Write `gram_schmidt(A)` that orthonormalises the columns of A. Check that `Q.T @ Q` is the identity, and compare with `np.linalg.qr` (columns may differ in sign).
   2. **Reflect points in a plane**: the plane through the origin spanned by [1, 1, 0] and [0, 1, 1]. Run `gram_schmidt` on those two vectors plus [0, 0, 1] to get an orthonormal basis E; its third column is perpendicular to the plane. In that basis the reflection is D = diag(1, 1, −1), so in standard coordinates it's T = E D Eᵀ. Check that points in the plane don't move and the normal vector flips.
   3. Use `np.einsum` for a matrix product and a trace, and check each against the usual NumPy function.
   4. **Regression as projection**: fit a line through (0, 6), (1, 0) and (2, 0). Build A from a column of ones and a column of x values, project y = [6, 0, 0] with P, and compare with `np.polyfit(x, y, 1)`.

   <details>
   <summary>Check your answers</summary>

   2. T = (1/3)·[[1, 2, −2], [2, 1, 2], [−2, 2, 1]], and the normal [1, −1, 1] maps to [−1, 1, −1].
   4. The projection is [5, 2, −1]: the fitted line y = 5 − 3x evaluated at x = 0, 1 and 2.

   </details>

**Done when** your reflection checks pass, and you can explain in one sentence why regression is a projection.

#### Unit S2.4: Eigenvalues, eigenvectors and PageRank (2 h)

1. **Watch** 3Blue1Brown chapters 14 (Eigenvectors and eigenvalues) and 15 (A quick trick for computing eigenvalues). Then work through the *Eigenvectors and eigenvalues* part of `math_linear_algebra.ipynb`.
2. **Get these straight:**
   - An **eigenvector** v of A only gets stretched: Av = λv, where λ is its **eigenvalue**.
   - By hand: solve the **characteristic polynomial** det(A − λI) = 0 for λ, then solve (A − λI)v = 0 for each λ.
   - A 90° rotation has no real eigenvectors, a shear has only one eigen-direction, and a uniform scaling makes every vector an eigenvector.
   - If A has enough independent eigenvectors, it's **diagonalisable**: A = C D C⁻¹, with eigenvectors in C's columns and eigenvalues in D. Then Aⁿ = C Dⁿ C⁻¹.
   - **Symmetric** matrices, such as covariance matrices, always have real eigenvalues and orthogonal eigenvectors. Use `np.linalg.eigh` for them.
3. **Exercises**:
   1. By hand, find the eigenvalues and eigenvectors of [[2, 1], [1, 2]]. Check with `np.linalg.eigh`.
   2. Raise the same matrix to the power 10 with `np.linalg.matrix_power`, and again with C D¹⁰ C⁻¹.
   3. Run `np.linalg.eig` on a 90° rotation and on the shear [[1, 1], [0, 1]], and explain what you get.
   4. **PageRank**: a page is important if important pages link to it. Five pages link like this: A → B, C; B → C; C → A; D → A, C, E; E → A, D. Build the 5×5 link matrix L, where column j splits page j's vote equally among its links. Start with r = [0.2] × 5 and repeat r ← 0.85·L·r + 0.15/5 until r stops changing (*power iteration*). Check that r is the eigenvector with eigenvalue 1 of M = 0.85·L + 0.15/5·(a 5×5 matrix of ones), scaled to sum to 1. Rank the pages.

   <details>
   <summary>Check your answers</summary>

   1. λ = 3 with eigenvector [1, 1], and λ = 1 with eigenvector [1, −1] (or any multiples).
   2. [[29525, 29524], [29524, 29525]].
   3. The rotation has the complex eigenvalues ±i, so no real direction stays on its own line. The shear has eigenvalue 1 twice but only one eigenvector direction, [1, 0].
   4. A ≈ 0.366, C ≈ 0.357, B ≈ 0.185, D ≈ 0.049 and E ≈ 0.044.

   </details>

**Done when** you can find a 2×2 eigen-decomposition by hand and explain why PageRank is an eigenvector problem.

#### Unit S2.5: PCA by hand, and the checkpoint (2 h)

1. **PCA by hand** (60 minutes). Read ISLP 12.2 (Principal Components Analysis) and watch StatQuest's *Principal Component Analysis (PCA), Step-by-Step*. Then:
   1. Generate 500 correlated 2-D points.
   2. Centre them, compute the covariance matrix, and run `np.linalg.eigh`.
   3. Sort the eigenvectors by eigenvalue, project the data onto them, and draw the principal axes on the scatter plot.
   4. Check against `sklearn.decomposition.PCA`: the components should match up to sign, and so should `explained_variance_ratio_`.
2. **Checkpoint** (60 minutes, closed book). This is [Unit 8.6 of COURSE.md](COURSE.md#unit-86-module-8-checkpoint-1-h), with Part B cut to the questions this edition covers:
   - **Part A** (30 minutes): all four hand calculations from Unit 8.6, checked in NumPy afterwards.
   - **Part B** (30 minutes): in `notes/ml_concepts.md`, answer Unit 8.6 Part B questions 1, 2 and 5 in 3–5 sentences each.

**You pass when** your hand calculations match NumPy and you can explain each answer aloud without notes.

---

## Part 3: Statistics

**About 22 h, 12 units.**

Your GRE maths means the formulas aren't the hard part. **What matters is interpreting results correctly**: what a p-value does and doesn't tell you, and what a confidence interval does and doesn't mean. Each unit is half concepts, half Python.

**Texts (both free):** [*Think Stats*, 3rd edition](https://allendowney.github.io/ThinkStats/) (**TS**; each chapter is a notebook, so do its exercises) and [*OpenIntro Statistics*, 4th edition](https://www.openintro.org/book/os/) (**OIS**; answers to odd-numbered exercises are at the back). Support: [StatQuest](https://www.youtube.com/@statquest) and [Seeing Theory](https://seeing-theory.brown.edu/).

**Habit: simulate to check.** Whenever you calculate a probability or standard error with a formula, check it with a NumPy simulation of 10,000–100,000 trials.

Save your work in `work/s3/`.

#### Unit S3.1: Descriptive statistics for exploring data (2 h)

1. **Read** TS chapter 1 (Exploratory Data Analysis) and chapter 2 (Distributions: frequency tables, outliers, effect size), and do the exercises.
2. **Learn the five-number summary** (minimum, Q1, median, Q3, maximum), the IQR, and how a box plot draws them, from OIS 2.1 (*Box plots, quartiles, and the median* and *Robust statistics*). Make box plots of birth weight for first babies and others. Explain why the median and IQR are *robust* to outliers when the mean and SD aren't.
3. **Read** TS chapter 3 (Probability Mass Functions) as far as the class size paradox. Write one paragraph in your log on why the class size paradox is a form of sampling bias.
4. **Spot misleading charts**: find one example each of a truncated y-axis, a 3-D or pie chart that distorts size, and a chart without context. Redraw one properly.

**Done when** you can explain when to report the median and IQR instead of the mean and SD.

#### Unit S3.2: Producing data and sampling (1.5 h)

1. **Read** OIS 1.3 (sampling: simple random, stratified and cluster samples; sources of bias) and 1.4 (experiments: randomisation, control groups, blocking, placebos and blinding).
2. **Get these straight:**
   - An **observational study** watches what people do; an **experiment** assigns the treatment. Only a **randomised controlled experiment** lets you conclude cause and effect, because randomisation balances the *confounders* (variables that affect both the treatment and the outcome) you didn't measure as well as the ones you did.
   - **Bias vs chance error**: chance error shrinks as the sample grows; bias, from a bad sampling method, doesn't.
3. **Simpson's paradox**: a comparison can reverse when you split the data by a confounder. In a study of kidney stone treatments:

   | | Small stones | Large stones | All |
   |---|---|---|---|
   | Treatment A | 81 / 87 | 192 / 263 | 273 / 350 |
   | Treatment B | 234 / 270 | 55 / 80 | 289 / 350 |

   Put the counts in a DataFrame and compute each success rate. Which treatment is better for small stones? For large stones? Overall? Explain the reversal using which patients got which treatment.

   <details>
   <summary>Check your answer</summary>

   A is better within each group (93.1% vs 86.7% for small stones; 73.0% vs 68.8% for large), but B looks better overall (82.6% vs 78.0%). Doctors gave A mostly to the harder, large-stone cases, so stone size confounds the overall comparison.

   </details>

4. **Simulate confounding**: make 10,000 people whose income drives both whether they turn on app notifications and how much they spend, with notifications having no effect. Show that notification users spend more anyway. Then assign notifications at random and show that the gap disappears.

**Done when** you can explain why randomisation, and not a big sample, is what justifies a causal claim.

#### Unit S3.3: Probability and Bayes' rule (2 h)

1. **Read** OIS 3.1 (disjoint outcomes, the addition rule, complements, independence) and 3.2 (conditional probability, contingency tables, the multiplication rule, tree diagrams, Bayes' theorem).
2. **Watch** StatQuest's videos on conditional probability and Bayes' theorem.
3. **Exercises.** Get each exact answer from the rules, then check it by simulation:
   1. **"At least one"**: the chance of at least one six in 4 rolls of a die, and of at least one double six in 24 rolls of two dice. Use the complement.
   2. **Enumerate**: list all 36 outcomes of two dice with `itertools.product`. Find P(sum is 7) and P(at least one six | sum is 10 or more).
   3. **Bayes and base rates**: a disease affects 1% of people. A test catches 95% of cases (*sensitivity*) and correctly clears 90% of healthy people (*specificity*). Someone tests positive: what's the chance they have the disease? Work it out with Bayes' rule, with a table of 10,000 imaginary people, and by simulation. Then a second independent test is also positive: what's the chance now?
   4. **Without replacement**: the chance of two aces from a shuffled deck, with and without putting the first card back. Check the "without" answer with `scipy.stats.hypergeom`.

   <details>
   <summary>Check your answers</summary>

   1. 1 − (5/6)⁴ ≈ 0.518, and 1 − (35/36)²⁴ ≈ 0.491.
   2. 6/36 = 1/6, and 5/6.
   3. About 8.8% after one positive test: 0.95 × 0.01 / (0.95 × 0.01 + 0.10 × 0.99). About 47.7% after two.
   4. (4/52)(3/51) ≈ 0.0045 without replacement, and (4/52)² ≈ 0.0059 with.

   </details>

4. **Write**, without formulas: why can a positive result from a "95% accurate" test still mean the disease is unlikely?

**Done when** you can do the disease example with a 10,000-person table, without Bayes' formula.

#### Unit S3.4: The normal approximation and the binomial distribution (2 h)

1. **Read** OIS 4.1 (normal distribution: Z-scores, tail areas, the 68-95-99.7 rule) and 4.3 (binomial distribution, including the normal approximation). Skim TS chapter 5 (binomial, Poisson, exponential, normal).
2. **Learn the `scipy.stats` interface.** Every distribution object has `.pmf`/`.pdf`, `.cdf`, `.sf` (1 − cdf), `.ppf` (the inverse of the cdf, for percentiles) and `.rvs` (random draws).
3. **Exercises.** Compute each answer exactly, then check it with `.rvs(size=100_000)`:
   1. P(X ≤ 3) for X ~ Binomial(10, 0.3).
   2. Heights ~ Normal(170, 8). Find the 90th percentile, and P(160 < X < 180).
   3. **Z-scores and 68-95-99.7**: standardise a real variable, such as the birth weights from TS, and check what fraction falls within 1, 2 and 3 SDs of the mean. If it isn't close to 68%, 95% and 99.7%, why not?
   4. **Is it normal?** Draw a normal probability plot with `scipy.stats.probplot` for a normal sample and a lognormal sample, and describe how they differ.
   5. **Normal approximation to the binomial**: for 100 fair coin flips, compare the exact P(60 or more heads) with the normal approximation, with and without the *continuity correction* (using 59.5 instead of 60). *Check: exact 0.0284, corrected 0.0287, uncorrected 0.0228.*

**Done when** you can choose between `.cdf`, `.sf` and `.ppf` for any question without trial and error.

#### Unit S3.5: Sampling distributions and the central limit theorem (2 h)

1. **Read** TS chapter 8 (Estimation: sampling distributions, standard error), plus the TS chapter 14 sections *Distribution of Sample Means*, *Central Limit Theorem* and *The Limits of the Central Limit Theorem*.
2. **Watch** StatQuest's *Standard Deviation vs Standard Error* and *The Central Limit Theorem*.
3. **Get these straight:**
   - A **parameter** describes the population (the true mean); a **statistic** is computed from a sample to estimate it (the sample mean).
   - **Three histograms**: the *population*, the *data* (your one sample), and the *sampling distribution* of a statistic across many possible samples. The CLT is about the third.
   - **The square root law**: for n independent draws with mean μ and SD σ, the sum has expected value nμ and standard error √n·σ. The average has expected value μ and standard error σ/√n. A percentage is an average of 0s and 1s, so the same rule gives its standard error.
   - The **law of large numbers** says the sample *average* settles down to μ. It doesn't say the *count* of heads gets closer to half the flips; that gap grows, roughly like √n.
   - **When the CLT applies**: sums and averages of many independent draws. With small samples from a skewed population, the normal approximation can be poor.
4. **Code**:
   1. Draw from an exponential population. For n = 2, 5, 30 and 100, simulate 10,000 sample means and plot their histograms. Check that the SD of the sample means ≈ σ/√n.
   2. Flip a fair coin 10,000 times. Plot the running *proportion* of heads, which settles at 0.5, and the running *gap* between heads and half the flips, which wanders further away.
   3. **Roulette**: a $1 bet on red wins $1 with probability 18/38 and loses $1 otherwise. Find the expected value and standard error of your net gain after 100 and after 10,000 bets, and check by simulation. What's the chance you're ahead after each? *Check: after 100 bets the expected value is −$5.26, the standard error is about $10, and you're ahead about 26% of the time.*

**Done when** you can explain the difference between a standard deviation and a standard error to someone who's never heard of either.

#### Unit S3.6: Regression (2.5 h)

1. **Read** TS chapter 7 (correlation, rank correlation, correlation and causation) and chapter 10 (Least Squares). Then OIS 8.1–8.4, including 8.3 on outliers and influential points. **Watch** StatQuest's *Linear Regression* and *R-squared*.
2. **Code**: fit the same line three ways: `np.polyfit`, `scipy.stats.linregress`, and `statsmodels.formula.api.ols("y ~ x", data=df).fit()`. In `.summary()`, find and explain the coefficient, standard error, t, P>|t|, the 95% CI and R². Plot residuals against fitted values. Then connect it to Unit S2.3: get the same coefficients with `np.linalg.lstsq`.
3. **Regression to the mean**: simulate 1,000 students whose score on each of two tests is their true ability plus fresh random luck. Take the top 10% on test 1: their average on test 2 is lower, even though nobody got worse. Believing the drop needs a cause is the **regression fallacy**.
4. **On the same scores**:
   - **Two regression lines**: regress test 2 on test 1, then test 1 on test 2. The slopes are r·s_y/s_x and r·s_x/s_y, so one isn't the other turned around.
   - **Prediction error**: for students in a narrow band of test 1 scores, test 2 scores spread around the line with an SD of about √(1 − r²)·s_y. Check this.
5. **When the line misleads**: simulate data whose spread grows with x and look at the fan-shaped residual plot; add one extreme point and see how far the slope moves.
6. **Multiple regression** (30 minutes). Read TS chapter 11 as far as control variables. With `seaborn.load_dataset("penguins").dropna()`, fit `body_mass_g ~ flipper_length_mm + C(species) + C(sex)` and write one sentence per coefficient, *with units*.

**Done when** you can read every number you used in the statsmodels summary aloud and say what it means.

#### Unit S3.7: Confidence intervals (1.5 h)

1. **Read** OIS 5.1–5.2 (point estimates; confidence intervals for a proportion) and OIS 7.1 (the t-distribution and confidence intervals for a mean). **Watch** StatQuest's *Confidence Intervals*.
2. **Get these straight:**
   - A 95% CI is *estimate ± critical value × SE*. For a proportion the critical value is 1.96. For a mean with an unknown population SD it comes from the **t-distribution** with n − 1 degrees of freedom, which has fatter tails than the normal to allow for estimating the SD.
   - "95%" describes the *method*: if you repeated the study many times, about 95% of the intervals would contain the true value. It doesn't mean there's a 95% chance that *this* interval contains it.
3. **Code**:
   1. A poll finds 520 of 1,000 voters support a policy. Compute the 95% CI for the proportion by hand, then with `statsmodels.stats.proportion.proportion_confint`. Can you say the majority supports it?
   2. Eight delivery times (minutes) are `[12.1, 14.3, 9.8, 11.5, 13.2, 10.9, 15.0, 12.7]`. Compute a 95% t-interval for the mean with `scipy.stats.t.ppf`, then compare it with the (wrong) interval that uses 1.96. Which is wider, and why?
   3. **What "95%" means**: draw 100 samples of size 25 from a known population, compute 100 CIs, plot them as horizontal lines, and count how many contain the true mean.

   <details>
   <summary>Check your answers</summary>

   1. 0.52 ± 1.96 × √(0.52 × 0.48 / 1000) ≈ (0.489, 0.551). No: the interval includes values below 0.5.
   2. Mean 12.44, SD 1.73, t* ≈ 2.365 with 7 degrees of freedom, so the CI is about (10.99, 13.89). The 1.96 version, (11.24, 13.64), is too narrow because it ignores the extra uncertainty of estimating the SD from only 8 values.

   </details>

4. **Write** two correct statements and two common incorrect statements about a 95% CI.

**Done when** your plot shows about 95 of 100 intervals covering the truth, and you can explain why.

#### Unit S3.8: Tests of significance (2 h)

1. **Read** OIS 5.3 (null and alternative hypotheses, p-values, α, Type I and II errors, statistical vs practical significance), OIS 7.2–7.3 (paired data and the difference of two means) and OIS 6.2 (difference of two proportions). **Watch** StatQuest's *Hypothesis Testing and The Null Hypothesis* and *p-values: What they are and how to interpret them*.
2. **Read** the [ASA Statement on p-Values](https://www.tandfonline.com/doi/full/10.1080/00031305.2016.1154108) and copy its six principles into your notes.
3. **Get these straight:** a **p-value** is the probability of seeing data at least as extreme as yours *if the null hypothesis were true*. It isn't the probability that the null is true, and a small one doesn't mean the effect is large or important.
4. **Code**:
   1. **A taste test.** A friend picks the right cola in 9 of 12 blind cups. The null hypothesis is that they're guessing (p = 0.5). Find the p-value with `scipy.stats.binomtest(9, 12, 0.5, alternative="greater")`, by adding up binomial probabilities, and by simulation. How many correct would they need for p < 0.05? *Check: p ≈ 0.073; they'd need 10 of 12 (p ≈ 0.019).*
   2. **Two proportions**: version B of a sign-up page converts 150 of 1,000 visitors, and version A converts 120 of 1,000. Run `statsmodels.stats.proportion.proportions_ztest`. Is the result significant at α = 0.05? Would you bet the business on it?
   3. **Paired vs unpaired**: eight people's resting heart rate before training is `[72, 80, 65, 90, 77, 85, 70, 68]` and after is `[70, 76, 66, 85, 74, 80, 69, 64]`. Run `scipy.stats.ttest_rel` (paired) and `scipy.stats.ttest_ind(equal_var=False)` (Welch's two-sample test). Why do they disagree so much, and which is right?
   4. Make a "which test when" cheat sheet in `notes/`: data type × number of groups × paired or not → test → SciPy function. You'll add to it in Units S3.10 and S3.11.

   <details>
   <summary>Check your answers</summary>

   2. z ≈ 1.96, p ≈ 0.050: just under 0.05. It's barely significant; a 3-point lift with an interval that almost reaches zero needs more data before a big decision.
   3. Paired: t ≈ 3.87, p ≈ 0.006. Welch: t ≈ 0.72, p ≈ 0.48. The paired test is right, because the same people were measured twice. Pairing removes the large differences *between* people, leaving the consistent average drop of about 2.9 beats per minute.

   </details>

**Done when** you can state what a p-value is in one sentence, and three things it isn't.

#### Unit S3.9: Resampling (1.5 h)

1. **Read** TS chapter 9 (Hypothesis Testing, which uses simulation and permutation). **Watch** StatQuest's *Bootstrapping Main Ideas*.
2. **Get these straight:**
   - **Monte Carlo** simulation estimates a probability by simulating the process many times; you've been doing it all along.
   - The **bootstrap** estimates a statistic's sampling distribution by resampling your data *with replacement*. It works because of the **plug-in principle**: treat the sample as a stand-in for the population.
   - A **nonparametric bootstrap** resamples the data. A **parametric bootstrap** fits a model (say, an exponential distribution) and simulates new samples from it.
   - A **permutation test** shuffles the group labels to see what differences you'd get if the groups were really the same.
3. **Code**:
   1. A bootstrap 95% CI for the **median** of a skewed sample with NumPy (10,000 resamples). Compare it with `scipy.stats.bootstrap`.
   2. For 40 exponential waiting times, get a 95% CI for the mean three ways: the CLT formula (x̄ ± 1.96·s/√n), a nonparametric bootstrap, and a parametric bootstrap. When would they disagree more?
   3. Write a permutation test for a difference in means by hand. Compare its p-value with `scipy.stats.permutation_test` and `scipy.stats.ttest_ind`.
   4. **Bootstrap a slope**: resample the (x, y) pairs from Unit S3.6 5,000 times, refit, and compare the 95% bootstrap interval with the statsmodels interval.

**Done when** you can explain why resampling with replacement mimics drawing new samples.

#### Unit S3.10: Analysis of categorical data (1.5 h)

1. **Read** OIS 6.3 (chi-square goodness of fit) and 6.4 (chi-square test for two-way tables).
2. **The three chi-square tests**, all built on χ² = Σ (observed − expected)² / expected:
   - **Goodness of fit** compares one categorical variable with claimed proportions.
   - **Homogeneity** and **independence** use the same calculation on a two-way table, but come from different designs. For homogeneity you sample separate groups (say, 200 customers from each of three stores) and ask whether one variable is distributed the same way in each. For independence you sample one group and classify everyone on two variables.
3. **Code**:
   1. A sweet maker says its bags are 24% blue, 20% orange, 16% green, 14% yellow, 13% red and 13% brown. Your bag of 200 has 40, 45, 30, 32, 28 and 25. Test the claim with `scipy.stats.chisquare`, then compute χ² by hand with NumPy.
   2. A survey classifies 300 customers by channel and satisfaction:

      | | Low | Medium | High |
      |---|---|---|---|
      | Online | 30 | 50 | 70 |
      | Store | 45 | 55 | 50 |

      Run `scipy.stats.chi2_contingency`. Print the expected counts, and say which cells drive the result. Is this a test of homogeneity or of independence?
   3. Write one business example each of homogeneity and independence, and add the three tests to your cheat sheet.

   <details>
   <summary>Check your answers</summary>

   1. χ² ≈ 2.85, p ≈ 0.72: no evidence against the claim.
   2. χ² ≈ 6.57 with 2 degrees of freedom, p ≈ 0.037. Every expected count is 37.5, 52.5 or 60, because both rows have 150 people. Online has more *High* (70 vs 60 expected) and fewer *Low* (30 vs 37.5). It's independence if you sampled 300 customers and recorded both variables; homogeneity if you sampled 150 from each channel on purpose.

   </details>

**Done when** you can compute an expected count by hand and say which design a two-way table came from.

#### Unit S3.11: One-way ANOVA and multiple comparisons (1.5 h)

1. **Read** OIS 7.5 (comparing many means with ANOVA, including multiple comparisons and the Bonferroni correction). **Watch** StatQuest's *False Discovery Rates*.
2. **One-way ANOVA by hand**: for the groups [23, 25, 28, 30, 24], [30, 32, 29, 35, 34] and [22, 20, 25, 23, 21], compute the between-group and within-group mean squares and F = MS(between) / MS(within). Check with `scipy.stats.f_oneway`, and explain why ANOVA tests *means* by comparing *variances*. *Check: F ≈ 19.6, p ≈ 0.0002.*
3. **Which groups differ?** A significant F says *some* means differ, not which. Run `scipy.stats.tukey_hsd` on the same groups, which compares every pair while keeping the overall error rate at 5%.

   <details>
   <summary>Check your answer</summary>

   The means are 26.0, 32.0 and 22.2. Group 2 differs from group 1 (p ≈ 0.007) and from group 3 (p ≈ 0.0001), but groups 1 and 3 don't differ significantly (p ≈ 0.079).

   </details>

4. **Multiple comparisons and data snooping**:
   1. If you run 20 independent tests at α = 0.05 and every null is true, what's the chance of at least one "significant" result? What threshold does Bonferroni use instead? *Check: 1 − 0.95²⁰ ≈ 0.64, and 0.05 / 20 = 0.0025.*
   2. Simulate 1,000 A/A tests (no real difference) and count the "significant" ones. Correct them with Bonferroni and Benjamini–Hochberg (which controls the *false discovery rate*) using `statsmodels.stats.multitest.multipletests`.
   3. **Data splitting**: make 200 rows with an outcome and 100 random features unrelated to it. Count the features "significantly" correlated with the outcome (expect about 5). Then pick the best features using the first 100 rows, and re-test them on the other 100. How many survive? This is why you explore on one part of the data and confirm on another, the same idea as a test set in machine learning.
5. **Write**: what's the difference between a *reproducible* result (same data and code, same answer) and a *replicable* one (new data, same effect)?

**Done when** you can explain why testing many things at once guarantees false positives, and name two fixes.

#### Unit S3.12: Statistics checkpoint (2 h)

This is [Unit 7.13 of COURSE.md](COURSE.md#unit-713-module-7-checkpoint-2-h), with the changes below because this edition skips logistic regression and model comparison.

- **Part A: explain it** (35 minutes, closed book). All eight questions, as written.
- **Part B: an A/B test** (45 minutes). All five steps, with the Cookie Cats dataset.
- **Part C: a short regression report** (40 minutes). With `insurance.csv`, fit `charges ~ age + bmi + children + C(smoker) + C(region)`. Interpret every coefficient in plain English, plot residuals against fitted values, and describe what the plot shows. (Stretch: refit with `np.log(charges)` and compare.)

**You pass when** Part A covers the key points of OIS and the ASA statement, Part B uses the right tests and interprets them correctly, and you can interpret every coefficient in Part C without notes.

---

## Part 4: SQL

**About 13 h, 7 units.**

You've used SQL before, so Part 4 moves fast through retrieval and spends its time on what's new: data modelling, changing data, cleaning text and dates, and profiling. It follows the same order as the preparation list: retrieving, filtering and calculating; subqueries and joins; then modifying and analysing. All of it uses **MySQL 8.4** with the **Sakila** sample database (a DVD rental store).

Save your work in `work/s4/`.

#### Unit S4.1: Retrieving, filtering, sorting and calculating (2 h)

1. **Check your setup.** Run `mysql -u root -p`, then `SELECT COUNT(*) FROM sakila.film;`, which should return 1000. If MySQL or Sakila is missing, follow steps 1–3 of [Unit 6.1 of COURSE.md](COURSE.md#unit-61-install-mysql-and-a-diagnostic-2-h).
2. **Diagnostic** (30 minutes): do one problem from each section of [LeetCode SQL 50](https://leetcode.com/studyplan/top-sql-50/), using MySQL. Wherever you stall shows you what to focus on. If the basics feel rusty, do [SQLBolt](https://sqlbolt.com/) lessons 1–12.
3. **Refresh**, writing one Sakila query for each:
   - `SELECT` with column aliases, `DISTINCT`, `LIMIT`, and `ORDER BY` on several columns.
   - `WHERE` with `AND`/`OR` (and brackets), `BETWEEN`, `IN`, `IS NULL`, and `LIKE` with the `%` and `_` wildcards.
   - Calculated fields: arithmetic, `ROUND`, and `CONCAT`.
   - Aggregates: `COUNT(*)` vs `COUNT(col)`, `SUM`, `AVG`, `MIN`, `MAX`, with `GROUP BY` and `HAVING`. Know why `WHERE` filters rows *before* grouping and `HAVING` filters groups *after*.
4. **Two habits from today on:** comment your SQL (`--` and `/* … */`) to say *why* a filter or join is there; and remember that SQL has *dialects*, so an example from the web written for PostgreSQL or SQL Server may need changes in MySQL.
5. **Drill**: LeetCode SQL 50 sections **Select**, **Basic Aggregate Functions** and **Sorting and Grouping**.

**Done when** you can explain the difference between `WHERE` and `HAVING`, and between `COUNT(*)` and `COUNT(col)`.

#### Unit S4.2: Relational databases, data models and ER diagrams (2 h)

1. **Learn the vocabulary**: entity, attribute, relationship, cardinality (1:1, 1:N, M:N), crow's-foot notation, primary/foreign/surrogate keys, and junction tables.
2. **Relational vs NoSQL.** Relational databases store tables with a fixed schema and query them with SQL. **NoSQL** databases trade some structure for scale or flexibility: document stores (MongoDB), key-value stores (Redis), wide-column stores (Cassandra) and graph databases (Neo4j). Write down one situation where each beats a relational database.
3. **Reverse-engineer Sakila** in MySQL Workbench (Database → Reverse Engineer). Find every 1:N relationship and the M:N junction tables (`film_actor`, `film_category`). Explain why `payment` references both `rental` and `customer`.
4. **Is the data enough?** Do step 4 of [Unit 6.2 of COURSE.md](COURSE.md#unit-62-data-modelling-and-er-diagrams-2-h): decide whether Sakila can answer each of four business questions before writing any SQL.
5. **Normalisation** (40 minutes). Watch Decomplexify's *Learn Database Normalization - 1NF, 2NF, 3NF, 4NF, 5NF* on YouTube, up to 3NF. Then do questions 1–5 of the exercise in [Unit 6.3 of COURSE.md](COURSE.md#unit-63-normalisation-2-h): find the key and dependencies in a flat orders table, and decompose it into 3NF.
6. **Design exercise**: draw an ER diagram for **course registration** with students, courses, instructors, terms, course *sections* (a course in a term with an instructor) and enrolments (a student in a section, with a grade). Label every relationship's cardinality and every key. Save it as `work/s4/registration_erd.png`.

**Done when** your ER diagram has no M:N relationship without a junction table, and you can explain what 3NF prevents.

#### Unit S4.3: Subqueries and joins (2 h)

1. **Refresh**:
   - Table aliases; inner, left, right, self and `CROSS` joins. **MySQL has no `FULL OUTER JOIN`**: build one from a `LEFT JOIN` `UNION` a `RIGHT JOIN`.
   - Subqueries: scalar, `IN`, `EXISTS` and correlated. CTEs with `WITH`.
   - `UNION` vs `UNION ALL`, and the `NOT IN`-with-NULLs trap.
   - **Subquery or join?** Often both work; write the clearer one. A correlated subquery can run once per row, which hurts on big tables.
   - **Check the row count after every join.** A join that multiplies rows unexpectedly is the most common SQL bug.
2. **On Sakila**, saved in `work/s4/joins.sql`:
   1. The top 10 customers by total payments, with names and emails.
   2. Films that have never been rented: once with `LEFT JOIN … IS NULL`, once with `NOT EXISTS`.
   3. Actors who appeared in more than 30 films.
   4. Revenue by store by month.
   5. Customers whose total spend is above the average customer's total (use a CTE).
   6. Overdue rentals: rentals kept longer than the film's `rental_duration`.
   7. Every store × every category with its number of rentals, showing 0 where there were none (`CROSS JOIN` for the grid, then `LEFT JOIN`).
   8. Every city with a customer *or* a store, flagged with which, using a full outer join built from `UNION`.
3. **Drill**: LeetCode SQL 50 sections **Basic Joins** and **Subqueries**.

**Done when** you can rewrite any `IN` subquery as a join and explain why `NOT IN` fails when the list contains a NULL.

#### Unit S4.4: Creating and modifying data (2 h)

1. **Implement your Unit S4.2 design** as `work/s4/registration.sql`: `CREATE DATABASE`, `CREATE TABLE` with sensible types (`INT`, `VARCHAR(n)`, `DECIMAL(10,2)`, `DATE`, `ENUM`), and `PRIMARY KEY`, `AUTO_INCREMENT`, `FOREIGN KEY … ON DELETE …`, `UNIQUE`, `NOT NULL` and `CHECK`.
2. **Insert** 5–10 rows per table, with a multi-row `INSERT … VALUES (…), (…)` at least once and `INSERT … SELECT` once. Then **try to break each constraint** (a duplicate email, an enrolment for a missing student, a grade out of range) and read each error.
3. **Change data safely.** Write an `UPDATE … WHERE` and a `DELETE … WHERE`, and run the same `WHERE` as a `SELECT` first to see which rows you'll hit. Then wrap them in a transaction: `START TRANSACTION; UPDATE …; ROLLBACK;`, check nothing changed, and repeat with `COMMIT`.
4. **Change structure** with `ALTER TABLE`: add a column, add an index, and rename a column. Make a **temporary table** with `CREATE TEMPORARY TABLE t AS SELECT …`, and note that it vanishes when you disconnect.
5. **Access control.** Create a read-only user with `CREATE USER` and `GRANT SELECT ON sakila.*`, log in as them, and check that `SELECT` works but `UPDATE` fails. Giving each person only the access they need is *least privilege*.
6. Run the whole script from the terminal to prove it builds from nothing:
   ```bash
   mysql -u root -p < work/s4/registration.sql
   ```

**Done when** the script builds cleanly on a fresh database, and you've seen every constraint reject bad data.

#### Unit S4.5: Text, dates, CASE, views and data profiling (2 h)

Do [Unit 6.6 of COURSE.md](COURSE.md#unit-66-text-dates-views-and-data-profiling-2-h) in full: text functions, date functions, views and temporary tables, seven exercises on Sakila, and the data-profiling checklist. Save your work in `work/s4/` instead of `work/m6/`. Two additions:

1. **`CASE WHEN`** appears in exercise 5. Before you start, write one query that labels films as `Short` (under 60 minutes), `Medium` (60–120) or `Long` (over 120) and counts each label.
2. **Data governance** means deciding who may see and change which data, and keeping it accurate and protected, especially personal data such as names and emails. Exercise 6 (a view without the `email` column) and the read-only user from Unit S4.4 are its two basic tools. Write two sentences in your notes on how each one helps.

**Done when** your profiling notes answer what a `NULL` `return_date` means, and whether any payment has no `rental_id`.

#### Unit S4.6: Window functions and SQL from Python (2 h)

Window functions aren't named on the preparation list, but almost every analytics interview tests them, and they finish the "analysing data" topic.

1. **Read** the [Mode SQL tutorial on window functions](https://mode.com/sql-tutorial/sql-window-functions/).
2. **Concepts**: `OVER (PARTITION BY … ORDER BY …)`; `ROW_NUMBER`, `RANK` and `DENSE_RANK`; `LAG` and `LEAD`; running totals.
3. **On Sakila**: rank films by rental count within each category and keep the top 3; monthly revenue with a running total and month-over-month % change (`LAG`).
4. **SQL from Python** (45 minutes). Read PDA 6.4. Connect with SQLAlchemy and PyMySQL, keeping the password **out of your code**. Set it in the terminal, then start Jupyter from that same terminal:
   ```bash
   export MITB_MYSQL_PASSWORD='your-password'
   ```
   ```python
   import os
   import pandas as pd
   from sqlalchemy import create_engine

   pwd = os.environ["MITB_MYSQL_PASSWORD"]   # never write the password in a file
   engine = create_engine(f"mysql+pymysql://root:{pwd}@localhost:3306/sakila")
   payments = pd.read_sql("SELECT * FROM payment", engine)
   ```
   Compute monthly revenue per store once in SQL and once in pandas from the raw `payment` table, and check they match with `pd.testing.assert_frame_equal`.

**Done when** both monthly-revenue results match exactly.

#### Unit S4.7: SQL checkpoint (1 h)

About 60 minutes, no searching. The MySQL manual is allowed.

1. **Modelling** (20 minutes). A gym chain has members, branches, trainers, class types, scheduled class *sessions* (a class type at a branch, at a time, with a trainer) and bookings (a member booking a session). Draw the ER diagram in 3NF, with every key and cardinality.
2. **Querying Sakila** (40 minutes):
   1. The top 5 categories by revenue.
   2. Customers with no rentals in the last 30 days of the data. Use `MAX(rental_date)` as "today".
   3. Each store's top 3 films by rental count.
   4. Actors who have never appeared in a *Horror* film.
   5. The share of all rentals on each day of the week, as a percentage.
   6. A view `v_customer_spend` with each customer's name and total paid, then the number of customers in three spending bands using `CASE`.

   Check at least two answers a second way, with a different query or with pandas.

**You pass when** the diagram is in 3NF and all six queries are correct. (Stretch: build the gym schema as a SQL script, as in the full course's Module 6 checkpoint.)

---

## Part 5: Final project

#### Unit S5.1: Sakila customers, end to end (2 h)

One small analysis that uses all four parts. Work in `work/s5/project.ipynb`, and finish with a Markdown summary.

1. **SQL → pandas** (30 minutes). Write one query, built with CTEs, that returns one row per customer: `store_id`, number of rentals, total paid, average days kept (`DATEDIFF(return_date, rental_date)`), and number of distinct categories rented. Load it with `pd.read_sql`. Check that the row count matches `SELECT COUNT(*) FROM customer`.
2. **Profile** (10 minutes): `.describe()`, missing values, and a histogram of total paid.
3. **Statistics** (45 minutes):
   1. Do store 1 and store 2 customers differ in total paid? Use Welch's t-test and a bootstrap 95% CI for the difference in means.
   2. Put customers into three spending bands with `qcut` and test whether band is independent of store, with `chi2_contingency`.
   3. Regress total paid on number of rentals and average days kept. Interpret both coefficients, with units.
4. **Linear algebra** (20 minutes): standardise the four numeric columns, run PCA by hand with `np.linalg.eigh` on their covariance matrix, and report how much variance the first component explains. Look at its weights: what does it seem to measure?
5. **Write it up** (15 minutes): five sentences for a store manager on what you found, how sure you are, and one thing the data can't tell you.

**Done when** the notebook runs top to bottom after a kernel restart, and the summary makes sense to someone who skips the code.

---

## After this edition

Use the buffer week first: redo any checkpoint you didn't pass, with fresh data where you can (`make_messy_sales.py --seed N`). Then, in order of payoff:

1. **[Module 10 of COURSE.md](COURSE.md#module-10-machine-learning-with-scikit-learn)** (machine learning with scikit-learn), starting with the statistical-learning half of [Unit 8.5](COURSE.md#unit-85-pca-by-hand-and-statistical-learning-concepts-2-h). It's the biggest gap this edition leaves.
2. **[Module 2](COURSE.md#module-2-oop-modules-and-regular-expressions)** (OOP and regex), which makes scikit-learn's code readable.
3. **[Module 9](COURSE.md#module-9-excel-decision-modelling)** (Excel decision modelling).
4. **[Module 3](COURSE.md#module-3-command-line-and-git)** (shell and Git), before your first group project.

---

## Progress tracker

Tick these off as you go: change `[ ]` to `[x]`.

**Part 1: Python data toolkit**
- [ ] S1.1 NumPy · [ ] S1.2 Selection · [ ] S1.3 Essentials + mini-checkpoint · [ ] S1.4 Cleaning + regex · [ ] S1.5 Merge and GroupBy · [ ] S1.6 Plots and dates
- [ ] **S1.7 checkpoint: messy sales**

**Part 2: Linear algebra**
- [ ] S2.1 Vectors · [ ] S2.2 Matrices · [ ] S2.3 Change of basis and projection · [ ] S2.4 Eigenvectors and PageRank
- [ ] **S2.5 PCA + checkpoint**

**Part 3: Statistics**
- [ ] S3.1 Descriptive · [ ] S3.2 Producing data · [ ] S3.3 Probability · [ ] S3.4 Normal and binomial · [ ] S3.5 Sampling distributions and CLT · [ ] S3.6 Regression
- [ ] S3.7 Confidence intervals · [ ] S3.8 Tests · [ ] S3.9 Resampling · [ ] S3.10 Categorical · [ ] S3.11 ANOVA and multiple comparisons
- [ ] **S3.12 checkpoint: concepts, A/B test, regression**

**Part 4: SQL**
- [ ] S4.1 Retrieving and filtering · [ ] S4.2 Data models · [ ] S4.3 Joins and subqueries · [ ] S4.4 Modifying data · [ ] S4.5 Text, dates, views, profiling · [ ] S4.6 Windows and Python
- [ ] **S4.7 checkpoint: gym ERD + Sakila**

**Part 5**
- [ ] **S5.1 final project**
