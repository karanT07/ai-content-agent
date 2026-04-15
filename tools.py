import json
from config import client

def fetch_topic_data(topic):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{
            "role": "user",
            "content": f"Give deep research insights on {topic}"
        }]
    )
    return response.choices[0].message.content


def generate_blog(topic, research):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{
            "role": "user",
            "content": f"Write a detailed blog on {topic} using:\n{research}"
        }]
    )
    return response.choices[0].message.content


def optimize_content(content, tone):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{
            "role": "user",
            "content": f"Rewrite this in {tone} tone:\n{content}"
        }]
    )
    return response.choices[0].message.content


def generate_multi_content(topic, research):
    prompt = f"""
    Generate content in STRICT JSON format.

    Output format:
    {{
        "blog": "...",
        "linkedin": "...",
        "twitter": "..."
    }}

    Rules:
    - Blog should be detailed
    - LinkedIn should be professional and engaging
    - Twitter should be a thread (3-5 tweets)
    - DO NOT add anything outside JSON

    Topic: {topic}
    Data: {research}
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7
    )

    content = response.choices[0].message.content

    try:
        return json.loads(content)  # 🔥 converts string → dict
    except:
        # fallback if model messes up JSON
        return {
            "blog": content,
            "linkedin": "Parsing failed",
            "twitter": "Parsing failed"
        }