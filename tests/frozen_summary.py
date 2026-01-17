from core.schemas import AnalysisSummary, TopEmployee

def get_frozen_summary() -> AnalysisSummary:
    return AnalysisSummary(
        total_leads=390,
        total_sales=190,
        total_transactions=164,
        total_revenue=47000.0,
        avg_revenue=9400.0,

        top_employee=TopEmployee(
            name="Ama Mensah",
            id="E123",
            revenue=15000.0,
            leads=120,
            sales=60,
        ),

        top_department="Sales",
        top_region="West",
        top_hire_date="2022-01-15",

        department_summary={
            "leads": {"Sales": 320, "HR": 40, "IT": 30},
            "sales": {"Sales": 160, "HR": 20, "IT": 10},
            "transactions": {"Sales": 138, "HR": 18, "IT": 8},
            "revenue": {"Sales": 40000, "HR": 4000, "IT": 3000},
        },

        region_summary={
            "leads": {"West": 160, "East": 90, "North": 30, "South": 110},
            "sales": {"West": 80, "East": 45, "North": 10, "South": 55},
            "transactions": {"West": 68, "East": 40, "North": 8, "South": 48},
            "revenue": {"West": 19000, "East": 11200, "North": 3000, "South": 13800},
        },
    )
