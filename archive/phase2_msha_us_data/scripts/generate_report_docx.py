"""Generate Phase 2 Progress Report as a formatted Word document."""

from docx import Document
from docx.shared import Inches, Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
import os

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_PATH = os.path.join(PROJECT_ROOT, 'docs', 'Phase2_Progress_Report.docx')

doc = Document()

# ── Page margins ──
for section in doc.sections:
    section.top_margin = Cm(2.5)
    section.bottom_margin = Cm(2.5)
    section.left_margin = Cm(2.5)
    section.right_margin = Cm(2.5)

style = doc.styles['Normal']
font = style.font
font.name = 'Times New Roman'
font.size = Pt(12)
style.paragraph_format.line_spacing = 1.5
style.paragraph_format.space_after = Pt(6)


def add_heading_styled(text, level=1):
    h = doc.add_heading(text, level=level)
    for run in h.runs:
        run.font.color.rgb = RGBColor(0, 0, 0)
        run.font.name = 'Times New Roman'
    return h


def add_para(text, bold=False, italic=False, align=None, size=12, space_after=6):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    if align == 'center':
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    elif align == 'right':
        p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p.paragraph_format.space_after = Pt(space_after)
    return p


def add_table(headers, rows):
    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.style = 'Table Grid'
    table.alignment = WD_TABLE_ALIGNMENT.CENTER

    # Header row
    for i, h in enumerate(headers):
        cell = table.rows[0].cells[i]
        cell.text = ''
        run = cell.paragraphs[0].add_run(h)
        run.bold = True
        run.font.name = 'Times New Roman'
        run.font.size = Pt(10)
        # Grey background for header
        shading = cell._element.get_or_add_tcPr()
        shading_elm = shading.makeelement(qn('w:shd'), {
            qn('w:fill'): 'D9E2F3',
            qn('w:val'): 'clear'
        })
        shading.append(shading_elm)

    # Data rows
    for r_idx, row in enumerate(rows):
        for c_idx, val in enumerate(row):
            cell = table.rows[r_idx + 1].cells[c_idx]
            cell.text = ''
            run = cell.paragraphs[0].add_run(str(val))
            run.font.name = 'Times New Roman'
            run.font.size = Pt(10)

    doc.add_paragraph()  # spacing after table
    return table


# ═══════════════════════════════════════════════════════
# TITLE PAGE
# ═══════════════════════════════════════════════════════

doc.add_paragraph()
doc.add_paragraph()
doc.add_paragraph()

add_para('COAL MINE SAFETY RISK FORECASTING', bold=True, align='center', size=20, space_after=4)
add_para('USING MACHINE LEARNING', bold=True, align='center', size=20, space_after=20)

add_para('Phase 2 — Progress Report', bold=False, align='center', size=16, space_after=30)

add_para('Submitted by', align='center', size=12, space_after=4)
add_para('Bhavya David', bold=True, align='center', size=14, space_after=30)

add_para('Under the guidance of', align='center', size=12, space_after=4)
add_para('Dr. Thenmozhi S', bold=True, align='center', size=14, space_after=30)

add_para('September 2026', align='center', size=12)

doc.add_page_break()


# ═══════════════════════════════════════════════════════
# 1. INTRODUCTION
# ═══════════════════════════════════════════════════════

add_heading_styled('1. Introduction', level=1)

doc.add_paragraph(
    'Coal mining remains one of the most hazardous occupations worldwide. '
    'Despite improvements in safety regulations and technology, accidents and fatalities '
    'continue to occur at coal mines across the United States. Early identification of '
    'mines at elevated risk can help regulators and mine operators take proactive '
    'measures to prevent injuries and save lives.'
)

doc.add_paragraph(
    'This project develops a machine learning based system to forecast safety risk '
    'levels at coal mines using 25 years of historical data (2000-2025) from the U.S. '
    'Mine Safety and Health Administration (MSHA). The system classifies each mine-year '
    'into Low, Medium, or High risk categories based on predicted accident incidence rates, '
    'enabling targeted safety interventions before accidents occur.'
)


# ═══════════════════════════════════════════════════════
# 2. DATA COLLECTION
# ═══════════════════════════════════════════════════════

add_heading_styled('2. Data Collection', level=1)

doc.add_paragraph(
    'All mine safety data was obtained from the MSHA Open Data Portal '
    '(https://arlweb.msha.gov/OpenGovernmentData/OGIMSHA.asp), which is publicly '
    'available. Weather data was collected from the Open-Meteo Historical Weather API. '
    'The following eight datasets were collected:'
)

add_table(
    ['S.No.', 'Dataset', 'Description', 'Records', 'Relevance to Prediction'],
    [
        ['1', 'Accidents', 'Injury and fatality records at mines',
         '2,74,000+', 'Target variable — past accident rates used to define risk labels and create lag features'],
        ['2', 'Violations', 'Safety violations issued by MSHA inspectors',
         '30,98,000+', 'Leading indicator — mines with more violations (especially S&S type) tend to have higher accident rates'],
        ['3', 'Inspections', 'MSHA inspection events and hours',
         '11,57,000+', 'Captures regulatory oversight — inspection frequency and thoroughness relate to safety outcomes'],
        ['4', 'Production', 'Annual employment hours and coal output',
         '6,59,000+', 'Normalises accident counts into rates (per 200K hours) and captures workforce size changes'],
        ['5', 'Mines', 'Mine location, type, status, gas category',
         '92,000+', 'Underground mines carry different risks than surface mines; gas category indicates explosion potential'],
        ['6', 'Coal Dust Samples', 'Respirable dust concentration levels',
         '30,22,000+', 'High dust concentrations indicate respiratory hazards and increased explosion risk'],
        ['7', '107(a) Orders', 'Imminent danger closure orders',
         '3,900+', 'Most severe MSHA action — direct signal that a mine had an immediately dangerous condition'],
        ['8', 'Weather Data', 'Temperature, precipitation, wind, storms',
         '200', 'Extreme weather (storms, freeze-thaw cycles, flooding) contributes to roof collapses and equipment failures'],
    ]
)

doc.add_paragraph(
    'The raw data files are in pipe-delimited text format with Latin-1 encoding, '
    'totalling approximately 3 GB. Sample CSV files (200 rows each) were generated '
    'from each dataset for documentation and review purposes.'
)


# ═══════════════════════════════════════════════════════
# 3. DATA PREPROCESSING
# ═══════════════════════════════════════════════════════

add_heading_styled('3. Data Preprocessing and Integration', level=1)

add_heading_styled('3.1 Data Cleaning', level=2)

doc.add_paragraph(
    'Each raw file was read using pandas with the pipe (|) delimiter. '
    'String columns were stripped of leading/trailing whitespace and quotation marks. '
    'Numeric columns were converted from text to appropriate data types. '
    'All datasets were filtered to include only coal mines (COAL_METAL_IND = "C"), '
    'as the project scope is limited to coal mining operations.'
)

add_heading_styled('3.2 Aggregation to Mine-Year Level', level=2)

doc.add_paragraph(
    'Since the raw data contains individual event-level records (one row per accident, '
    'one row per violation, etc.), all datasets were aggregated to the mine-year level — '
    'one row per mine per year. This is the analytical unit used throughout the project. '
    'The following aggregations were performed:'
)

add_table(
    ['Dataset', 'Aggregation Method', 'Output Columns'],
    [
        ['Accidents', 'Count of accidents, fatalities, serious injuries; sum of days lost; hazard category breakdown',
         'total_accidents, fatalities, serious_injuries, days_lost, hazard_ground_roof_failure, etc.'],
        ['Production', 'Sum of hours, employees, coal tonnage across subunits; derive mine type from subunit codes',
         'total_employee_hours, total_employees, coal_production, mine_type'],
        ['Inspections', 'Count of unique inspection events; sum of inspection hours',
         'total_inspections, inspection_hours'],
        ['Violations', 'Count of violations; count of S&S violations; sum of penalties',
         'total_violations, ss_violations, total_penalties'],
    ]
)

add_heading_styled('3.3 Data Integration', level=2)

doc.add_paragraph(
    'All aggregated datasets were merged on MINE_ID and CAL_YR using the production '
    'table as the base (since it defines which mines were active in which years). '
    'Left joins were used so that mine-years with no accidents, inspections, or violations '
    'receive zero counts rather than missing values. Static mine information (location, '
    'mine type, gas category) and weather data were also joined.'
)

doc.add_paragraph(
    'Additional filters applied: year range limited to 2000-2025, and only mine-years '
    'with at least 2,000 total employee hours were retained to exclude very small or '
    'inactive operations. The final integrated dataset contains approximately 52,000 '
    'mine-year records with 50 columns.'
)


# ═══════════════════════════════════════════════════════
# 4. FEATURE ENGINEERING
# ═══════════════════════════════════════════════════════

add_heading_styled('4. Feature Engineering', level=1)

doc.add_paragraph(
    'A total of 97 features were engineered from the integrated dataset. The central '
    'design principle was preventing temporal data leakage — all features for predicting '
    'risk in year T are computed using only information from year T-1 and earlier. '
    'This ensures the model never sees the future during training.'
)

add_table(
    ['Category', 'Count', 'Description', 'Example'],
    [
        ['Lag Features', '~40', 'Values from 1 and 2 years prior',
         'lag1_total_accidents (accidents in previous year)'],
        ['Rolling Statistics', '~14', '3-year rolling average and maximum of key metrics',
         'rolling3_mean_accident_rate (avg accident rate over past 3 years)'],
        ['Trend Features', '~16', 'Year-over-year changes (absolute and percentage)',
         'violation_trend (change in violations from t-2 to t-1)'],
        ['Rate Features', '~6', 'Metrics normalised per 200,000 employee hours',
         'lag1_violation_rate (violations per 200K hours last year)'],
        ['Mine Characteristics', '~5', 'Categorical and static mine attributes',
         'mine_type (Underground/Surface), gas_category'],
        ['Current Year Context', '~16', 'Non-outcome variables for the current year',
         'total_employee_hours, total_inspections, total_violations'],
    ]
)


# ═══════════════════════════════════════════════════════
# 5. TARGET VARIABLE
# ═══════════════════════════════════════════════════════

add_heading_styled('5. Target Variable Construction', level=1)

doc.add_paragraph(
    'The target variable is a three-class risk label (Low, Medium, High) derived from '
    'the accident incidence rate, which is the standard safety metric used by MSHA and '
    'OSHA across the U.S. mining industry.'
)

p = doc.add_paragraph()
run = p.add_run('Formula: ')
run.bold = True
run.font.name = 'Times New Roman'
p.add_run('Accident Rate = (Total Accidents × 200,000) / Total Employee Hours').font.name = 'Times New Roman'

doc.add_paragraph(
    'The value 200,000 represents the approximate hours worked by 100 full-time '
    'employees in one year (100 workers × 40 hours/week × 50 weeks). '
    'Percentile-based thresholds were computed from the training data only '
    '(to prevent data leakage) and applied to all data:'
)

add_table(
    ['Risk Label', 'Condition', 'Interpretation'],
    [
        ['Low', 'Accident rate = 0', 'No accidents recorded in that year'],
        ['Medium', '0 < Accident rate ≤ 4.83', 'Below the 67th percentile of training data'],
        ['High', 'Accident rate > 4.83', 'Above the 67th percentile — elevated risk'],
    ]
)


# ═══════════════════════════════════════════════════════
# 6. MODEL TRAINING
# ═══════════════════════════════════════════════════════

add_heading_styled('6. Model Training', level=1)

add_heading_styled('6.1 Train-Test Split', level=2)

doc.add_paragraph(
    'A temporal (chronological) train-test split was used instead of random splitting. '
    'This is critical because the project aims to forecast future risk, not explain past risk. '
    'Random splitting would allow future information to leak into the training set.'
)

add_table(
    ['Parameter', 'Value'],
    [
        ['Training period', '2003 – 2020'],
        ['Testing period', '2021 – 2024'],
        ['Training samples', '26,849'],
        ['Testing samples', '3,307'],
        ['Number of features', '97'],
        ['Feature scaling', 'StandardScaler (zero mean, unit variance)'],
    ]
)

add_heading_styled('6.2 Models Used', level=2)

doc.add_paragraph(
    'Three classification algorithms were selected to provide a range from simple and '
    'interpretable to complex and high-performing:'
)

add_table(
    ['Model', 'Type', 'Rationale'],
    [
        ['Logistic Regression', 'Linear baseline',
         'Simple, interpretable, provides a performance floor for comparison'],
        ['Random Forest', 'Ensemble (bagging)',
         'Handles non-linear relationships and feature interactions well; robust to outliers'],
        ['XGBoost', 'Ensemble (boosting)',
         'Generally achieves strong performance on structured/tabular data'],
    ]
)


# ═══════════════════════════════════════════════════════
# 7. RESULTS
# ═══════════════════════════════════════════════════════

add_heading_styled('7. Results and Evaluation', level=1)

doc.add_paragraph(
    'All models were evaluated on the held-out test set (2021-2024). Key metrics are '
    'summarised below. For a safety-critical application, recall for the High-risk class '
    'is particularly important — missing a dangerous mine has more serious consequences '
    'than a false alarm.'
)

add_table(
    ['Metric', 'Logistic Regression', 'Random Forest', 'XGBoost'],
    [
        ['Accuracy', '74.6%', '74.2%', '72.9%'],
        ['F1-Score (Macro)', '0.663', '0.678', '0.663'],
        ['F1-Score (Weighted)', '0.739', '0.743', '0.730'],
        ['ROC-AUC (Macro)', '0.861', '0.880', '0.879'],
        ['High Risk — Recall', '40.2%', '49.2%', '47.7%'],
        ['High Risk — Precision', '60.8%', '59.5%', '56.4%'],
        ['High Risk — F1 Score', '48.4%', '53.9%', '51.7%'],
    ]
)

doc.add_paragraph(
    'The Random Forest classifier achieved the best overall performance with a ROC-AUC '
    'of 0.880 and the highest recall for high-risk mines at 49.2%. This means the model '
    'correctly identifies roughly half of all mines that went on to have elevated accident '
    'rates. While there is room for improvement, this is a meaningful result given that '
    'we are predicting genuinely unseen future years using a strict temporal split.'
)


# ═══════════════════════════════════════════════════════
# 8. ADDITIONAL COMPONENTS
# ═══════════════════════════════════════════════════════

add_heading_styled('8. Additional System Components', level=1)

add_heading_styled('8.1 Model Explainability (SHAP)', level=2)
doc.add_paragraph(
    'SHAP (SHapley Additive exPlanations) was integrated to provide interpretability. '
    'For each prediction, SHAP identifies which features contributed most to the model\'s '
    'decision. For example, it might indicate that a mine was classified as High risk '
    'primarily because of its rising violation trend and high accident count in the '
    'previous year. This makes the system\'s reasoning transparent and auditable.'
)

add_heading_styled('8.2 What-If Scenario Engine', level=2)
doc.add_paragraph(
    'A what-if analysis module was built that allows users to modify input '
    'conditions and observe how the model\'s predicted risk changes. For instance, '
    'a user can ask "What happens to the risk prediction if we double the number of '
    'inspections?" The engine adjusts the input features accordingly and returns updated '
    'risk probabilities. This helps mine operators and regulators explore hypothetical '
    'safety interventions.'
)

add_heading_styled('8.3 Database', level=2)
doc.add_paragraph(
    'A SQLite database was set up and seeded with the processed data. The schema includes '
    'a mines table for static mine information and a mine_years table for the core '
    'analytical records. This provides structured storage for the backend API.'
)

add_heading_styled('8.4 Backend API', level=2)
doc.add_paragraph(
    'A REST API was built using the FastAPI framework in Python. It serves endpoints '
    'for dashboard statistics, mine search and exploration, risk prediction, trend analysis, '
    'hazard breakdowns, model performance comparison, and what-if scenario analysis. '
    'The API loads the trained models at startup and serves predictions in real time.'
)

add_heading_styled('8.5 Frontend Dashboard', level=2)
doc.add_paragraph(
    'An interactive web dashboard was developed using React and Vite. The dashboard '
    'consists of eight pages:'
)

add_table(
    ['Page', 'Functionality'],
    [
        ['Dashboard', 'Summary statistics, risk distribution overview, key indicators'],
        ['Mine Explorer', 'Search and browse mines with state and type filters'],
        ['Mine Detail', 'Detailed historical view of a single mine\'s safety record'],
        ['Risk Prediction', 'Predict the risk level for a selected mine'],
        ['Risk Trends', 'Visualise how safety trends have changed over the years'],
        ['Hazard Analysis', 'Breakdown of accidents by hazard type (roof falls, machinery, etc.)'],
        ['Model Performance', 'Side-by-side comparison of all three trained models'],
        ['What-If Analysis', 'Interactive scenario testing with adjustable parameters'],
    ]
)

add_heading_styled('8.6 End-to-End Pipeline', level=2)
doc.add_paragraph(
    'A master pipeline script (run_pipeline.py) executes the entire workflow in sequence: '
    'data integration, feature engineering, target construction, temporal splitting, '
    'model training, evaluation, and saving of results. The complete pipeline can be '
    'run with a single command: python run_pipeline.py.'
)


# ═══════════════════════════════════════════════════════
# 9. TECHNOLOGIES
# ═══════════════════════════════════════════════════════

add_heading_styled('9. Technologies Used', level=1)

add_table(
    ['Category', 'Technology'],
    [
        ['Programming Language', 'Python, JavaScript'],
        ['Data Processing', 'Pandas, NumPy'],
        ['Machine Learning', 'Scikit-learn, XGBoost'],
        ['Model Explainability', 'SHAP'],
        ['Backend Framework', 'FastAPI'],
        ['Frontend Framework', 'React (Vite)'],
        ['Database', 'SQLite'],
        ['Visualisation', 'Plotly, Matplotlib, Seaborn'],
    ]
)


# ═══════════════════════════════════════════════════════
# 10. FUTURE WORK
# ═══════════════════════════════════════════════════════

add_heading_styled('10. Future Work', level=1)

doc.add_paragraph(
    'The following tasks are planned for the next phase of the project:'
)

tasks = [
    'Hyperparameter tuning to improve high-risk recall',
    'Cross-validation for more robust performance estimation',
    'Frontend integration testing and UI refinements',
    'Deployment of the application to a cloud platform',
    'Comprehensive unit and integration tests',
    'Final project report and documentation',
]
for t in tasks:
    p = doc.add_paragraph(t, style='List Bullet')
    for run in p.runs:
        run.font.name = 'Times New Roman'
        run.font.size = Pt(12)


# ═══════════════════════════════════════════════════════
# SAVE
# ═══════════════════════════════════════════════════════

doc.save(OUTPUT_PATH)
print(f"Word document saved to: {OUTPUT_PATH}")
