import os
import pandas as pd
from generator import generate_initial_variants
from evaluator import simulate_feedback_loop, evolve_high_performing_patterns

def run_pipeline():
    print("🚀 Initializing Ad Variant Evolution Engine Pipeline...")
    
    brief_file = os.path.join("data", "brand_creative_brief.json")
    
    print("Stage 1: Parsing creative brief and generating variations via structured LLM layer...")
    variants = generate_initial_variants(brief_file, count=5)
    print(f" Successfully generated {len(variants)} creative variants.")
    
    print("\nStage 2: Injecting performance feedback signals (CTR/CVR loops)...")
    df_results = simulate_feedback_loop(variants)
    
    print("\n📊 Outlining Evaluated Creative Insights Layer:")
    print(df_results[["variant_id", "tone", "messaging_variable", "simulated_ctr", "simulated_cvr", "performance_score"]])
    
    print("\nStage 3: Extracting insights from core evolutionary signals...")
    next_cycle_insights = evolve_high_performing_patterns(df_results)
    for insight in next_cycle_insights:
        print(f"💡 [Insight] {insight}")
        
    os.makedirs("output", exist_ok=True)
    df_results.to_csv("output/evaluated_variants.csv", index=False)
    print("\n Pipeline execution completed successfully. Output saved to 'output/evaluated_variants.csv'.")

if __name__ == "__main__":
    run_pipeline()