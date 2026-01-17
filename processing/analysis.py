import pandas as pd
from core.schemas import AnalysisSummary, TopEmployee


def analyze_data(df: pd.DataFrame) -> AnalysisSummary:
    # Derived metrics
    df["lead_to_sale"] = df["sales"] / df["leads"].replace(0, 1)
    df["sale_to_transaction"] = df["transactions"] / df["sales"].replace(0, 1)

    # df["lead_to_sale"] = df["sales"] / df["leads"]
    # df["sale_to_transaction"] = df["transactions"] / df["sales"]

    # Totals
    total_leads = int(df["leads"].sum())
    total_sales = int(df["sales"].sum())
    total_transactions = int(df["transactions"].sum())
    total_revenue = float(df["revenue"].sum())
    avg_revenue = float(df["revenue"].mean())

    # Top employee
    top_emp_row = df.sort_values("revenue", ascending=False).iloc[0]
    top_employee = TopEmployee(
        name=top_emp_row["employee_name"],
        id=top_emp_row["employee_id"],
        revenue=float(top_emp_row["revenue"]),
        leads=int(top_emp_row["leads"]),
        sales=int(top_emp_row["sales"]),
    )

    # Department summary
    dept_summary = (
        df.groupby("department")[["leads", "sales", "transactions", "revenue"]]
        .sum()
        .to_dict()
    )

    # Region summary
    region_summary = (
        df.groupby("region")[["leads", "sales", "transactions", "revenue"]]
        .sum()
        .to_dict()
    )

    # Top department & region
    top_department = (
        df.groupby("department")["revenue"].sum().idxmax()
    )
    top_region = (
        df.groupby("region")["revenue"].sum().idxmax()
    )

    # Hire date cohort
    top_hire_date = None
    if "hire_date" in df.columns:
        top_hire_date = (
            df.groupby("hire_date")["revenue"]
            .sum()
            .idxmax()
            .isoformat()
        )

    return AnalysisSummary(
        total_leads=total_leads,
        total_sales=total_sales,
        total_transactions=total_transactions,
        total_revenue=total_revenue,
        avg_revenue=avg_revenue,
        top_employee=top_employee,
        top_department=top_department,
        top_region=top_region,
        top_hire_date=top_hire_date,
        department_summary=dept_summary,
        region_summary=region_summary,
    )
