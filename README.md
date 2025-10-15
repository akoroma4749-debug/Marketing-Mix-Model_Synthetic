# 📈 Marketing Mix Model (Synthetic Demonstration)

A synthetic, fully reproducible Marketing Mix Model (MMM) built in Python to demonstrate how marketing investments drive measurable revenue outcomes.  
This project applies **adstock**, **saturation**, and **log-linear modeling** to simulate multi-channel ROI insights — showing how analytical frameworks can connect spend, performance, and strategic decision-making.

---

## 🎯 Objective

This project demonstrates how to:
- Quantify marketing ROI across acquisition and retention channels  
- Detect diminishing returns and identify reallocation opportunities  
- Integrate macro-level signals (economic, cost indices, seasonality) into performance models  
- Translate technical outputs into business-ready insights for GTM and Customer Success operations  

All data is synthetic, created for demonstration and educational purposes.

---

## 📁 Repository Structure

| Folder | Contents | Purpose |
|--------|-----------|----------|
| `data/` | `mmm_synthetic.csv` | 36 months of synthetic marketing and revenue data |
| `outputs/` | `mmm_model_summary.txt`, `roi_table.csv` | Model coefficients, ROI, and elasticity proxies |
| `images/` | `.png` files (ROI bar, contribution index, adstock demo) | Visualizations used in this README |
| `visuals_code/` | `mmm_demo.py` | One-click reproducible Python script |
| `notebooks/` | *(optional)* future Jupyter experiments | Exploration, dashboard prep |
| `README.md` | This file | Overview and documentation |

---

## ⚙️ Tech Stack

**Languages & Libraries**
- Python (NumPy · Pandas · Matplotlib)
- Markdown for documentation
- GitHub for version control and portfolio presentation

**Environment**
- Works seamlessly with Python 3.14+
- Dependencies listed in `requirements.txt`

---

## 📊 Visualizations

### 1️⃣ Channel Dynamics — Adstock Effect
![Adstock Demo](images/adstock_demo.png)  
*Illustrates the carryover and saturation effect for the TV channel.  
While raw spend fluctuates, adstocked and saturated spend smooth out over time, reflecting delayed response and diminishing returns.*

🔹 **Purpose:** Show how spend is transformed before modeling (captures lag & decay).  
🔹 **Key Insight:** TV’s marketing impact extends beyond a single month, peaking gradually before tapering.

---

### 2️⃣ ROI by Channel
![ROI Bar](images/roi_bar.png)  
*Approximate marginal ROI (revenue per $ spent) by channel.*

🔹 **Purpose:** Quantifies relative efficiency of each marketing channel.  
🔹 **Key Insight:** Search and Social consistently drive the strongest ROI in the synthetic dataset, while lower-efficiency channels highlight optimization opportunities.

---

### 3️⃣ Channel Contribution Over Time
![Contribution Index](images/contribution_index.png)  
*Modeled relative contribution of each channel over time, based on fitted coefficients and transformed media variables.*

🔹 **Purpose:** Tracks cumulative marketing impact through a time-series lens.  
🔹 **Key Insight:** Channel-mix shifts align with seasonal cycles — validating the model’s temporal sensitivity and the value of continuous recalibration.

---

## 💼 Business Relevance

This synthetic Marketing Mix Model illustrates how I use data science to connect marketing investments to business impact.  
In a **Go-to-Market Strategy & Operations** context, models like this help teams:
- Quantify the ROI of each acquisition and retention channel  
- Detect saturation points that signal when to reallocate spend  
- Identify macro-level influences (economic, seasonality, cost indices) shaping performance trends  

For an **AI-driven company such as Anthropic**, this analytical framework extends beyond media measurement — it becomes a blueprint for **customer-success health modeling** and **growth forecasting**.  
By combining revenue attribution, elasticity insights, and scenario simulation, this approach provides the operational visibility needed to scale responsibly while optimizing for efficiency and trust.

---

## 🧩 Future Extensions

**Dashboard Integration (Power BI / Tableau)**
- Build interactive sliders for budget reallocation  
- Visualize ROI frontiers and saturation curves  
- Simulate “what-if” scenarios across macro conditions  

**Technical Appendix (Planned)**
- Mathematical breakdown of adstock and saturation functions  
- Comparison of linear vs. non-linear model fit  
- Notes on extending to hierarchical Bayesian MMMs  

---

## 🔗 Connect

- 💼 [LinkedIn Profile](https://www.linkedin.com/in/abdul-koroma-61019397)  
- 📘 [NYU MSBA Program](https://www.stern.nyu.edu/programs-admissions/ms-business-analytics)  
- 📫 [Email](mailto:akoroma4749@gmail.com)

---

**© 2025 Abdul Koroma · Marketing Analytics & AI-Driven Strategy**
