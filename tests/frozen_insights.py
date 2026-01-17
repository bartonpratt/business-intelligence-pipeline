from core.schemas import AIInsights

def get_frozen_insights() -> AIInsights:
    return AIInsights(
        overview=(
            "Overall performance is strong, driven primarily by the Sales "
            "department in the West region. Revenue concentration indicates "
            "a healthy lead-to-sale conversion but exposes dependency risk."
        ),

        key_patterns=[
            "Sales department contributes over 80% of total revenue",
            "West region consistently outperforms other regions",
            "Lead-to-sale conversion is stable across departments"
        ],

        recommendations=[
            "Replicate Sales department strategies in underperforming regions.",
            "Invest in lead generation for HR and IT departments.",
            "Reduce revenue concentration by expanding high-performing teams."
        ],

        risks=[
            "Over-reliance on a single department for revenue",
            "Potential saturation in the West region"
        ]
    )
