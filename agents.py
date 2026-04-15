from tools import fetch_topic_data, optimize_content, generate_multi_content
from memory import update_memory

def run_agents(user_input):
    memory = update_memory(user_input)
    tone = memory["tone"]

    # Research
    research = fetch_topic_data(user_input)

    # Multi-format content (JSON)
    content = generate_multi_content(user_input, research)

    # Optimize EACH format separately
    optimized_blog = optimize_content(content["blog"], tone)
    optimized_linkedin = optimize_content(content["linkedin"], tone)
    optimized_twitter = optimize_content(content["twitter"], tone)

    return {
        "topic": user_input,
        "tone": tone,
        "outputs": {
            "blog": optimized_blog,
            "linkedin": optimized_linkedin,
            "twitter": optimized_twitter
        }
    }