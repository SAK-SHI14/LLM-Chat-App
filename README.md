# Placement Prep Bot

A Streamlit-based AI assistant designed to help students prepare for placement interviews. It integrates with an LLM and logs conversations to Google Sheets.

## Features
- **Mock Interviewer**: Simulates a behavioral interview with a hiring manager.
- **Resume Reviewer**: Analyzes resume content for impact and ATS compliance.
- **Technical Mentor**: Asks coding questions and reviews solutions.
- **General Chat**: Open-ended assistance for placement queries.

## Setup

1.  **Install Dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

2.  **Environment Variables:**
    - Ensure you have a `service_account.json` in the `credentials` folder.
    - Set the `HF_TOKEN` environment variable for the Hugging Face API.

3.  **Run the App:**
    ```bash
    streamlit run app.py
    ```
