# Question Difficulty & Cognitive Complexity Framework

This document outlines the multidimensional difficulty framework used to analyze and score questions. It is designed based on psychometric assessment standards and is compliant with CBSE and JEE paper-setting guidelines.

---

## 🧠 Core Methodology

Instead of subjective evaluation, difficulty is modeled as a function of multiple cognitive and structural signals:

$$\text{Difficulty}(Q) = f(C, S, B, L, T, D)$$

Where:
*   **$C$ (Concept Count)**: Number of overlapping syllabus concepts required.
*   **$S$ (Reasoning Steps)**: The number of logical operations or derivation steps needed to solve.
*   **$B$ (Bloom's Cognitive Level)**: Semantic level in Bloom's Taxonomy.
*   **$L$ (Linguistic/Representational Complexity)**: Sentence depth, symbol density ($\Sigma$, $\int$, $\rightarrow$), and reading grade level.
*   **$T$ (Estimated Solve Time)**: Expected time to solve under standard exam conditions.
*   **$D$ (Distractor Strength / Traps)**: Pedagogical complexity of incorrect MCQ options.

---

## 📈 Scoring Breakdowns & Signals

### Signal 1: Concept Count ($C$)
Analyzes the question text against a syllabus graph to count distinct concepts.
*   **1 Concept**: $10$ points
*   **2 Concepts**: $18$ points
*   **3+ Concepts**: $25$ points (maximum weight)

### Signal 2: Reasoning Steps ($S$)
Based on Cognitive Load Theory. Measured by counting logical transitions (e.g., transitions or steps like "then", "differentiate", "solve").
*   **1 Step**: $5$ points
*   **2–3 Steps**: $14$ points
*   **4+ Steps**: $20$ points (maximum weight)

### Signal 3: Bloom's Taxonomy Level ($B$)
Determined via semantic classification of active verbs:
*   **Remember**: $5$ points
*   **Understand**: $8$ points
*   **Apply**: $12$ points
*   **Analyze**: $16$ points
*   **Evaluate**: $18$ points
*   **Create**: $20$ points (maximum weight)

### Signal 4: Linguistic / Representational Complexity ($L$)
Evaluated using reading ease scales (Flesch-Kincaid Grade level):
*   **Grade $\le$ 7**: $4$ points
*   **Grade 8–10**: $7$ points
*   **Grade > 10**: $10$ points (maximum weight)

### Signal 5: Distractor Strength ($D$) [For MCQs]
Evaluated by examining how close distractors are to common student misconceptions.
*   **Weak distractors (shallow / simple options)**: $0$ points
*   **Moderate distractors**: $8$ points
*   **Strong distractors (complex misconceptions / error paths)**: $15$ points (maximum weight)

### Signal 6: Estimated Time to Solve ($T$)
Expected duration based on standard exam timing parameters:
*   **< 1 min (Easy)**: $3$ points
*   **2–3 min (Medium)**: $7$ points
*   **4–6 min (Hard)**: $10$ points (maximum weight)

---

## 📊 Score Classification Thresholds

The sum of all individual signal scores ($Max = 120$ points) is normalized to a scale of $0\text{ to }100$ points:

| Normalized Score Range | Difficulty Classification |
| :--- | :--- |
| **$0 \le \text{Score} \le 35$** | 🟢 **Easy (Foundation Level)** |
| **$36 \le \text{Score} \le 65$** | 🟡 **Medium (Application Level)** |
| **$66 \le \text{Score} \le 100$** | 🔴 **Hard (Advanced Analytical Level)** |

---

## 🏫 Complexity Characteristics

### Low Complexity (Easy / Foundation)
*   **Thinking Process**: Recall $\rightarrow$ Identify $\rightarrow$ Answer.
*   **Characteristics**: Based on one concept, straightforward language, no combinations of multiple syllabus chapters, no mathematical tricks.

### Medium Complexity (Medium / Application)
*   **Thinking Process**: Understand $\rightarrow$ Apply $\rightarrow$ Solve.
*   **Characteristics**: Requires 2–3 logical steps, may involve real-life scenarios, applies a core concept creatively, requires active calculations or multi-step reasoning.

### High Complexity (Hard / Advanced)
*   **Thinking Process**: Analyze $\rightarrow$ Connect Concepts $\rightarrow$ Reason $\rightarrow$ Conclude.
*   **Characteristics**: Combines multiple distinct concepts (often across chapters), requires interpretation rather than formula recall, includes constraints/indirect information, time-consuming and mentally demanding. Used by exam boards for top-tier rank filtering.
