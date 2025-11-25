# =============================================================================
# VULNERABILITY DETECTION - RESULTS DASHBOARD
#
# To run:
# 1. Open your terminal or command prompt
# 2. Install libraries: pip install streamlit pillow
# 3. Run this file: streamlit run app.py
# =============================================================================

import streamlit as st
from PIL import Image

# --- 1. PAGE CONFIGURATION ---
# Sets the browser tab title, icon, and a wide layout
st.set_page_config(
    page_title="CNN-RF Vulnerability Detection",
    page_icon="🛡️",
    layout="wide"
)

# --- 2. TITLE AND OVERVIEW ---
st.title("A Hybrid CNN-Random Forest Model for Multi-Language Vulnerability Detection")

st.markdown("""
This dashboard presents the performance and evaluation metrics of a novel hybrid model 
for source code vulnerability detection. The system combines a **1D Convolutional Neural Network (CNN)** for automated feature extraction with a **Random Forest (RF) classifier** for robust classification.
""")

# 3. MODEL PERFORMANCE METRICS
# Using markdown for the header removes the chainlink icon
st.markdown("## 📈 Model Performance")
st.write("The model was trained on a dataset of vulnerable and fixed code snippets across multiple languages and evaluated on an unseen 20% test split.")

# Main Accuracy Metric, placed in a column to give it emphasis
col1, col2, col3 = st.columns([1,2,1])
with col1:
    st.metric(label="**Overall Test Accuracy**", value="96.25 %")

# --- 4. CLASSIFICATION DETAILS ---
# Using an expander to keep the dashboard clean
with st.expander("Show Detailed Classification Metrics"):
    st.subheader("Classification Report")
    st.write("The report details the model's precision, recall, and f1-score for each class.")
    
    # This note explains the '0' and '1' from the file
    st.info("**Note:** `0` = Non-Vulnerable (Safe Code)  |  `1` = Vulnerable Code")
    
    # Define the classification report with correct Markdown table alignment
    # This replaces the unaligned st.code(report_text) and file reading.
    classification_report_markdown = """
| | **precision** | **recall** | **f1-score** | **support** |
| :---: | :---: | :---: | :---: | :---: |
| **0** | 0.93 | 1.00 | 0.96 | 7000 |
| **1** | 1.00 | 0.93 | 0.96 | 7000 |
| **accuracy** | | | **0.96** | 14000 |
| **macro avg** | 0.97 | 0.96 | 0.96 | 14000 |
| **weighted avg** | 0.97 | 0.96 | 0.96 | 14000 |
"""
    
    # Display the report using st.markdown() to render the aligned table
    st.markdown(classification_report_markdown)

# --- 5. VISUALIZATIONS ---
st.markdown("## 📊 Visualizations")
st.write("The following visualizations illustrate the learning process and final performance.")

st.markdown("---")

# First graph (stacked vertically)
st.markdown("### Training & Validation History")
st.write("This shows how the DL feature extractor learned over 10 epochs.")
try:
    img_history = Image.open("training_history.png")
    st.image(img_history, use_container_width=True, 
             caption="Accuracy and Loss curves for the 1D-CNN feature extractor.")
except FileNotFoundError:
    st.error("`training_history.png` not found.")
    st.info("Please run the 'save results' cell in your Jupyter Notebook.")

st.markdown("---")

# Second graph (stacked below the first)
st.markdown("### Hybrid Model Confusion Matrix")
st.write("This shows the final hybrid model's predictions on the test set.")
try:
    img_cm = Image.open("confusion_matrix.png")
    st.image(img_cm, use_container_width=True, 
             caption="Heatmap showing the hybrid model's predictions (True/False Positives & Negatives).")
except FileNotFoundError:
    st.error("`confusion_matrix.png` not found.")
    st.info("Please run the 'save results' cell in your Jupyter Notebook.")
        
# --- 6. FOOTER ---
st.markdown("---")
st.markdown("This analysis demonstrates the high-accuracy potential of hybrid deep learning and machine learning models in static code analysis for cybersecurity.")