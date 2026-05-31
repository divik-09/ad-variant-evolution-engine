import os
import json
from openai import OpenAI
from pydantic import BaseModel, Field
from typing import List

# Define structured output layout to surface creative insights (Resume Point 4)
class AdVariant(BaseModel):
    variant_id: str = Field(description="Unique identifier for the ad variant, e.g., VAR_001")
    tone: str = Field(description="The tone of voice used (e.g., Elegant, Bold, Sophisticated, Minimalist)")
    format_type: str = Field(description="The visual/text structure format (e.g., Storytelling, Hook-Value-CTA, Question)")
    messaging_variable: str = Field(description="The core angle focused on (e.g., Scarcity, Heritage, Status)")
    headline: str = Field(description="The main hook or headline of the ad")
    body_copy: str = Field(description="The main descriptive ad text copy")
    cta: str = Field(description="The call to action text")

class CreativeEngineOutput(BaseModel):
    variants: List[AdVariant]

def generate_initial_variants(brief_path: str, count: int = 5) -> List[dict]:
    """Generates initial ad variants based on a product brief using OpenAI."""
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY", "mock-key-for-now"))
    
    with open(brief_path, "r") as f:
        brief = json.load(f)
        
    prompt = f"Based on this product brief: {json.dumps(brief)}, generate {count} diverse ad creative variants."
    
    # In a real run, this calls OpenAI. For local setup/testing without billing, we mock or call:
    try:
        completion = client.beta.chat.completions.parse(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are an expert growth marketing copywriter specializing in structured asset generation."},
                {"role": "user", "content": prompt}
            ],
            response_format=CreativeEngineOutput,
        )
        # Parse and return as standard Python dicts
        return [v.model_dump() for v in completion.choices[0].message.parsed.variants]
    except Exception:
        # Graceful fallback mock generation to make the pipeline run instantly
        print("⚠️ OpenAI API key not set or invalid. Running pipeline with simulated generation engine...")
        return [
            {
                "variant_id": f"VAR_00{i+1}",
                "tone": ["Elegant", "Sophisticated", "Minimalist"][i % 3],
                "format_type": ["Hook-Value-CTA", "Storytelling"][i % 2],
                "messaging_variable": ["Scarcity", "Heritage", "Exclusivity"][i % 3],
                "headline": f"Whisper Luxury: The Edition of 264 - Variant {i+1}",
                "body_copy": f"Crafted for those who value what is unsaid. Own one of only 264 individually numbered pieces. Uncompromising quality meets artisan mastery.",
                "cta": "Explore the Collection"
            } for i in range(count)
        ]