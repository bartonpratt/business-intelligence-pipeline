from pydantic import BaseModel
from typing import Dict, Any, Optional, List


class TopEmployee(BaseModel):
    name: str
    id: str
    revenue: float
    leads: int
    sales: int


class AnalysisSummary(BaseModel):
    total_leads: int
    total_sales: int
    total_transactions: int
    total_revenue: float
    avg_revenue: float

    top_employee: TopEmployee
    top_department: str
    top_region: str
    top_hire_date: Optional[str]

    department_summary: Dict[str, Any]
    region_summary: Dict[str, Any]

class AIInsights(BaseModel):
    overview: str
    key_patterns: List[str]
    risks: List[str]
    recommendations: List[str]

