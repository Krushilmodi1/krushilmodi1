<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/hero/hero-dark.png" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/hero/hero-light.png" />
  <img src="./assets/hero/hero-dark.png" alt="Krushil Modi — Data Engineering · Data Analytics · Data Science · AI &amp; Machine Learning | M.Sc. Big Data Analytics" width="100%" />
</picture>

<p align="center"><a href="https://krushilmodi.netlify.app/"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/ui/cta-portfolio-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/ui/cta-portfolio-light.svg" /><img src="./assets/ui/cta-portfolio-dark.svg" alt="Portfolio" height="28" /></picture></a>&#160;<a href="https://krushilmodi.netlify.app/resume/Krushil_Modi_Resume.pdf"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/ui/cta-resume-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/ui/cta-resume-light.svg" /><img src="./assets/ui/cta-resume-dark.svg" alt="Resume PDF" height="28" /></picture></a>&#160;<a href="https://krushilmodi.netlify.app/?open=assistant"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/ui/cta-ai-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/ui/cta-ai-light.svg" /><img src="./assets/ui/cta-ai-dark.svg" alt="Meet Milo" height="28" /></picture></a>&#160;<a href="https://www.linkedin.com/in/krushil-modi-803037268/"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/ui/cta-linkedin-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/ui/cta-linkedin-light.svg" /><img src="./assets/ui/cta-linkedin-dark.svg" alt="LinkedIn" height="28" /></picture></a>&#160;<a href="https://leetcode.com/u/krushilModi/"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/ui/cta-leetcode-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/ui/cta-leetcode-light.svg" /><img src="./assets/ui/cta-leetcode-dark.svg" alt="LeetCode" height="28" /></picture></a>&#160;<a href="mailto:krushilmodi1234@gmail.com"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/ui/cta-email-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/ui/cta-email-light.svg" /><img src="./assets/ui/cta-email-dark.svg" alt="Email" height="28" /></picture></a>&#160;<img src="https://komarev.com/ghpvc/?username=Krushilmodi1&amp;label=VIEWS&amp;color=386d94&amp;style=for-the-badge" alt="Profile Views Counter" height="28" /></p>

<p align="center">
  <a href="#data-engineering">Data Pipeline Demo</a> &middot;
  <a href="#selected-work">Selected Work</a> &middot;
  <a href="#skills">Technical Stack</a> &middot;
  <a href="#education">Education &amp; Certificates</a> &middot;
  <a href="#github-activity">GitHub Activity</a> &middot;
  <a href="#connect">Contact</a>
</p>

</div>

I&apos;m a postgraduate student pursuing an **M.Sc. in Big Data Analytics** at **St. Xavier&apos;s College (Autonomous), Ahmedabad** (`2025–2027`), following a **B.C.A.** from **Indus University** (`8.86 / 10 CGPA`). I enjoy exploring messy datasets, building machine learning and data engineering workflows, and turning complex analysis into clear visual applications. Focused on opportunities across **Data Engineering, Data Analytics, Data Science, AI &amp; Machine Learning, and Business Intelligence**.

---

<a id="data-engineering"></a>
## Data Engineering Demonstration

**Data Processing &amp; Analysis Pipeline** — [Live Pipeline Console ↗](https://krushilmodi.netlify.app/demos/data-pipeline/) · [Pipeline Source &amp; Unit Tests](https://github.com/Krushilmodi1/portfolio/tree/main/pipelines)

- Ingests `1,661` gridded spatial records, enforces coordinate/spectral schema contracts (`0` duplicates, `0` null primary keys), normalizes rows across `3` relational SQLite tables (`dim_grid_cells`, `fact_thermal_observations`, `fact_cooling_scenarios`), and verifies integrity via automated `python -m unittest` (`5 / 5` checks passing).

<p align="center">
  <a href="https://krushilmodi.netlify.app/demos/data-pipeline/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/diagrams/etl-pipeline-dark.svg" />
      <source media="(prefers-color-scheme: light)" srcset="./assets/diagrams/etl-pipeline-light.svg" />
      <img src="./assets/diagrams/etl-pipeline-dark.svg" alt="Python and SQLite 5-Stage Data Engineering Pipeline" width="100%" />
    </picture>
  </a>
</p>

---

<a id="selected-work"></a>
## Featured Projects

### 1. Mitigating Urban Heat &amp; Enhancing Cooling Strategies through Deep Learning
`PyTorch PINN` · `Scikit-Learn` · `GeoPandas` · `Leaflet` · `Chart.js` · [Live Dashboard ↗](https://krushilmodi.netlify.app/demos/urban-heat/) · [Case Study](https://krushilmodi.netlify.app/projects/urban-heat) · [Repository](https://github.com/Krushilmodi1/urban_heat_mitigation)

- Evaluates `1,661` `1 km` grid cells across metropolitan Ahmedabad using contiguous `8 km` spatial holdout blocks (`residual Moran's I = -0.006`) so nearby locations do not leak into test predictions.
- The physics-informed model reduced physics-equation error by `22.2%`, while simpler Ridge Regression achieved slightly better temperature prediction accuracy (`0.396 °C` RMSE, `R² = 0.056` vs. PINN `0.405 °C`, `R² = 0.014`). *(Research prototype using simulated environmental measurements.)*

<p align="center">
  <a href="https://krushilmodi.netlify.app/demos/urban-heat/">
    <img src="./assets/projects/uhm-lst-building-density.png" alt="Ahmedabad 1000m Land Surface Temperature vs Building Footprint Density" width="100%" />
  </a>
</p>

<details>
<summary>Inspect interactive spatial hazard map &amp; methodology notes</summary>

<p align="center">
  <img src="./assets/projects/uhm-hotspot-explorer.png" alt="Interactive 1km UHVI Hazard Index Spatial Explorer over Ahmedabad" width="96%" />
</p>

</details>

---

### 2. Impact of Short-Form Video Usage on Academic Performance
`Python` · `Pandas` · `SciPy` · `Scikit-Learn` · `K-Means` · `ANOVA` · [7-Tab Research Explorer ↗](https://krushilmodi.netlify.app/demos/shortform-video/) · [Case Study](https://krushilmodi.netlify.app/projects/shortform-video) · [Repository](https://github.com/Krushilmodi1/Impact-of-shortform_video)

- Studies `207` student survey responses across `5` psychometric subscales: **Academic Impact (`r = -0.72`)**, **Cognitive Load (`-0.68`)**, and **Attention Fragmentation (`-0.67`)** show strong inverse correlation with GPA, alongside significant ANOVA differences across daily viewing durations (`F = 11.75, p < 0.001`).
- Audits model target leakage honestly: Random Forest holdout `R² = 0.7942` with pre-split K-Means labels vs. **`0.7192` leakage-free** across the `4` behavioral subscales (`69.05%` classifier accuracy). *(Observational survey associations do not prove causation.)*

<p align="center">
  <a href="https://krushilmodi.netlify.app/demos/shortform-video/">
    <img src="./assets/projects/shortform-corr-heatmap.png" alt="Correlation Matrix — Behavioral Subscales vs Student GPA" width="100%" />
  </a>
</p>

<details>
<summary>Inspect LDA student group projection</summary>

<p align="center">
  <img src="./assets/projects/shortform-lda-clusters.png" alt="Behavioral Cohort Separation using K-Means and LDA Projection" width="96%" />
</p>

</details>

---

### 3. UPI FraudGuard — Explainable Full-Stack Fraud Detection Platform
`XGBoost` · `TreeSHAP` · `FastAPI` · `TF-IDF NLP` · `Docker` · `React` · `Express` · `MongoDB` · `pytest` · [Full-Stack App (1-Click Demo) ↗](https://upi-frauddetection.netlify.app/login) · [Synthetic Risk Explorer ↗](https://krushilmodi.netlify.app/demos/upi-fraudguard/) · [Repository](https://github.com/Krushilmodi1/upi-fraud-detection)

- Trained with a leak-free `GroupShuffleSplit(group=user_id)` pipeline across `26,393` UPI transactions (`4,818` unique users, `13` transaction-time features): **XGBoost (`threshold = 0.78`)** achieves **`0.9738` ROC-AUC, `0.9526` PR-AUC, `92.97%` F1, `99.06%` Precision, and `87.59%` Recall at `0.18%` FPR** (`89.36%` recall at `≤1%` FPR; 5-fold group CV ROC-AUC: `0.9670 ± 0.0023`), alongside **Isolation Forest** anomaly scoring (`0.9428` ROC-AUC).
- Serves real-time `ALLOW / FLAG_REVIEW / BLOCK` scoring with **native TreeSHAP top-4 risk drivers**, **TF-IDF + Logistic Regression** complaint intent triage (`83.33%` holdout accuracy across 5 UPI intents), **1-click Demo Recruiter Login**, **Docker Compose**, and **pytest + GitHub Actions CI**. *(Educational ML demo — free-tier Render API wakes on first request.)*

<p align="center">
  <a href="https://upi-frauddetection.netlify.app/login">
    <img src="./assets/projects/upi-roc-curves.png" alt="ROC and Precision-Recall Curves (Unseen Users) — Logistic Regression, Random Forest, XGBoost" width="96%" />
  </a>
</p>

---

### Supporting Projects

- **[Nestory — Real Estate Marketplace](https://github.com/Krushilmodi1/real-estate-marketplace)** ([Case Study](https://krushilmodi.netlify.app/projects/real-estate-marketplace)) — Typed `React 18`, `TypeScript`, `shadcn/ui`, `Supabase`, and `Google Maps` property discovery frontend (`nestory-marketplace-main`, superseding the empty `mern-estate` repo).
- **[Personal Portfolio &amp; Milo AI Companion](https://github.com/Krushilmodi1/portfolio)** ([Live Site ↗](https://krushilmodi.netlify.app/)) — Fluid Glass portfolio featuring circular portrait, independent project dashboards, `Ctrl+K` search, and **Milo** (AI + Open-Meteo weather companion).
- **[CodeAlpha Python Tasks](https://github.com/Krushilmodi1/CodeAlpha_tasks)** — Introductory practice scripts (Iris KNN, Unemployment EDA, Linear Regression).

---

<a id="skills"></a>
## Technical Stack

| Focus Area | Applied Tools &amp; Coursework |
| :--- | :--- |
| **Data Engineering &amp; SQL** | `Python` · `SQL` · `SQLite3` · `Pandas` · `NumPy` · `GeoPandas` · `Google Earth Engine` · `ETL &amp; Schema Validation` · `unittest` |
| **Machine Learning &amp; Statistics** | `PyTorch` · `PINNs` · `Scikit-Learn` · `XGBoost` · `TreeSHAP` · `Random Forest` · `TF-IDF` · `K-Means` · `Isolation Forest` · `ANOVA` |
| **BI &amp; Visualization** | `Power BI` *(2-Day BI Workshop)* · `Chart.js` · `Leaflet` · `Matplotlib` · `Seaborn` |
| **Software Engineering &amp; DB** | `React` · `TypeScript` · `FastAPI` · `Node.js` · `Express.js` · `Docker` · `pytest` · `GitHub Actions` · `MongoDB Atlas` · `MySQL` |

---

<a id="education"></a>
## Education &amp; Credentials

- **M.Sc. in Big Data Analytics** — *St. Xavier&apos;s College (Autonomous), Ahmedabad* (`2025 – 2027`, pursuing)
- **Bachelor of Computer Applications (B.C.A.)** — *Indus University, Ahmedabad* (`2022 – 2025`, `8.86 / 10 CGPA`)

**Verified Course Completions &amp; Badges:**
- **Microsoft &amp; LinkedIn:** [Career Essentials in Data Analysis](https://www.linkedin.com/learning/certificates/48b7177809caad0766cd5182216ebeede95aa5705e80c85fe75d851005e71a0c) *(Sep 2025)*
- **Kaggle:** [Intro to Machine Learning](https://www.kaggle.com/learn/certification/krushilmodi19/intro-to-machine-learning) · [Data Cleaning](https://www.kaggle.com/learn/certification/krushilmodi19/data-cleaning) · [Feature Engineering](https://www.kaggle.com/learn/certification/krushilmodi19/feature-engineering)
- **Credly:** [Data Fundamentals Digital Badge](https://www.credly.com/badges/3d8cc920-458c-4077-9ea9-cd39209c548b/public_url)
- **Udemy:** [UML – Complete Guide with Real-Life Examples](https://www.udemy.com/certificate/UC-31321bd5-c7ba-4e8b-9ac7-d94a4c3d2401/) · [Executive Certificate in Business Management](https://www.udemy.com/certificate/UC-f787606c-c5aa-4cb3-8b82-b598557c5fc6/)
- **Coursework Listed on Resume:** Python for Everybody *(Coursera)* · C and C++ Programming · AI Tools &amp; Applications *(Skill Nation)* · 2-Day Power BI Course

---

<a id="github-activity"></a>
## GitHub Activity &amp; Languages

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/analytics/github-activity-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/analytics/github-activity-light.svg" />
    <img src="./assets/analytics/github-activity-dark.svg" alt="GitHub Contribution Calendar, Verified Achievements (Quickdraw, YOLO) and LeetCode Progress" width="100%" />
  </picture>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/analytics/language-distribution-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/analytics/language-distribution-light.svg" />
    <img src="./assets/analytics/language-distribution-dark.svg" alt="Language Distribution Across Original Personal Repositories" width="100%" />
  </picture>
</p>

---

<a id="connect"></a>
<div align="center">

### Connect

[Portfolio](https://krushilmodi.netlify.app/) · [Resume (PDF)](https://krushilmodi.netlify.app/resume/Krushil_Modi_Resume.pdf) · [Meet Milo](https://krushilmodi.netlify.app/?open=assistant) · [LinkedIn](https://www.linkedin.com/in/krushil-modi-803037268/) · [Email](mailto:krushilmodi1234@gmail.com)

*Turning curiosity into knowledge, and knowledge into meaningful solutions.*

</div>
