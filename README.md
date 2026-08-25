# 🌍 AI Multi-Agent Travel Planner

An AI-powered travel planning application built with **Python, LangGraph, Groq, and Streamlit**.

The system uses multiple specialized AI agents to create a travel plan, evaluate whether it fits the user's budget, revise unrealistic plans, and generate a final day-by-day itinerary.

---

## 🚀 Overview

Traditional LLM travel planners usually generate a single response from a single prompt.

This project uses a **multi-agent workflow** instead.

Each agent has a specific responsibility:

* 🧭 **Planner Agent** — creates the initial travel plan
* 💰 **Budget Agent** — evaluates whether the plan fits the requested budget
* 🔀 **Supervisor / Router** — decides whether the plan should continue or be revised
* 🔄 **Replanner Agent** — optimizes plans that exceed the user's budget
* 📅 **Itinerary Agent** — produces the final day-by-day itinerary

The workflow is orchestrated using **LangGraph**.

---

## 🧠 Multi-Agent Architecture

```text
                    START
                      │
                      ▼
               🧭 Planner Agent
                      │
                      ▼
               💰 Budget Agent
                      │
                      ▼
              🔀 Conditional Router
                 /             \
                /               \
       FEASIBLE / TIGHT     NOT_FEASIBLE
              │                  │
              │                  ▼
              │           🔄 Replanner Agent
              │                  │
              │                  ▼
              │           💰 Budget Agent
              │                  │
              │                  ▼
              │            🔀 Re-evaluate
              │                  │
              │              max 2 loops
              │                  │
              └──────────┬───────┘
                         ▼
                  📅 Itinerary Agent
                         │
                         ▼
                        END
```

The system supports a controlled self-correction loop.

If the Budget Agent determines that the initial plan is not feasible, LangGraph routes the workflow to the Replanner Agent.

The revised plan is then evaluated again.

To prevent infinite loops, the system allows a maximum of **two replanning attempts**.

---

## ✨ Features

* Multi-agent AI architecture
* Conditional routing with LangGraph
* Automated budget validation
* Self-correcting travel plans
* Controlled replanning loop
* Day-by-day itinerary generation
* Dynamic origin and destination input
* User-defined trip duration
* User-defined travel budget
* Interactive Streamlit interface
* Groq-hosted LLM inference
* Environment-based API key management

---

## 🛠️ Tech Stack

| Technology        | Purpose                            |
| ----------------- | ---------------------------------- |
| Python            | Core application                   |
| LangGraph         | Multi-agent workflow orchestration |
| Groq API          | LLM inference                      |
| OpenAI Python SDK | OpenAI-compatible Groq API client  |
| Streamlit         | Web interface                      |
| Pydantic          | Data handling                      |
| python-dotenv     | Environment variable management    |

---

## 📁 Project Structure

```text
travel-agent/
│
├── app/
│   ├── agents/
│   │   ├── planner_agent.py
│   │   ├── budget_agent.py
│   │   ├── replanner_agent.py
│   │   └── itinerary_agent.py
│   │
│   ├── api/
│   ├── graph/
│   │   ├── state.py
│   │   └── travel_graph.py
│   │
│   ├── models/
│   ├── prompts/
│   └── services/
│
├── .env
├── .gitignore
├── main.py
├── streamlit_app.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
└── README.md
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/miliufo/ai-multi-agent-travel-planner.git
cd travel-agent
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

### 3. Activate the environment

On macOS / Linux:

```bash
source .venv/bin/activate
```

On Windows:

```bash
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key_here
```

You can create an API key from the Groq Developer Console.

> Never commit your `.env` file or API keys to GitHub.

---

## ▶️ Run the Application

Start the Streamlit interface:

```bash
streamlit run streamlit_app.py
```

Then open the local Streamlit URL shown in your terminal.

Usually:

```text
http://localhost:8501
```

---

## 🖥️ Example Input

```text
Origin: Bratislava
Destination: Rome
Duration: 4 days
Budget: €350
```

The system will:

1. Generate an initial travel plan.
2. Evaluate the estimated costs.
3. Determine whether the budget is feasible.
4. Replan the trip when necessary.
5. Re-check the revised budget.
6. Generate a final itinerary.

---

## 🔄 Example Agent Flow

```text
User Input
    ↓
Planner Agent
    ↓
Budget Agent
    ↓
NOT_FEASIBLE
    ↓
Replanner Agent
    ↓
Budget Agent
    ↓
TIGHT
    ↓
Itinerary Agent
    ↓
Final Travel Plan
```

---

## ⚠️ Current Limitations

The application currently relies on LLM-generated travel estimates.

It does **not yet retrieve real-time data** for:

* flight prices
* hotel availability
* train or bus fares
* attraction ticket prices
* weather
* opening hours

Therefore, prices shown by the agents should be treated as estimates rather than verified live prices.

---

## 🔮 Future Improvements

Potential future improvements include:

* Real-time flight search API
* Hotel search integration
* Weather API integration
* Maps and location tools
* Real-time attraction information
* Persistent trip history
* User authentication
* Agent tool calling
* Structured travel data
* Map-based itinerary visualization
* Deployment to cloud infrastructure

---

## 🎯 Project Goal

The goal of this project is to demonstrate how a travel planning problem can be solved using an **agentic AI architecture rather than a single LLM prompt**.

The project demonstrates:

* LLM integration
* multi-agent systems
* state management
* conditional routing
* self-correction loops
* prompt engineering
* API integration
* Python application architecture
* interactive AI application development

---

## 📌 Disclaimer

Travel recommendations, prices, schedules, and availability generated by this application are AI-generated estimates.

Always verify important travel information with official or real-time sources before making bookings.

---

## 📄 License

This project is intended for educational and portfolio purposes.
