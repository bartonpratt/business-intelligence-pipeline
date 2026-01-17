import os
import matplotlib.pyplot as plt

OUTPUT_DIR = "outputs/plots"
os.makedirs(OUTPUT_DIR, exist_ok=True)


def plot_bar(data: dict, title: str, ylabel: str, filename: str):
    plt.figure()
    plt.bar(data.keys(), data.values())
    plt.title(title)
    plt.ylabel(ylabel)
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()

    path = os.path.join(OUTPUT_DIR, filename)
    plt.savefig(path)
    plt.close()

    return path


def generate_all_charts(summary):
    paths = {}

    paths["dept_revenue"] = plot_bar(
        summary.department_summary["revenue"],
        "Revenue by Department",
        "Revenue",
        "revenue_by_department.png"
    )

    paths["region_sales"] = plot_bar(
        summary.region_summary["sales"],
        "Sales by Region",
        "Sales",
        "sales_by_region.png"
    )

    return paths
