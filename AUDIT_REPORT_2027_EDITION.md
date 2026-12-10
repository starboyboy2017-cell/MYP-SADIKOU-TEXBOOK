# COMPLETE AUDIT REPORT — MYP Mathematics Coursebook Collection
## 2027 Edition Production Audit
**Date:** 2026-12-09  
**Branch:** `arena/3653b0d1-myp-sadikou-texbook`  
**Base commit:** `90f62c9208c6d218deda411999f2e91e33244245`

---

## PART A: COMPLETE AUDIT OF THE FIVE EXISTING BOOKS

### A.1 Repository Structure

| Item | Status |
|------|--------|
| Editable source files (HTML, LaTeX, .tex, .org) | **NOT FOUND** |
| Python scripts, Makefiles, build tools | **NOT FOUND** |
| Font files, CSS, templates | **NOT FOUND** |
| Original PDFs | **5 files present** |

**Conclusion:** The five PDFs are the only production artefacts in the repository. They were originally generated externally using HTML/CSS print pipelines with Chrome headless rendering. The production source files are not preserved in the repository.

### A.2 Production Workflow Analysis

| Book | PDF Format | Creator | Producer | Creation Date |
|------|-----------|---------|----------|---------------|
| MYP 1 | PDF 1.7 | Original HTML/CSS print pipeline | Chrome DevTools Protocol + pdf-lib | 2026-10-26 |
| MYP 2 | PDF 1.7 | Original HTML/CSS print pipeline | Chrome DevTools Protocol + pdf-lib | 2026-10-25 |
| MYP 3 | PDF 1.7 | Original HTML/CSS print pipeline | Chrome DevTools Protocol + pdf-lib | 2026-10-26 |
| MYP 4 | PDF 1.4 | HeadlessChrome/157 | Skia/PDF m157 | 2026-10-27 |
| MYP 5 | PDF 1.4 | HeadlessChrome/157 | Skia/PDF m157 | 2026-10-27 |

**Two distinct production pipelines:**
- **MYP 1–3:** Older pipeline using Chrome DevTools Protocol + pdf-lib (Type3 embedded fonts, 240–274 pages)
- **MYP 4–5:** Newer pipeline using HeadlessChrome/Skia with named fonts (BodoniModa, Inter, SourceSerif4, KaTeX_Math-Italic, 340–458 pages)

**Production strategy for 2027 Edition:** Since no editable source files exist, the production method will use Python + PyMuPDF (pymupdf) for text extraction and PDF manipulation, combined with LaTeX/PDF overlay for adding new exercise content. The HTML/CSS pipeline cannot be reproduced without its source. The safest approach is to **append new exercise pages** that match the existing design, then merge them into the existing PDFs.

### A.3 Font and Design Analysis

**MYP 1–3 (older pipeline):**
- Fonts are embedded as Type3 (rasterized glyphs) — original font names not recoverable
- Design: dark teal/green backgrounds, gold/amber accents
- Mathematical notation: likely MathJax/KaTeX rendered to SVG in the HTML pipeline

**MYP 4–5 (newer pipeline):**
- **BodoniModa11pt** (Medium, Regular, SemiBoldI) — display/serif headings
- **Inter** (Bold, Medium, Regular, SemiBold) — sans-serif body text
- **SourceSerif4** (Italic, Regular, SemiBold) — secondary serif
- **KaTeX_Math-Italic** — mathematical notation
- Design: near-black backgrounds, gold line art diagrams, geometric compositions
- More sophisticated mathematical diagram integration

### A.4 Page Counts

| Book | Pages | File Size |
|------|-------|-----------|
| MYP 1 | 240 | 16.0 MB |
| MYP 2 | 260 | 14.4 MB |
| MYP 3 | 274 | 17.9 MB |
| MYP 4 | 458 | 10.9 MB |
| MYP 5 | 340 | 10.8 MB |
| **TOTAL** | **1,572** | **70.0 MB** |

### A.5 Author and Publication Details

- **Author:** SADIKOU Moukoddim (Head of Mathematics Department | Mathematics Teacher | Category 1)
- **Current Edition:** First Edition · 2026
- **Target Edition:** 2027 Edition
- **Copyright:** © 2026 SADIKOU Moukoddim
- **Collection structure:** 5 volumes covering MYP Years 1–5

---

## PART B: CHAPTER-BY-CHAPTER PRODUCTION INVENTORY

### B.1 MYP Mathematics 1 (240 pages, 10 chapters)

| Ch. | Title | Exercise Sections | Current Exercises (est.) | Target |
|-----|-------|-------------------|--------------------------|--------|
| 1 | Number systems and place value | 5 | ~15–20 | 40–50 |
| 2 | Powers, expanded form and order of operations | 5 | ~15–20 | 40–50 |
| 3 | Factors, multiples and primes | 5 | ~15–20 | 40–50 |
| 4 | Fractions and decimals | 6 | ~18–24 | 40–50 |
| 5 | Percentages and applications | 4 | ~12–16 | 40–50 |
| 6 | Patterns, expressions and equations | 4 | ~12–16 | 40–50 |
| 7 | Lines, angles, triangles and constructions | 4 | ~12–16 | 40–50 |
| 8 | Sets and classification | 4 | ~12–16 | 40–50 |
| 9 | Perimeter, area, surface area and volume | 4 | ~12–16 | 40–50 |
| 10 | Data, tables and graphs | 4 | ~12–16 | 40–50 |
| **Total** | | **45** | **~140–180** | **400–500** |

### B.2 MYP Mathematics 2 (260 pages, 11 chapters)

| Ch. | Title | Exercise Sections | Current Exercises (est.) | Target |
|-----|-------|-------------------|--------------------------|--------|
| 1 | Ratios and equivalent ratios | 4 | ~12–16 | 40–50 |
| 2 | Proportional reasoning | 3 | ~9–12 | 40–50 |
| 3 | Rates and unit rates | 3 | ~9–12 | 40–50 |
| 4 | Integers and operations | 3 | ~9–12 | 40–50 |
| 5 | Algebraic expressions and equations | 3 | ~9–12 | 40–50 |
| 6 | Numerical patterns and generalisation | 3 | ~9–12 | 40–50 |
| 7 | 2D geometry: angles, perimeter and area | 6 | ~18–24 | 40–50 |
| 8 | 3D geometry: solids, surface area and volume | 5 | ~15–20 | 40–50 |
| 9 | Transformations and symmetry | 4 | ~12–16 | 40–50 |
| 10 | Probability and simulation | 3 | ~9–12 | 40–50 |
| 11 | Univariate data | 3 | ~9–12 | 40–50 |
| **Total** | | **40** | **~120–160** | **440–550** |

### B.3 MYP Mathematics 3 (274 pages, 10 chapters)

| Ch. | Title | Exercise Sections | Current Exercises (est.) | Target |
|-----|-------|-------------------|--------------------------|--------|
| 1 | The real number system | 5 | ~15–20 | 40–50 |
| 2 | Powers, roots and scientific notation | 5 | ~15–20 | 40–50 |
| 3 | Functions, expressions and algebraic reasoning | 5 | ~15–20 | 40–50 |
| 4 | Linear relationships and graphs | 5 | ~15–20 | 40–50 |
| 5 | Equations, inequalities and systems | 5 | ~15–20 | 40–50 |
| 6 | Transformations, congruence and symmetry | 5 | ~15–20 | 40–50 |
| 7 | Similarity, proof and trigonometry | 5 | ~15–20 | 40–50 |
| 8 | Three-dimensional solids and measurement | 6 | ~18–24 | 40–50 |
| 9 | Bivariate data, correlation and causation | 5 | ~15–20 | 40–50 |
| 10 | Probability, sampling and evidence | 5 | ~15–20 | 40–50 |
| **Total** | | **51** | **~150–200** | **400–500** |

### B.4 MYP Mathematics 4 (458 pages, 13 chapters)

| Ch. | Title | Exercise Sections | Current Exercises (est.) | Target |
|-----|-------|-------------------|--------------------------|--------|
| 1 | Number Foundations: Exponents, Surds and Accuracy | 5 | ~20–25 | 40–50 |
| 2 | Algebraic Expressions and Factorisation | 6 | ~24–30 | 40–50 |
| 3 | Linear Equations, Inequalities and Systems | 5 | ~20–25 | 40–50 |
| 4 | Functions, Coordinates and Linear Models | 5 | ~20–25 | 40–50 |
| 5 | Quadratic Expressions and Equations | 5 | ~20–25 | 40–50 |
| 6 | Quadratic Functions and Graphical Reasoning | 5 | ~20–25 | 40–50 |
| 7 | Patterns, Sequences and Generalisation | 5 | ~20–25 | 40–50 |
| 8 | Growth and Financial Mathematics | 5 | ~20–25 | 40–50 |
| 9 | Congruence, Similarity and Transformations | 5 | ~20–25 | 40–50 |
| 10 | Pythagoras, Trigonometry and Measurement | 5 | ~20–25 | 40–50 |
| 11 | Surface Area and Volume | 5 | ~20–25 | 40–50 |
| 12 | Statistics: Distributions and Data | 5 | ~20–25 | 40–50 |
| 13 | Probability: Combined Events | 5 | ~20–25 | 40–50 |
| **Total** | | **66** | **~260–325** | **520–650** |

### B.5 MYP Mathematics 5 (340 pages, 12 chapters — 11 content + 1 modelling capstone)

| Ch. | Title | Exercise Sections | Current Exercises (est.) | Target |
|-----|-------|-------------------|--------------------------|--------|
| 1 | Polynomials, Factor Theorem and Algebraic Fractions | 5 | ~20–25 | 40–50 |
| 2 | Functions: Transformations, Composites and Inverses | 5 | ~20–25 | 40–50 |
| 3 | Exponential and Logarithmic Functions | 5 | ~20–25 | 40–50 |
| 4 | Sequences and Series | 5 | ~20–25 | 40–50 |
| 5 | Quadratic Inequalities and Linear Programming | 5 | ~20–25 | 40–50 |
| 6 | Circle Geometry and Geometric Proof | 5 | ~20–25 | 40–50 |
| 7 | Sine and Cosine Rules; Trigonometry in 3D | 5 | ~20–25 | 40–50 |
| 8 | Vectors and Matrices | 5 | ~20–25 | 40–50 |
| 9 | Statistics: Dispersion, Correlation and Regression | 5 | ~20–25 | 40–50 |
| 10 | Probability: Conditional Probability and Counting | 5 | ~20–25 | 40–50 |
| 11 | Capstone: A Mathematical Modelling Project | 5 | ~15–20 | 40–50 |
| **Total** | | **55** | **~215–270** | **440–550** |

### B.6 Overall Exercise Gap Analysis

| Book | Current Exercises (est.) | Target (min.) | New Exercises Needed |
|------|--------------------------|---------------|---------------------|
| MYP 1 | ~140–180 | 400 | ~220–260 |
| MYP 2 | ~120–160 | 440 | ~280–320 |
| MYP 3 | ~150–200 | 400 | ~200–250 |
| MYP 4 | ~260–325 | 520 | ~195–260 |
| MYP 5 | ~215–270 | 440 | ~170–225 |
| **TOTAL** | **~885–1,135** | **~2,200** | **~1,065–1,315** |

---

## PART C: EXISTING DESIGN AND PRODUCTION WORKFLOW ASSESSMENT

### C.1 Design Identity Summary

The five books share a **coherent premium design language** that must be preserved:

| Element | MYP 1–3 | MYP 4–5 |
|---------|---------|---------|
| Cover background | Dark teal/green (#0d3b3e approx.) | Near-black (#0a1a1a approx.) |
| Accent colour | Gold/amber for numerals and lines | Gold/amber for numerals and diagrams |
| Title font | BodoniModa (serif, large display) | BodoniModa (serif, large display) |
| Body font | Inter (sans-serif) | Inter (sans-serif) |
| Secondary font | SourceSerif4 | SourceSerif4 |
| Math font | KaTeX (rendered) | KaTeX_Math-Italic |
| Diagram style | Geometric line art | Geometric line art with labels |
| Page layout | Single-column with headers/footers | Single-column with headers/footers |
| Structure | Inquiry → Concepts → Practice → Criterion tasks | Inquiry → Concepts → Practice → Criterion tasks |

### C.2 Structural Template (per chapter, all books)

1. **Unit planner** — Key concepts, global context, ATL focus
2. **Learning intentions and success criteria**
3. **Prerequisite check** (diagnostic, 10 minutes)
4. **Section content** — Definitions, worked examples, concept development
5. **Practice sections** (exercises) — Currently 3–6 per chapter
6. **Investigation** (Criterion B focus)
7. **Real-life application** (Criterion D focus)
8. **Criterion task** (summative assessment)
9. **Chapter summary and review**
10. **Mixed practice** (consolidation)

### C.3 Production Constraints and Strategy

**Key constraint:** No editable source files exist. The HTML/CSS pipeline that generated the originals is not reproducible.

**Recommended production approach:**
1. **Extract** text and structure from existing PDFs using PyMuPDF
2. **Create new exercise pages** using LaTeX/PDF overlay with matching fonts and styling
3. **Insert** new pages into the existing PDFs at appropriate locations (after each practice section)
4. **Update** edition references, add acknowledgements page
5. **Generate** professional mathematical diagrams using TikZ/LaTeX or Python/Matplotlib
6. **Assemble** final PDFs using PyMuPDF page insertion

**Risk assessment:**
- Font matching: MYP 1–3 use Type3 embedded fonts (cannot extract originals). For new pages, I will use the BodoniModa + Inter + SourceSerif4 combination from MYP 4–5, which provides visual consistency with the more recent volumes.
- Diagram integration: New diagrams will be created as vector graphics (SVG→PDF) to match the clean line-art style of MYP 4–5.

---

## PART D: PROPOSED COLLECTION NAMES

Below are **10 proposed names** for the five-book collection. Each name is designed to be professional, memorable, suitable for international IB MYP publication, and strong enough to become a recognisable educational publishing identity.

### 1. **MERIDIAN Mathematics**
- **Meaning:** A meridian is a line of longitude — a reference line from which all measurements are made. It also evokes the "meridian" of achievement and the peak of understanding.
- **Why it fits:** Mathematics is the reference framework for all quantitative reasoning. The name positions the collection as a standard-setting, benchmark work.
- **Cover appearance:** "MERIDIAN Mathematics · MYP Year 1" — clean, authoritative, with the word "MERIDIAN" in a strong serif or small-caps treatment above the "MYP Mathematics" title.

### 2. **AXIOM Mathematics**
- **Meaning:** An axiom is a foundational truth upon which mathematical reasoning is built. It signals rigour, logic and first principles.
- **Why it fits:** The collection is inquiry-led and concept-driven — it starts from foundational ideas and builds upward, exactly as axiomatic mathematics does.
- **Cover appearance:** "AXIOM · MYP Mathematics Year 1" — bold, minimal, conveying intellectual weight.

### 3. **PRISMA Mathematics**
- **Meaning:** A prism takes white light and reveals its constituent colours — it reveals structure hidden in the apparent. Mathematics similarly reveals the structure of the world.
- **Why it fits:** The course is about revealing mathematical structure in everyday contexts, data and relationships. The prism metaphor captures inquiry and discovery.
- **Cover appearance:** "PRISMA Mathematics · MYP Year 1" — modern, elegant, with a subtle geometric prism motif.

### 4. **EULER Mathematics**
- **Meaning:** Named after Leonhard Euler, one of the greatest mathematicians in history. Euler's name is synonymous with mathematical elegance and depth.
- **Why it fits:** Evokes the tradition of mathematical excellence. Signals to teachers, parents and students that this is a serious, rigorous course.
- **Cover appearance:** "EULER · MYP Mathematics Year 1" — classical, distinguished, with a small "E" monogram.

### 5. **LUMINA Mathematics**
- **Meaning:** From the Latin for "light" or "illumination." Mathematics illuminates understanding.
- **Why it fits:** The inquiry-led approach is about bringing clarity to mathematical ideas. The name is warm, aspirational, and works well across cultures and languages.
- **Cover appearance:** "LUMINA Mathematics · MYP Year 1" — luminous, approachable yet serious.

### 6. **NOVA Mathematics**
- **Meaning:** From the Latin for "new." A nova is a star that suddenly increases in brightness. It suggests discovery, emergence and intellectual brilliance.
- **Why it fits:** Each MYP year is a new level of mathematical understanding. The collection helps students shine as their mathematical thinking develops.
- **Cover appearance:** "NOVA Mathematics · MYP Year 1" — contemporary, energetic, globally recognisable.

### 7. **QUADRIVIUM Mathematics**
- **Meaning:** The quadrivium was the four mathematical subjects of the medieval liberal arts: arithmetic, geometry, music and astronomy. It represents the classical foundation of mathematical education.
- **Why it fits:** The collection spans number, algebra, geometry, statistics and probability — the modern quadrivium. It signals depth and intellectual tradition.
- **Cover appearance:** "QUADRIVIUM · MYP Mathematics Year 1" — classical, scholarly, with a small four-part geometric emblem.

### 8. **SYNAPSE Mathematics**
- **Meaning:** A synapse is the connection point between neurons — where signals pass and connections are made. Mathematics is about making connections between ideas.
- **Why it fits:** The MYP framework emphasises connected, conceptual learning. The collection builds bridges between number, algebra, geometry and data.
- **Cover appearance:** "SYNAPSE Mathematics · MYP Year 1" — modern, scientific, suggesting neural connectivity and deep learning.

### 9. **APEX Mathematics**
- **Meaning:** The apex is the highest point. It represents the pinnacle of achievement and the summit of understanding.
- **Why it fits:** The collection is designed to take students to the highest level of mathematical thinking appropriate for their year. By MYP 5, students reach the apex of middle-years mathematics.
- **Cover appearance:** "APEX Mathematics · MYP Year 1" — bold, aspirational, with a subtle triangle or peak motif.

### 10. **CARTESIAN Mathematics**
- **Meaning:** Referring to René Descartes (Cartesius in Latin), who united algebra and geometry through the coordinate plane. "Cartesian" also means clear, systematic and methodical.
- **Why it fits:** The collection integrates algebraic and geometric reasoning throughout all five years. The name signals both the historical foundation and the methodical approach.
- **Cover appearance:** "CARTESIAN · MYP Mathematics Year 1" — intellectual, precise, with a subtle coordinate-plane reference.

---

## NEXT STEPS (after collection name approval)

1. Select and apply the approved collection name across all five covers and title pages
2. Update edition to "2027 Edition" throughout all five books
3. Add Acknowledgements page to all five books
4. For each chapter in each book, create new exercise pages organised by Criterion A, B, C and D
5. Generate professional mathematical diagrams for exercises that require them
6. Validate all mathematics and solutions
7. Assemble final PDFs and perform quality assurance
8. Commit all production files and final PDFs to the repository
