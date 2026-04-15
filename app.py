import gradio as gr
from agents import run_agents

def chat(user_input, history):
    if history is None:
        history = []

    result = run_agents(user_input)

    response = f"""
## 📝 Blog
{result['outputs']['blog']}

---

## 💼 LinkedIn
{result['outputs']['linkedin']}

---

## 🐦 Twitter Thread
{result['outputs']['twitter']}

---

**Tone:** {result['tone']}
"""

    history.append({"role": "user", "content": user_input})
    history.append({"role": "assistant", "content": response})
    return "", history

with gr.Blocks() as demo:
    chatbot = gr.Chatbot()
    msg = gr.Textbox(placeholder="Enter topic or style...")

    msg.submit(chat, [msg, chatbot], [msg, chatbot])

demo.launch()