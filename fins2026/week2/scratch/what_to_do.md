# Week 2 Study Guide: What To Do

Week 2 is the **plotting and narrative week**. You will learn how to turn
raw data into publication-quality figures and weave them into a coherent
macro story. There are four figure surfaces plus one simple Streamlit app.

---

## Phase 0: Read The Foundation Docs

Start by reading these files **in order**. They explain the rules and
contracts that apply all week.

| Order | File | What It Teaches |
|-------|------|-----------------|
| 1 | `README.md` | Overview of the week: what you build, the four figure surfaces, the core ideas (transformations, mixed-frequency, narrative structure) |
| 2 | `FIGURE_RUBRIC.md` | The four standards every figure must meet (caption, units, source, sample window). Read this before you look at any figure code. |
| 3 | `BEGINNER_PLOTTING.md` | The one-series beginner on-ramp. Start here if you have never plotted in Python. Three steps: build CSV, draw plain Matplotlib line, upgrade to FT-style. |
| 4 | `DATA_GUIDE.md` | All the datasets used this week: synthetic daily prices, FRED daily/monthly, world-bank annual, Australia macro mixed-frequency. Explains the frozen dates and timing contracts. |
| 5 | `FIGURE_GALLERY.md` | A catalog of every figure in the week, grouped by surface (beginner, style gallery, FRED story, Australia story). Read this to see what exists before you run any scripts. |
| 6 | `FRED_STAGE1_DDF.md` | The U.S. Data Factory Floor Station 1 walkthrough. Explains the Stage 1 long table with `reference_date`, `release_date`, `observable_month_end`. |
| 7 | `STAGE1_DDF.md` | The Australia Station 1 walkthrough. Same DDF logic but for official RBA/ABS data with explicit release lags. |
| 8 | `NARRATIVE_BRIEF.md` | The five-figure, six-paragraph narrative structure. Read this before you build figures so you know what the final deliverable looks like. |
| 9 | `WORKSHOP.md` | The suggested workshop flow. Use this as your master checklist. |
| 10 | `APP_LAB.md` and `APP_AUDIT.md` | Guides for the Streamlit app. Read after you finish the figure packs. |

---

## Phase 1: Verify Your Setup

Your repo `.venv` must be ready before you run anything.

**Open a terminal in the repo root** and run:

```powershell
.\.venv\Scripts\python.exe -c "import pandas, matplotlib, numpy; print('ready')"
```

If that prints `ready`, you are set. If it fails, run:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt -r requirements-dev.txt
```

---

## Phase 2: Run The Beginner Plotting Ladder

This is the on-ramp. Even if you know plotting, run these three scripts
**in order** to see how the repo works.

**Step A** -- Generate the synthetic dataset:

```powershell
.\.venv\Scripts\python.exe fins2026\week2\scripts\make_beginner_synthetic_prices.py
```

Open the output file at `results/data/week2_beginner_synthetic_prices.csv`.
Notice it has three columns: `date`, `ticker`, `price`. This is a tidy
dataframe.

**Step B** -- Draw a plain Matplotlib line chart:

```powershell
.\.venv\Scripts\python.exe fins2026\week2\scripts\make_beginner_simple_time_series.py
```

Look at the output in `results/figures/beginner_plotting/week2_beginner_simple_time_series.png`.
Check: does it have a title? Axis labels? A readable date axis?

**Step C** -- Upgrade to FT-style:

```powershell
.\.venv\Scripts\python.exe fins2026\week2\scripts\make_beginner_ft_time_series.py
```

Compare `week2_beginner_ft_time_series.png` with the plain version. Notice
the cleaner fonts, the caption sidecar (`.caption.md`), and the PDF export.

**What you should learn from Phase 2:**

- One tidy dataframe feeds one clean chart.
- Every report-ready figure needs a caption, units, source, and sample window.
- The FT-style helper (`fintools.figures`) handles export formatting so you
  can focus on the story.

---

## Phase 3: Explore The Datasets

Understand the data before you build the big figure packs.

Run the data description script:

```powershell
.\.venv\Scripts\python.exe fins2026\week2\scripts\describe_week2_data.py
```

This prints an overview of every public dataset used this week. It shows
column names, date ranges, frequencies, and source info.

**Key insight:** Week 2 uses multiple frequencies (daily, monthly, quarterly,
annual) on purpose. You must choose the right unit of analysis before you
draw the figure.

---

## Phase 4: Run The FRED Stage 1 Walkthrough

Before you build the U.S. market-and-macro pack, understand how the data is
structured.

```powershell
.\.venv\Scripts\python.exe fins2026\week2\scripts\make_fred_stage1_walkthrough.py
```

This script:
1. Reads the FRED graph CSV (10 series)
2. Types the date fields
3. Assigns `reference_date`, `release_date`, `observable_month_end`
4. Runs Stage 1 assertions (dates typed, value numeric, no reference_date
   after release_date, no duplicate series-date pairs)
5. Saves the long table to `results/data/fred_market_macro_stage1_long.csv`

**Open that CSV.** Look at how daily series (DGS10, SP500) differ from
monthly series (UNRATE, INDPRO) in their `reference_date` and
`release_date` fields.

The frozen teaching window is `2015-01-01` to `2025-12-31`. Students who
want fresher data use `--rolling-window`.

---

## Phase 5: Run The Australia Stage 1 Walkthrough

Same DDF logic as Phase 4, but for Australia official data with explicit
release lags.

```powershell
.\.venv\Scripts\python.exe fins2026\week2\scripts\make_australia_stage1_walkthrough.py
```

**Key dates to remember:**

- Common reference endpoint: `2025-12-31`
- Common fully observed classroom information set: `2026-03-31`

This means December 2025 quarterly GDP is only treated as observable in
March 2026. The walkthrough shows this delay explicitly.

Open `results/data/australia_macro_stage1_long.csv` and compare it with
the FRED long table. Notice the `source_table` and `native_frequency`
columns.

**Do not move to figure building until you understand the long-table
structure.** The figures are only as honest as the data pipeline that feeds
them.

---

## Phase 6: Build The Style Gallery

The style gallery is a tour of reusable plot types: time series, scatter,
heatmap, small multiples, dumbbell, lollipop, slope chart, bubble plot.

```powershell
.\.venv\Scripts\python.exe fins2026\week2\scripts\make_ft_validation_figures.py
```

Outputs go to `results/figures/style_gallery/`, including a Word document
`validation_figures_ft.docx`.

**How to study the style gallery:**

Open each figure and check it against the `FIGURE_RUBRIC.md` standards:
1. Does it have a self-contained caption?
2. Are the axes labelled with units?
3. Is the source listed?
4. Is the sample window shown?

Then ask: **what question does this figure answer?**

The style gallery includes:

| Group | Figures | What To Notice |
|-------|---------|----------------|
| Time-series & compounding | FF factor returns, growth of $1, indexed macro, Treasury rates, yield spread | How multi-line charts need clear layering and sparse ticks |
| Distributions & relationships | Fed funds vs unemployment scatter, return histogram, industry heatmap, small multiples, value-quintile distributions | When to use a scatter instead of a line, when to use small multiples |
| GDP & world-bank comparisons | Dumbbell, stacked bar, bubble, lollipop, slope chart | How ranking and endpoint-comparison plots reveal patterns that line charts hide |

---

## Phase 7: Build The U.S. Market-And-Macro Story Pack

This is the main Week 2 narrative exercise.

**Step A** -- Pull or rebuild the FRED sample:

```powershell
.\.venv\Scripts\python.exe fins2026\week2\scripts\pull_fred_market_data.py
```

Output: `results/data/fred_market_macro.csv` (defaults to frozen
2015-2025 window).

**Step B** -- Build the curated figure pack:

```powershell
.\.venv\Scripts\python.exe fins2026\week2\scripts\make_fred_market_figures.py
```

Output: `results/figures/market_macro_story/` including a Word document.

**Step C** -- Study the nine figures in the pack:

| # | Figure | Transformation | Question It Answers |
|---|--------|---------------|---------------------|
| 1 | Treasury yields | Level | What did the term structure do? |
| 2 | Yield-curve inversions | Deviation from zero | Where were the inversion episodes? |
| 3 | Month-end level small multiples | Level (mixed units) | How do different series compare at month-end? |
| 4 | Transformation small multiples | bp changes, pp changes, log growth, returns | What happens when you put each series in its proper unit? |
| 5 | Indexed market and activity | Indexed (2015 = 100) | Which sectors grew more since 2015? |
| 6 | Policy rate and unemployment | Scatter (level vs level) | Is there a relationship between rates and unemployment? |
| 7 | Pandemic-to-tightening episode | Two-panel time series | What does the recent cycle look like in matched panels? |
| 8 | VIX shocks and equity returns | Scatter (change vs return) | Do volatility jumps coincide with equity moves? |
| 9 | S&P 500 growth of $1 | Log wealth path | What does compounding look like over 10 years? |

**Critical lesson:** Each figure uses a different transformation (level, bp
change, pp change, log growth, return, index). The transformation is
chosen to match the question, not the other way around.

**Step D** -- Write the six-paragraph narrative (from `NARRATIVE_BRIEF.md`):

1. Opening: one sentence per figure, naming each question
2. Monetary-policy and Treasury rates paragraph
3. Equity-returns and wealth-growth paragraph
4. Policy-rate versus labour-market paragraph
5. Equity-versus-volatility paragraph
6. Closing: what does the economy look like at the end of the sample?

Use active voice. No forecasts. Name the source and sample window.

---

## Phase 8: Build The Australia Macro Story Pack

This extends the same visual storytelling through the DDF framing.

**Step A** -- Pull or rebuild the Australia panels:

```powershell
.\.venv\Scripts\python.exe fins2026\week2\scripts\pull_australia_macro_data.py
```

This generates five panels (Stage 1 long table, monthly native, quarterly
native, reference panel, observable panel, feature panel) in
`results/data/`.

**Before plotting,** open these three CSVs and understand the difference:

| File | Purpose |
|------|---------|
| `australia_macro_reference_panel.csv` | Historical storytelling: each series stamped to when the economic period happened |
| `australia_macro_observable_panel.csv` | Classroom information set: each series delayed by its release lag |
| `australia_macro_feature_panel.csv` | Transformed series ready for figures (bp changes, log growth, etc.) |

**Step B** -- Build the Australia lecture pack:

```powershell
.\.venv\Scripts\python.exe fins2026\week2\scripts\make_australia_macro_figures.py
```

Output: `results/figures/australia_macro_story/` including a Word document.

**Step C** -- Study the ten Australia figures:

| # | Figure | Key Lesson |
|---|--------|------------|
| 1 | Reference vs observable date lag | Mixed-frequency work starts with observability, not plotting |
| 2 | Australia from 2000 to Dec 2025 small multiples | Keep each series in the unit that answers the question |
| 3 | Dec 2000 vs Dec 2025 endpoint comparison | Use a common reference endpoint, not a fake synchronized "latest" date |
| 4 | Pandemic to tightening in Australia | Narrate the recent cycle with reference-date-aligned panels |
| 5 | Labour tightness mixed frequencies | Labour indicators do not all share the same cadence |
| 6 | Wage Phillips curve | Quarterly wage growth needs timing-aware unemployment pairing |
| 7 | Okun's law | GDP growth and unemployment change require quarterly aggregation |
| 8 | Beveridge curve | Vacancies are point-in-time quarterly, not monthly flow |
| 9 | Commodity prices and TWI | Australia-specific external-sector relationship |
| 10 | Inflation measures over time | Compare headline vs trimmed-mean on consistent quarterly footing |

**The three famous relationships (6, 7, 8) are not just plotting
exercises.** They require explicit choices about:
- Quarter-end pairing (Phillips curve)
- Quarterly average unemployment (Okun's law)
- Point-in-time vacancy dates (Beveridge curve)

---

## Phase 9: Run The Full Week 2 Pipeline

Once you understand each individual piece, run the complete pipeline:

```powershell
.\.venv\Scripts\python.exe fins2026\week2\scripts\make_all_week2_figures.py --skip-live --use-fixture
```

Flags explained:
- `--skip-live`: use frozen data instead of live API calls
- `--use-fixture`: use committed fixture files for reproducibility
- `--skip-australia`: skip the Australia track (if you only want U.S.)
- `--rolling-fred-window`: use the latest 10-year rolling FRED window

---

## Phase 10: Deploy The Streamlit App

Week 2 includes a simple Streamlit app that uses the same month-end merged
panel.

```powershell
streamlit run fins2026\week2\app\streamlit_app.py
```

The app lets you:
- Choose fixture or live mode
- Resample daily data to month-end
- Merge with monthly macro data
- Choose one series and transformation
- Choose a sample window
- Plot one clean chart
- Inspect and download the data

**Before deployment, run:**

```powershell
.\.venv\Scripts\python.exe tools\workflow.py check-app-submission --target fins2026\week2 --entrypoint fins2026\week2\app\streamlit_app.py
```

---

## Phase 11: Check Your Understanding

Go through this checklist. If you can answer yes to all, you are ready.

### Data Literacy
- [ ] Can I explain why Week 2 uses multiple data frequencies?
- [ ] Can I distinguish `reference_date`, `release_date`, and `observable_month_end`?
- [ ] Do I know why daily data must be resampled to month-end before merging with monthly macro data?
- [ ] Can I name the frozen teaching window for the U.S. pack (2015-2025)?
- [ ] Can I name the frozen common endpoint for Australia (2025-12-31)?
- [ ] Do I understand why quarterly GDP is not observable in December 2025?

### Plotting Skills
- [ ] Can I build one tidy dataframe and draw one clean line chart?
- [ ] Can I upgrade a plain Matplotlib chart to the Week 2 FT-style helper?
- [ ] Can I check a figure against the four standards (caption, units, source, sample window)?
- [ ] Do I know when to use levels vs bp changes vs pp changes vs log growth vs returns?
- [ ] Can I explain why a scatter plot answers a different question than a line chart?

### Narrative Skills
- [ ] Can I write one sentence that states the question a figure answers?
- [ ] Can I sequence five figures into a coherent six-paragraph story?
- [ ] Do I use active voice and sentence titles?

### Code & Pipeline
- [ ] Can I run each Week 2 script from the repo root?
- [ ] Can I explain what each script generates and where the output goes?
- [ ] Can I use `--use-fixture` and `--rolling-window` correctly?
- [ ] Have I read the key reusable code in `code/beginner_plotting.py` and `code/fred_stage1.py`?

### App
- [ ] Can I launch the Streamlit app?
- [ ] Do I know what the app does and what it does not do?
- [ ] Have I run the pre-deployment check?

---

## Quick Reference: Files And Their Locations

### Source Documents (read these)

| File | Purpose |
|------|---------|
| `fins2026/week2/README.md` | Week overview and "what you will build" |
| `fins2026/week2/BEGINNER_PLOTTING.md` | Beginner on-ramp (three-step ladder) |
| `fins2026/week2/FIGURE_RUBRIC.md` | Four standards for every figure |
| `fins2026/week2/DATA_GUIDE.md` | All datasets, frequencies, frozen dates |
| `fins2026/week2/FIGURE_GALLERY.md` | Catalog of every figure |
| `fins2026/week2/FRED_STAGE1_DDF.md` | U.S. Stage 1 walkthrough guide |
| `fins2026/week2/STAGE1_DDF.md` | Australia Stage 1 walkthrough guide |
| `fins2026/week2/NARRATIVE_BRIEF.md` | Five-figure, six-paragraph narrative structure |
| `fins2026/week2/WORKSHOP.md` | Master workshop checklist |

### Scripts (run these in order)

| Script | What It Does |
|--------|-------------|
| `scripts/make_beginner_synthetic_prices.py` | Creates beginner CSV |
| `scripts/make_beginner_simple_time_series.py` | Plain Matplotlib beginner chart |
| `scripts/make_beginner_ft_time_series.py` | FT-style beginner chart |
| `scripts/describe_week2_data.py` | Prints dataset overview |
| `scripts/make_fred_stage1_walkthrough.py` | FRED Stage 1 long table |
| `scripts/make_australia_stage1_walkthrough.py` | Australia Stage 1 long table |
| `scripts/make_ft_validation_figures.py` | Style gallery |
| `scripts/pull_fred_market_data.py` | FRED live/frozen data pull |
| `scripts/make_fred_market_figures.py` | U.S. market-macro narrative pack |
| `scripts/pull_australia_macro_data.py` | Australia data pull + panels |
| `scripts/make_australia_macro_figures.py` | Australia macro narrative pack |
| `scripts/make_all_week2_figures.py` | Full pipeline runner |

### Key Outputs (check these)

| Output | Location |
|--------|----------|
| Beginner CSV | `results/data/week2_beginner_synthetic_prices.csv` |
| Beginner figures | `results/figures/beginner_plotting/` |
| Style gallery | `results/figures/style_gallery/` |
| FRED long table | `results/data/fred_market_macro_stage1_long.csv` |
| FRED merged panel | `results/data/fred_market_macro.csv` |
| U.S. narrative pack | `results/figures/market_macro_story/` |
| Australia long table | `results/data/australia_macro_stage1_long.csv` |
| Australia panels (5) | `results/data/australia_macro_*.csv` |
| Australia narrative pack | `results/figures/australia_macro_story/` |

---

## The One Rule

Every figure must answer one question. If you keep that question in mind,
everything else (transformation choice, plot type, caption, narrative
placement) follows naturally.

Good luck.
