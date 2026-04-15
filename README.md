# 🚀 AI Content Creator Agent

An intelligent multi-agent system built using the OpenAI API that generates high-quality content across multiple formats (Blog, LinkedIn, Twitter) with adaptive tone and memory.

---

## 📌 Overview

This project demonstrates a **multi-agent architecture** where specialized agents collaborate to generate, refine, and optimize content dynamically.

The system integrates:

* Research capabilities
* Content generation
* Tone-based optimization
* Persistent memory
* Interactive UI using Gradio

---

## 🧠 Architecture

```text
User Input
   ↓
Memory Module (tone detection & history)
   ↓
Research Agent → fetch_topic_data()
   ↓
Writer Agent → generate_multi_content()
   ↓
Editor Agent → optimize_content()
   ↓
Structured Output (JSON)
   ↓
Gradio Chat Interface
```

---

## ⚙️ Features

* 🤖 Multi-agent collaboration (Researcher, Writer, Editor)
* 🛠️ Tool-based architecture (LLM-powered functions)
* 🧠 Persistent memory (tone adaptation across sessions)
* 🧾 Structured JSON output
* 📝 Multi-format generation:

  * Blog
  * LinkedIn post
  * Twitter thread
* 🎨 Interactive chat UI (Gradio)
* 🔐 Secure API key handling using `.env`

---

## 📂 Project Structure

```
ai-content-agent/
│── app.py              # Gradio UI
│── agents.py           # Agent orchestration
│── tools.py            # Tool functions (LLM calls)
│── memory.py           # Persistent memory
│── config.py           # API configuration
│── .env                # API key (not pushed)
│── .gitignore
│── README.md
```

---

## 🚀 Getting Started

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/ai-content-agent.git
cd ai-content-agent
```

---

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 3️⃣ Set Environment Variables

Create a `.env` file:

```env
OPENAI_API_KEY=your_api_key_here
```

---

### 4️⃣ Run the Application

```bash
python app.py
```

Open in browser:

```
http://127.0.0.1:7860
```

---

## 🧪 Example Inputs

* `AI in healthcare`
* `Blockchain in education make it funny`
* `Climate change professional tone`

---

## 📊 Sample Output (Structured)

```json
{
  "blog": "...",
  "linkedin": "...",
  "twitter": "..."
}
```

---

## 🧠 Memory System

The system remembers user preferences such as tone:

* Formal
* Humorous
* Informative

This enables **context-aware content generation** across sessions.

---

## 🔒 Security Best Practices

* API keys are stored in `.env`
* `.env` is excluded using `.gitignore`
* No secrets are hardcoded

---

## 🎯 Tech Stack

* Python
* OpenAI API
* Gradio
* JSON / Pydantic (optional)

---

## 🚀 Future Improvements

* 🌐 Real-time web search integration
* 📄 Export content as PDF
* ⚡ Streaming responses
* 🎨 Advanced UI (dashboard-style)
* 🧩 Full OpenAI Agents SDK integration

---

## 🤝 Contributing

Contributions are welcome! Feel free to fork the repo and submit a pull request.

---

## ⭐ Acknowledgment

Built as part of an AI Agents SDK assignment to demonstrate real-world intelligent system design.

---

## 📬 Contact

For queries or collaboration:

* GitHub: https://github.com/your-username

---

⭐ If you found this useful, consider giving it a star!
