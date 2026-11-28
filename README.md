<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/hero/hero-dark.png" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/hero/hero-light.png" />
  <img src="./assets/hero/hero-dark.png" alt="Krushil Modi — Data, Intelligence &amp; Engineering" width="100%" />
</picture>

<p align="center"><a href="https://krushilmodi.netlify.app/"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/ui/cta-portfolio-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/ui/cta-portfolio-light.svg" /><img src="./assets/ui/cta-portfolio-dark.svg" alt="Explore Portfolio" height="28" /></picture></a>&#160;<a href="https://krushilmodi.netlify.app/resume/Krushil_Modi_Resume.pdf"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/ui/cta-resume-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/ui/cta-resume-light.svg" /><img src="./assets/ui/cta-resume-dark.svg" alt="Resume PDF" height="28" /></picture></a>&#160;<a href="https://www.linkedin.com/in/krushil-modi-803037268/"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/ui/cta-linkedin-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/ui/cta-linkedin-light.svg" /><img src="./assets/ui/cta-linkedin-dark.svg" alt="LinkedIn" height="28" /></picture></a>&#160;<a href="https://leetcode.com/u/krushilModi/"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/ui/cta-leetcode-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/ui/cta-leetcode-light.svg" /><img src="./assets/ui/cta-leetcode-dark.svg" alt="LeetCode" height="28" /></picture></a>&#160;<a href="mailto:krushilmodi1234@gmail.com"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/ui/cta-email-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/ui/cta-email-light.svg" /><img src="./assets/ui/cta-email-dark.svg" alt="Email" height="28" /></picture></a>&#160;<img src="https://komarev.com/ghpvc/?username=Krushilmodi1&amp;label=VIEWS&amp;color=386d94&amp;style=for-the-badge" alt="Profile Views Counter" height="28" /></p>

<p align="center">
  <a href="#selected-work">Selected Work</a> &middot;
  <a href="#supporting-builds">Supporting Builds</a> &middot;
  <a href="#skills">Technical Stack</a> &middot;
  <a href="#education">Education &amp; Credentials</a> &middot;
  <a href="#github-activity">GitHub Activity</a> &middot;
  <a href="#connect">Contact</a>
</p>

</div>

**M.Sc. in Big Data Analytics &amp; AI** student at St. Xavier&apos;s College (Autonomous), Ahmedabad (`2025–2027`), following a **B.C.A.** from Indus University (`8.86 / 10 CGPA`). I build end-to-end systems bridging geospatial deep learning, quantitative research, and full-stack software engineering, and I am open to Data Engineering, AI/ML, and Software Development roles.

---

<a id="selected-work"></a>
## Selected Work

### 1. Mitigating Urban Heat &amp; Enhancing Cooling Strategies through Deep Learning
`PyTorch PINN` · `GeoPandas` · `Scikit-Learn` · `Leaflet` · `Chart.js` · [Live Demo ↗](https://krushilmodi.netlify.app/demos/urban-heat/) · [Case Study](https://krushilmodi.netlify.app/projects/urban-heat) · [Repository](https://github.com/Krushilmodi1/urban_heat_mitigation)

- **Scope &amp; Architecture:** Modeled `1,661` grid cells (`1,570 km²`) at `1 km` resolution across Ahmedabad, validating predictions on contiguous `8 km` spatial block holdouts (`residual Moran's I = -0.006`).
- **Key Findings:** Embedding a 2D thermal PDE loss (`λ_pde = 0.1`) reduced PDE residual MSE by `22.2%`, while Ridge Regression reached the lowest spatial holdout RMSE (`0.396 °C`, `R² = 0.056`; PINN `0.405 °C`).

<p align="center">
  <a href="https://krushilmodi.netlify.app/demos/urban-heat/">
    <img src="./assets/projects/uhm-lst-building-density.png" alt="Ahmedabad 1000m Land Surface Temperature vs Building Footprint Density" width="100%" />
  </a>
</p>

<details>
<summary>Inspect interactive dashboard visuals &amp; methodological scope notes</summary>

- Surface temperatures (`32.08 °C` baseline), `4,777` sampled building footprint proxies, and simulated cooling deltas (mean `-0.40 °C`, peak `-0.88 °C`) represent calibrated daytime sensitivity prototypes rather than field sensor measurements.
- <a href="https://krushilmodi.netlify.app/demos/urban-heat/">Launch Live Spatial Explorer &amp; Mitigation Simulator ↗</a>

<p align="center">
  <img src="./assets/projects/uhm-hotspot-explorer.png" alt="Interactive 1km UHVI Hazard Index Spatial Explorer over Ahmedabad" width="96%" />
</p>

</details>

---

### 2. Impact of Short-Form Video Usage on Academic Performance
`Python` · `Scikit-Learn` · `K-Means` · `LDA` · `ANOVA` · [Research Explorer ↗](https://krushilmodi.netlify.app/demos/shortform-video/) · [Case Study](https://krushilmodi.netlify.app/projects/shortform-video) · [Repository](https://github.com/Krushilmodi1/Impact-of-shortform_video)

- **Scope &amp; Cohort Separation:** Analyzed `207` student survey responses across `5` psychometric subscales; K-Means (`k = 3`) segmented Low (`n = 41`, GPA `8.18`), Moderate (`n = 102`, `7.17`), and High (`n = 64`, `5.74`) usage cohorts (`ANOVA F = 500.23, p < 0.001`).
- **Predictive Modeling:** Random Forest Regressor led continuous GPA prediction (`R² = 0.7942`, `RMSE = 0.4348`), ahead of Linear Regression (`0.7841`) and SVR (`0.7529`); 5-fold tuned Random Forest Classification achieved `69.05%`. *(Observational correlations do not establish causation.)*

<p align="center">
  <a href="https://krushilmodi.netlify.app/demos/shortform-video/">
    <img src="./assets/projects/shortform-corr-heatmap.png" alt="Correlation Matrix — Behavioral Subscales vs Student GPA" width="100%" />
  </a>
</p>

<details>
<summary>Inspect LDA cluster separation &amp; regression benchmarks</summary>

- Strong inverse correlations with GPA emerged across **Academic Impact (`r = -0.72`)**, **Cognitive Load (`-0.68`)**, and **Attention Fragmentation (`-0.67`)**.
- Daily exposure ANOVA: `F = 11.75, p < 0.001` (`Levene p = 0.436`). Demographics (Gender, Age, Field) showed no significant GPA gap at `α = 0.05`.

<p align="center">
  <img src="./assets/projects/shortform-lda-clusters.png" alt="Behavioral Cohort Separation using K-Means and LDA Projection" width="96%" />
</p>

</details>

---

### 3. UPI FraudGuard — AI-Powered Fraud Detection Platform
`XGBoost` · `Random Forest` · `FastAPI` · `React` · `Express` · `MongoDB` · [Full-Stack App ↗](https://upi-frauddetection.netlify.app/) · [Synthetic Risk Explorer ↗](https://krushilmodi.netlify.app/demos/upi-fraudguard/) · [Repository](https://github.com/Krushilmodi1/upi-fraud-detection)

- **Risk Pipeline &amp; Performance:** Benchmarked across `26,393` synthetic UPI transactions (`18` engineered signals led by `amount_zscore` and `authentication_attempt_count`); XGBoost achieved **`97.04%` accuracy, `0.9591` ROC-AUC, and `91.02%` F1** alongside unsupervised Isolation Forest (`0.8173` AUC).
- **Deployment Architecture:** React frontend deployed on Netlify (`upi-frauddetection.netlify.app`, gated by JWT authentication + free-tier Render API), paired with an open client-side [Synthetic Risk &amp; Benchmark Explorer](https://krushilmodi.netlify.app/demos/upi-fraudguard/) for immediate testing.

<p align="center">
  <a href="https://krushilmodi.netlify.app/demos/upi-fraudguard/">
    <img src="./assets/projects/upi-roc-curves.png" alt="ROC Curve Comparison — Logistic Regression, Decision Tree, Random Forest, XGBoost" width="96%" />
  </a>
</p>

<details>
<summary>Inspect live FraudGuard interface &amp; top engineered fraud signals</summary>

<p align="center">
  <img src="./assets/projects/upi-fraudguard-ui.png" alt="UPI FraudGuard Web Application Interface" width="96%" />
</p>

</details>

---

<a id="supporting-builds"></a>
## Supporting Engineering Builds

- **[Nestory — Real Estate Marketplace](https://github.com/Krushilmodi1/real-estate-marketplace)** ([Case Study](https://krushilmodi.netlify.app/projects/real-estate-marketplace)) — Typed `React 18`, `TypeScript`, `Vite`, `shadcn/ui`, `Supabase`, and `Google Maps` property discovery application (`nestory-marketplace-main`).
- **[Personal Portfolio Ecosystem](https://github.com/Krushilmodi1/portfolio)** ([Live Site ↗](https://krushilmodi.netlify.app/)) — Obsidian Dark / Pearl Light React application hosting unified project case studies, interactive research explorers, and verified credentials.
- **[CodeAlpha Python Tasks](https://github.com/Krushilmodi1/CodeAlpha_tasks)** — Introductory tabular ML and data-plotting scripts (Iris KNN, Unemployment EDA, Linear Regression).

---

<a id="skills"></a>
## Technical Ecosystem

| Focus Area | Applied in Repositories &amp; Coursework |
| :--- | :--- |
| **Machine Learning &amp; Deep Learning** | `PyTorch` · `PINNs` · `Scikit-Learn` · `XGBoost` · `Random Forest` · `K-Means` · `LDA` · `Isolation Forest` · `SVM` |
| **Data Engineering &amp; Analytics** | `Python` · `SQL` · `Pandas` · `NumPy` · `SciPy` · `GeoPandas` · `Google Earth Engine` · `ETL &amp; Feature Engineering` |
| **Business Intelligence &amp; Visualization** | `Power BI` *(2-Day BI Workshop)* · `Chart.js` · `Leaflet` · `Matplotlib` · `Seaborn` |
| **Software Engineering &amp; Databases** | `React` · `TypeScript` · `JavaScript` · `FastAPI` · `Node.js` · `Express.js` · `Django` · `MongoDB` · `MySQL` · `Supabase` |

---

<a id="education"></a>
## Education &amp; Verified Credentials

- **M.Sc. in Big Data Analytics &amp; AI** — *St. Xavier&apos;s College (Autonomous), Ahmedabad* (`2025 – 2027`, pursuing)
- **Bachelor of Computer Applications (B.C.A.)** — *Indus University, Ahmedabad* (`2022 – 2025`, `8.86 / 10 CGPA`)

**Verified Course Completions &amp; Badges:**
- **Microsoft &amp; LinkedIn:** [Career Essentials in Data Analysis](https://www.linkedin.com/learning/certificates/48b7177809caad0766cd5182216ebeede95aa5705e80c85fe75d851005e71a0c) *(Sep 2025)*
- **Kaggle:** [Intro to Machine Learning](https://www.kaggle.com/learn/certification/krushilmodi19/intro-to-machine-learning) · [Data Cleaning](https://www.kaggle.com/learn/certification/krushilmodi19/data-cleaning) · [Feature Engineering](https://www.kaggle.com/learn/certification/krushilmodi19/feature-engineering)
- **Credly:** [Data Fundamentals Digital Badge](https://www.credly.com/badges/3d8cc920-458c-4077-9ea9-cd39209c548b/public_url)
- **Udemy:** [UML – Complete Guide with Real-Life Examples](https://www.udemy.com/certificate/UC-31321bd5-c7ba-4e8b-9ac7-d94a4c3d2401/) · [Executive Certificate in Business Management](https://www.udemy.com/certificate/UC-f787606c-c5aa-4cb3-8b82-b598557c5fc6/)
- **Additional Coursework (Resume Listed):** Python for Everybody *(Coursera · Univ. of Michigan)* · C and C++ Programming · AI Tools &amp; Applications *(Skill Nation)* · 2-Day Power BI Course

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

### Contact

Open to **Data Engineering, Data Analytics, AI/ML &amp; Software Development** internships and full-time opportunities.

[Portfolio](https://krushilmodi.netlify.app/) · [Resume (PDF)](https://krushilmodi.netlify.app/resume/Krushil_Modi_Resume.pdf) · [LinkedIn](https://www.linkedin.com/in/krushil-modi-803037268/) · [Email](mailto:krushilmodi1234@gmail.com)

*Finding meaning in data. Engineering what comes next.*

</div>
