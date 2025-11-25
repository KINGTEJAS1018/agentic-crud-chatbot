# 🛡️ Agentic CRUD Chatbot with PostgreSQL
### Assignment 2 Submission

**Student Name:** [Your Name Here]  
**Date:** [Current Date]  
**Course/Batch:** [Your Batch/Course Name]

---

## 📖 Project Overview
This project is an **Autonomous AI Agent** capable of managing user registration data through a conversational interface. Unlike standard chatbots, this system maintains **state**, validates inputs (using Regex), and interacts directly with a **PostgreSQL** database to perform full **CRUD** (Create, Read, Update, Delete) operations.

It leverages **LangGraph** for agentic reasoning, **Llama 3.3** for intelligence, and **Streamlit** for a modern web-based UI.

### ✨ Key Features
* **🧠 Agentic Workflow:** Uses **Llama 3.3** (via Groq) to reason about user requests. It stops execution to ask for missing details if incomplete information is provided.
* **💾 Persistent Storage:** Securely stores data in a **PostgreSQL** database (Local or Cloud).
* **🛡️ Safety Guardrails:** Implements a "Human-in-the-Loop" check that requires explicit user confirmation before deleting sensitive data.
* **✅ Input Validation:** Custom Python tools validate email formats and phone number length before touching the database.
* **🖥️ Professional UI:** A polished Streamlit interface with session management, chat history, and system status indicators.

---

## 🧠 Internal Architecture & Workflow
This project implements a **3-Tier Agentic Architecture**:

### 1. The Brain (Reasoning Engine)
The core logic resides in `agent_graph.py`. We provide the Llama 3.3 model with a **System Prompt** that acts as a guardrail.
* **Rule:** *Never hallucinate data.*
* **Rule:** *Validation is mandatory.*
* **Rule:** *Human confirmation is required for deletion.*

### 2. The Hands (Tool Execution)
The LLM cannot touch the database directly. It must use **Tools** (Python functions) as its hands.
* **Trigger:** When the LLM decides to save data, it generates a structured JSON output.
* **Execution:** LangGraph detects this, pauses the LLM, runs the actual Python function in `db_manager.py`, and feeds the result back.

### 3. The Vault (Persistence Layer)
* **Tech:** PostgreSQL (via `psycopg2`)
* **Role:** Persistent storage.
* **Integrity:** It enforces data constraints (e.g., Unique Emails). If the AI tries to enter a duplicate email, the database rejects it, and the Agent explains the error to the user.

---

## 🛠️ Tech Stack

| Component | Technology | Description |
| :--- | :--- | :--- |
| **Frontend** | Streamlit | Web interface and session state management. |
| **Orchestration** | LangGraph | Manages the cyclic graph of the agent's decision-making process. |
| **LLM** | Llama 3.3 (Groq) | High-speed inference engine for natural language understanding. |
| **Database** | PostgreSQL | Relational database for persistent user storage. |
| **Driver** | Psycopg2 | Python adapter for PostgreSQL integration. |

---

## ⚙️ Installation Guide

Follow these steps to set up the project on your local machine.

### 1. Prerequisites
Ensure you have the following installed:
* **Python 3.10+**: [Download Here](https://www.python.org/downloads/)
* **PostgreSQL**: [Download Here](https://www.postgresql.org/download/) (Or use a cloud provider like Neon.tech)
* **Git**: [Download Here](https://git-scm.com/downloads)

### 2. Clone the Repository
Open your terminal and run:
```bash
git clone [https://github.com/YOUR_USERNAME/agentic-crud-chatbot.git](https://github.com/YOUR_USERNAME/agentic-crud-chatbot.git)
cd agentic-crud-chatbot
