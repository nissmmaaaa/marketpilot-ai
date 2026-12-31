
# MarketPilot AI 🚀
### Agentic Marketing Campaign Assistant

MarketPilot AI is an AI-powered marketing assistant that helps small businesses create structured marketing campaigns based on their product, target audience, and campaign objective.

Instead of relying on a single LLM prompt, the application uses a multi-step AI workflow to plan, generate, review, and revise marketing content.

## 📸 Application Preview

### Campaign Creation
![Campaign Creation]

<img width="936" height="770" alt="Screenshot 2026-12-31 160214" src="https://github.com/user-attachments/assets/cbdb550b-a813-4861-bb5e-8549c18f6da6" />


### Generated Campaign Strategy
![Campaign Strategy]

<img width="905" height="740" alt="Screenshot 2026-12-31 160526" src="https://github.com/user-attachments/assets/cc5db171-ba93-4042-8d04-cc8de316bfe3" />
<img width="901" height="733" alt="Screenshot 2026-12-31 160548" src="https://github.com/user-attachments/assets/9ddf849a-6158-4e84-a74b-677403dca31d" />



### AI-Generated Marketing Content
![Generated Content]
<img width="940" height="738" alt="Screenshot 2026-12-31 160614" src="https://github.com/user-attachments/assets/2c3ac862-f1b0-421f-9423-2f79ca850d72" />
<img width="882" height="692" alt="Screenshot 2026-12-31 160647" src="https://github.com/user-attachments/assets/ed3315db-a855-4170-8e19-79a442aef73f" />



## Features

- Campaign strategy generation
- Audience insights and marketing channel recommendations
- Marketing headlines, social media captions, CTAs, and hashtags
- Retrieval-Augmented Generation (RAG) using FAISS
- Multi-step agent workflow using LangGraph
- AI-based campaign quality review
- Conditional content revision
- Campaign storage using SQLite

## Tech Stack

| Component | Technology |
|---|---|
| Backend | FastAPI |
| Frontend | Streamlit |
| LLM | Google Gemini API |
| AI Workflow | LangGraph |
| Embeddings | Sentence Transformers |
| Vector Search | FAISS |
| Database | SQLite, SQLAlchemy |
| Language | Python |

## Architecture

1. User submits campaign details through Streamlit.
2. FastAPI receives and stores the campaign.
3. The planner retrieves relevant marketing knowledge using RAG.
4. Sentence Transformers converts text into embeddings.
5. FAISS retrieves relevant knowledge chunks.
6. Gemini generates the campaign strategy and marketing content.
7. LangGraph coordinates the planner, generator, reviewer, and reviser.
8. The reviewer evaluates the campaign and can trigger one revision.
9. The final result is returned to the frontend.

## Project Structure

```text
marketpilot-ai/
├── app/
│   ├── knowledge/
│   │   └── marketing_knowledge.txt
│   ├── agent.py
│   ├── database.py
│   ├── main.py
│   └── retriever.py
├── frontend.py
├── .env
├── .gitignore
└── README.md
```

## Setup and Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd marketpilot-ai
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it:

Windows:
```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install fastapi uvicorn streamlit requests sqlalchemy python-dotenv google-genai langgraph sentence-transformers faiss-cpu numpy
```

Create a `.env` file:

```env
GEMINI_API_KEY=your_api_key_here
```

## Running the Application

Start the backend:

```bash
python -m uvicorn app.main:app --reload
```

Start the frontend in another terminal:

```bash
streamlit run frontend.py
```

Open:

http://localhost:8501

## Current Limitations

- Campaign quality review relies on LLM evaluation and is not independent fact verification.
- The workflow allows a maximum of one revision.
- Marketing knowledge is currently stored in a local text file.
- The application currently uses a local SQLite database.

## Future Improvements

- Add more comprehensive marketing knowledge sources.
- Improve factual claim validation.
- Add campaign performance analytics.
- Support campaign history and user accounts.
- Deploy the application for public access.

---

Developed as an AI engineering portfolio project.
