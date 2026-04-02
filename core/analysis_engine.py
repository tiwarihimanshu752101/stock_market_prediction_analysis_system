import random

def analyze(product):
    product = product.lower()

    dependency_map = {
        "petrol": [
            "Increase in transport cost",
            "Logistics expenses rise across industries",
            "Raw material cost increases",
            "Inflation pressure on economy",
            "Consumer goods become expensive"
        ],
        "diesel": [
            "Heavy transport cost increases",
            "Agriculture cost rises",
            "Supply chain disruption",
            "Industrial production cost increases",
            "Food prices may rise"
        ],
        "cement": [
            "Construction demand drives price",
            "Infrastructure projects impact growth",
            "Fuel cost affects manufacturing",
            "Real estate dependency high",
            "Government policies impact demand"
        ],
        "steel": [
            "Construction and infra dependency",
            "Auto industry impact",
            "Global demand influences pricing",
            "Raw material cost fluctuation",
            "Export-import policies impact"
        ],
        "bank": [
            "Interest rates affect lending",
            "Economic growth impacts demand",
            "Inflation affects loan repayment",
            "Stock market sentiment influences banks",
            "Government policies affect liquidity"
        ]
    }

    # Default generic analysis
    generic_points = [
        "Supply chain impact detected",
        "Demand and supply imbalance",
        "Global market influence",
        "Economic indicators dependency",
        "Sectoral linkage observed"
    ]

    points = dependency_map.get(product, generic_points)

    # Add randomness (pro feel)
    extra_insights = [
        "Market volatility may increase",
        "Investor sentiment plays a key role",
        "Short-term fluctuations expected",
        "Long-term trend depends on macro factors"
    ]

    points = points + random.sample(extra_insights, 2)

    # Smart conclusion
    if product in dependency_map:
        conclusion = f"{product.upper()} has strong multi-sector impact affecting pricing and demand."
    else:
        conclusion = f"{product.upper()} shows indirect market influence across sectors."

    return points[:6], conclusion