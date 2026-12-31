# MarketPilot AI 🚀
### Agentic Marketing Campaign Assistant

MarketPilot AI is an AI-powered marketing assistant designed to help small businesses create structured marketing campaigns based on their product, target audience, and campaign objectives.

Rather than relying on a single LLM prompt, the application combines **Retrieval-Augmented Generation (RAG)** with a **LangGraph-orchestrated agent workflow** to plan, generate, review, and revise marketing content.

## 📸 Application Preview

### Campaign Creation

<img width="936" alt="MarketPilot AI Campaign Creation" src="https://github.com/user-attachments/assets/cbdb550b-a813-4861-bb5e-8549c18f6da6" />

### Generated Campaign Strategy

<img width="905" alt="Generated Campaign Strategy" src="https://github.com/user-attachments/assets/cc5db171-ba93-4042-8d04-cc8de316bfe3" />

<img width="901" alt="Campaign Audience Insights" src="https://github.com/user-attachments/assets/9ddf849a-6158-4e84-a74b-677403dca31d" />

### AI-Generated Marketing Content

<img width="940" alt="AI Generated Marketing Content" src="https://github.com/user-attachments/assets/2c3ac862-f1b0-421f-9423-2f79ca850d72" />

<img width="882" alt="Campaign Quality Review" src="https://github.com/user-attachments/assets/ed3315db-a855-4170-8e19-79a442aef73f" />

---

## ✨ Features

- **Campaign Strategy Generation:** Creates structured marketing strategies based on user-provided campaign details.
- **Audience Insights:** Generates audience-focused insights and marketing channel recommendations.
- **Content Generation:** Produces marketing headlines, social media captions, calls to action (CTAs), and hashtags.
- **Retrieval-Augmented Generation (RAG):** Retrieves relevant marketing knowledge to provide contextual information to the LLM.
- **Semantic Vector Search:** Uses Sentence Transformers and FAISS for embedding-based knowledge retrieval.
- **Multi-Agent Workflow:** Uses LangGraph to coordinate planning, generation, review, and revision stages.
- **AI Quality Review:** Evaluates generated content for quality and potentially unsupported product claims.
- **Conditional Revision:** Routes content for revision when the reviewer identifies issues, with a maximum of one revision attempt.
- **Campaign Storage:** Stores campaign details using SQLite and SQLAlchemy.

## 🛠️ Tech Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Backend API | FastAPI |
| Frontend | Streamlit |
| LLM | Google Gemini API |
| Agent Orchestration | LangGraph |
| Embedding Model | Sentence Transformers |
| Vector Database / Search | FAISS |
| Database | SQLite |
| ORM | SQLAlchemy |
| Environment Management | python-dotenv |

## 🏗️ System Architecture

MarketPilot AI combines a RAG pipeline with a multi-stage agent workflow.

### End-to-End Workflow

1. **User Input:** The user submits a product, target audience, and campaign objective through the Streamlit interface.
2. **API Processing:** FastAPI validates the request and stores the campaign details in SQLite using SQLAlchemy.
3. **Query Formation:** The planner constructs a retrieval query using the campaign information.
4. **Embedding Generation:** Sentence Transformers converts the query into a numerical vector representation.
5. **Knowledge Retrieval:** FAISS searches the vector index and identifies the most relevant marketing knowledge chunks.
6. **Campaign Planning:** Gemini receives the retrieved context and campaign details to generate a structured marketing strategy.
7. **Content Generation:** Gemini generates campaign headlines, social media captions, CTAs, and hashtags.
8. **Quality Review:** The reviewer evaluates the strategy and generated content, identifying potential quality issues and unsupported claims.
9. **Conditional Revision:** If the reviewer returns `REVISE`, LangGraph routes the content to the reviser. The revised content is reviewed again.
10. **Final Output:** The workflow returns the campaign strategy, generated content, and review result to the Streamlit frontend.

### Agent Workflow

```text
             User Input
                 |
                 v
              Planner
                 |
          RAG Knowledge
             Retrieval
                 |
                 v
             Generator
                 |
                 v
              Reviewer
                 |
          +------+------+
          |             |
         PASS         REVISE
          |             |
          |             v
          |          Reviser
          |             |
          |             v
          |          Reviewer
          |             |
          +------+------+
                 |
                 v
             Final Output
```

The workflow uses conditional routing based on the reviewer's decision and allows a maximum of one revision attempt.

## 📂 Project Structure

```text
marketpilot-ai/
│
├── app/
│   ├── knowledge/
│   │   └── marketing_knowledge.txt
│   │
│   ├── agent.py
│   ├── database.py
│   ├── main.py
│   └── retriever.py
│
├── frontend.py
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Setup and Installation

### 1. Clone the Repository

```bash
git clone https://github.com/nissmmaaaa/marketpilot-ai.git
cd marketpilot-ai
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it:

**Windows:**
```bash
.venv\Scripts\activate
```

**macOS / Linux:**
```bash
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

Replace the placeholder with your Google Gemini API key.

**Important:** Never commit your actual `.env` file or API key to GitHub.

## ▶️ Running the Application

### Start the FastAPI Backend

```bash
python -m uvicorn app.main:app --reload
```

The API documentation is available at:

`http://127.0.0.1:8000/docs`

### Start the Streamlit Frontend

Open a second terminal, activate the virtual environment, and run:

```bash
streamlit run frontend.py
```

Access the application at:

`http://localhost:8501`

## ⚠️ Current Limitations

- Campaign quality review relies on LLM-based evaluation and does not provide independent factual verification.
- The workflow allows a maximum of one revision attempt.
- Marketing knowledge is currently maintained in a local text-based knowledge base.
- The application uses a local SQLite database.
- Generated recommendations depend on the quality of the provided campaign information and retrieved knowledge.

## 🚀 Future Improvements

- Expand the marketing knowledge base with more comprehensive sources.
- Introduce stronger factual claim validation mechanisms.
- Add campaign performance tracking and analytics.
- Implement user authentication and persistent campaign history.
- Explore additional data sources for contextual campaign recommendations.
- Deploy the application for public access.

---

**Developed as an AI Engineering Portfolio Project.**
