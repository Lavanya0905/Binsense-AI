import os
import json
from openai import OpenAI

def generate_summary(data):

    if not data:
        return {"summary": "No bin data available."}

    top_bins = sorted(
        data,
        key=lambda x: x.get("risk_score", 0),
        reverse=True
    )[:3]

    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        # No key provided → fallback immediately
        return {
            "summary": "AI summary unavailable (no API key provided). System analytics recommend immediate dispatch for high-risk bins.",
            "source": "fallback-no-key"
        }

    prompt = f"""
You are an urban waste management AI assistant.

Based on the following bin risk data:
{json.dumps(top_bins, indent=2)}

Provide:
1. Brief risk analysis
2. Priority action recommendation
3. Zones needing immediate attention
"""

    try:
        client = OpenAI(api_key=api_key)

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3,
        )

        return {
            "summary": response.choices[0].message.content,
            "source": "openai"
        }

    except Exception:
        return {
            "summary": "AI service temporarily unavailable. Based on current analytics, high-risk bins require immediate attention.",
            "source": "fallback-error"
        }