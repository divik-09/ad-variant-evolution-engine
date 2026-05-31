import random
import pandas as pd
from typing import List

def simulate_feedback_loop(variants: List[dict]) -> pd.DataFrame:
    """
    Incorporates CTR/CVR feedback loops as the core signal to evaluate performance.
    Simulates user reactions across tone, format, and messaging variables.
    """
    evaluated_data = []
    
    for var in variants:
        # Base conversion metrics influenced by messaging alignments
        base_ctr = 0.025
        base_cvr = 0.012
        
        # Add weights based on strategic variables (simulating market alignment metrics)
        if var["tone"] in ["Elegant", "Sophisticated"]:
            base_ctr += 0.015
        if var["messaging_variable"] == "Scarcity":
            base_cvr += 0.008
            
        # Add slight statistical noise to represent real-world ad deployment testing
        ctr = round(base_ctr + random.uniform(-0.005, 0.005), 4)
        cvr = round(base_cvr + random.uniform(-0.003, 0.003), 4)
        score = round((ctr * 0.4) + (cvr * 0.6) * 100, 2) # Weighted composite score
        
        var_metrics = var.copy()
        var_metrics.update({"simulated_ctr": ctr, "simulated_cvr": cvr, "performance_score": score})
        evaluated_data.append(var_metrics)
        
    return pd.DataFrame(evaluated_data)

def evolve_high_performing_patterns(df_evaluated: pd.DataFrame) -> List[str]:
    """Identifies insights from high-performing variants to seed the next generation loop."""
    top_performers = df_evaluated.sort_values(by="performance_score", ascending=False).head(2)
    
    insights = []
    for _, row in top_performers.iterrows():
        insights.append(f"High performance discovered: Combine the {row['tone']} tone with a focus on {row['messaging_variable']}.")
    return insights