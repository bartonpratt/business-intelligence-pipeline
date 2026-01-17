from loaders import (
    PostgresLoader,
    GoogleSheetLoader,
    CSVLoader,
    load_with_fallback
)
import os
import pandas as pd
from ai.generate_insights import generate_insights
from processing.analysis import analyze_data
from processing.clean import clean_data
from logs.logger_utils import setup_logger, RUN_ID
from dotenv import load_dotenv
import google.generativeai as genai
from visuals.charts import generate_all_charts
from outputs.pdf_report import generate_pdf
from tests.frozen_summary import get_frozen_summary


# =========================
# ENV & GEMINI SETUP
# =========================
load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
GEMINI_MODEL = genai.GenerativeModel("gemini-2.5-flash")
REPORT_ONLY_MODE = True
FREEZE_AI_OUTPUT = True

# =========================
# LOGGING SETUP
# =========================
logger = setup_logger()


logger.info("=== Pipeline started ===")



# =========================
# BASIC INFO FUNCTION
# =========================
# def basic_info(df):
#     return {
#         "rows": df.shape[0],
#         "columns": df.shape[1],
#         "column_names": df.columns.tolist()
#     }




def run_pipeline(
    source: str = "auto",
    report_only: bool = True,
    freeze_ai: bool = True
):
    logger = setup_logger()
    logger.info("=== Pipeline started ===")

    try:
        if report_only:
            summary = get_frozen_summary()
            logger.info("Using frozen AnalysisSummary for report debugging")
        else:
            sources = []

            if source in ("database", "auto"):
                sources.append(
                    PostgresLoader(
                        connection_url=os.getenv("POSTGRES_URL"),
                        table="employees"
                    )
                )

            if source in ("sheet", "auto"):
                sources.append(
                    GoogleSheetLoader(os.getenv("GOOGLE_SHEET_CSV_URL"))
                )

            if source in ("csv", "auto"):
                sources.append(CSVLoader("data/input.csv"))

            df = load_with_fallback(sources)
            df = clean_data(df)
            summary = analyze_data(df)

        if freeze_ai:
            from tests.frozen_insights import get_frozen_insights
            insights = get_frozen_insights()
            logger.info("Using frozen AI insights for report debugging")
        else:
            insights = generate_insights(summary)

        chart_paths = generate_all_charts(summary)

        pdf_path = generate_pdf(
            run_id=RUN_ID,
            summary=summary,
            insights=insights,
            chart_paths=chart_paths
        )

        logger.info("PDF report generated", {"path": pdf_path})
        return pdf_path

    except Exception as e:
        logger.exception("Pipeline execution failed")
        raise
