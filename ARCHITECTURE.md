# Architecture Diagrams

## System Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                         USER / BROWSER                          │
│                    http://localhost:3000                        │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             │ HTTP/HTTPS
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                     REACT FRONTEND (Vite)                       │
│  ┌───────────┐  ┌──────────┐  ┌──────────┐  ┌──────────────┐  │
│  │  Header   │  │   Tab    │  │   Quiz   │  │   History    │  │
│  │   .jsx    │  │   Nav    │  │  Display │  │    Page      │  │
│  └───────────┘  └──────────┘  └──────────┘  └──────────────┘  │
│                              │                                   │
│                         API Client (Axios)                      │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             │ REST API (JSON)
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                   FASTAPI BACKEND (Python)                      │
│                    http://localhost:8000                        │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │                     API Routes                            │  │
│  │  POST /api/generate-quiz                                 │  │
│  │  GET  /api/quizzes                                       │  │
│  │  GET  /api/quizzes/{id}                                  │  │
│  └────────────────────┬─────────────────────────────────────┘  │
│                       │                                         │
│  ┌────────────────────▼─────────────────────────────────────┐  │
│  │                 QuizService                              │  │
│  │  • Business logic                                        │  │
│  │  • Caching (TTL 1hr)                                     │  │
│  │  • Orchestration                                         │  │
│  └───────┬──────────────────────────┬───────────────────────┘  │
│          │                          │                           │
│  ┌───────▼──────────┐      ┌───────▼────────────┐             │
│  │  WikiScraper     │      │   LLMService       │             │
│  │                  │      │                    │             │
│  │  BeautifulSoup4  │      │  LangChain         │             │
│  │  • Parse HTML    │      │  • Gemini Pro      │             │
│  │  • Extract text  │      │  • Prompt eng.     │             │
│  │  • Find entities │      │  • JSON parsing    │             │
│  └──────────────────┘      └────────────────────┘             │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             │ SQLAlchemy ORM
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                    POSTGRESQL DATABASE                          │
│  ┌──────────────────────┐       ┌──────────────────────┐       │
│  │    quizzes table     │       │  questions table     │       │
│  │  • id               │       │  • id                │       │
│  │  • url (unique)     │──1:N──│  • quiz_id (FK)      │       │
│  │  • title            │       │  • question_text     │       │
│  │  • summary          │       │  • options (JSON)    │       │
│  │  • key_entities     │       │  • correct_answer    │       │
│  │  • sections         │       │  • difficulty        │       │
│  │  • related_topics   │       │  • explanation       │       │
│  │  • raw_html         │       │  • section           │       │
│  │  • created_at       │       │  • order             │       │
│  └──────────────────────┘       └──────────────────────┘       │
└─────────────────────────────────────────────────────────────────┘
```

---

## Data Flow: Quiz Generation

```
┌──────────────┐
│    USER      │
└──────┬───────┘
       │ 1. Enters Wikipedia URL
       ▼
┌──────────────┐
│   FRONTEND   │
└──────┬───────┘
       │ 2. POST /api/generate-quiz
       │    { url: "https://..." }
       ▼
┌──────────────────────────────────┐
│        FASTAPI BACKEND           │
│                                  │
│  ┌────────────────────────────┐ │
│  │  1. QuizService            │ │
│  │     • Check cache          │ │
│  │     • Check database       │ │
│  └────────┬───────────────────┘ │
│           │ Not found            │
│  ┌────────▼───────────────────┐ │
│  │  2. WikiScraper            │ │
│  │     • Fetch HTML           │ │
│  │     • Parse with BS4       │ │
│  │     • Extract content      │ │
│  │       - Title              │ │
│  │       - Summary            │ │
│  │       - Sections           │ │
│  │       - Entities           │ │
│  └────────┬───────────────────┘ │
│           │ Raw content          │
│  ┌────────▼───────────────────┐ │
│  │  3. LLMService             │ │
│  │     • Create prompts       │ │
│  │     • Call Gemini API      │ │
│  │     • Parse JSON response  │ │
│  │     • Generate quiz (8q)   │ │
│  │     • Generate topics (6)  │ │
│  └────────┬───────────────────┘ │
│           │ Structured data      │
│  ┌────────▼───────────────────┐ │
│  │  4. Database               │ │
│  │     • Create Quiz record   │ │
│  │     • Create 8 Questions   │ │
│  │     • Store relationships  │ │
│  └────────┬───────────────────┘ │
│           │ Quiz ID              │
│  ┌────────▼───────────────────┐ │
│  │  5. Response Builder       │ │
│  │     • Format JSON          │ │
│  │     • Include all data     │ │
│  └────────┬───────────────────┘ │
└───────────┼─────────────────────┘
            │ 3. JSON Response
            ▼
     ┌──────────────┐
     │   FRONTEND   │
     │  • Display   │
     │  • Tab 1     │
     │  • History   │
     └──────────────┘
```

---

## Frontend Component Tree

```
App
├── Header
│   └── Title + Description
│
├── TabNavigation
│   ├── Generate Tab Button
│   └── History Tab Button
│
└── Main Content
    │
    ├── [Tab 1: Generate Quiz]
    │   ├── URLInputForm
    │   │   ├── Input Field
    │   │   ├── Generate Button
    │   │   └── Sample URLs
    │   │
    │   └── QuizDisplay
    │       ├── QuizHeader
    │       │   ├── Title
    │       │   ├── Summary
    │       │   ├── Take Quiz Button
    │       │   └── KeyEntities
    │       │       ├── People Tags
    │       │       ├── Organizations Tags
    │       │       └── Locations Tags
    │       │
    │       ├── QuestionsSection
    │       │   └── QuestionCard (×8)
    │       │       ├── Question Number
    │       │       ├── Difficulty Badge
    │       │       ├── Question Text
    │       │       ├── Section Name
    │       │       ├── Options List (A-D)
    │       │       └── Answer + Explanation
    │       │
    │       └── RelatedTopics
    │           └── Topic Links (×6)
    │
    └── [Tab 2: History]
        ├── HistoryTable
        │   ├── Table Headers
        │   └── Quiz Rows
        │       ├── ID
        │       ├── Title
        │       ├── URL
        │       ├── Question Count
        │       ├── Created Date
        │       └── Details Button
        │
        └── Modal
            ├── Modal Header
            │   ├── Title
            │   └── Close Button
            │
            └── Modal Body
                └── QuizDisplay (reused)
```

---

## Backend Service Layer

```
QuizService (Orchestrator)
│
├── generate_quiz(url, db)
│   ├── 1. Check cache (in-memory TTL)
│   ├── 2. Check database (by URL)
│   ├── 3. If not exists:
│   │   ├── Call scraper.scrape_article(url)
│   │   ├── Call llm.generate_quiz(content)
│   │   ├── Call llm.generate_related_topics(content)
│   │   ├── Save to database
│   │   └── Cache result
│   └── 4. Return QuizResponse
│
├── get_quiz_by_id(id, db)
│   ├── Query database
│   └── Return QuizResponse
│
└── get_all_quizzes(db)
    ├── Query database
    └── Return List[QuizListItem]


WikipediaScraper
│
├── validate_wikipedia_url(url)
│   └── Regex check for wikipedia.org/wiki/
│
└── scrape_article(url)
    ├── 1. requests.get(url)
    ├── 2. BeautifulSoup(html)
    ├── 3. Extract:
    │   ├── _extract_title()
    │   ├── _extract_summary()
    │   ├── _extract_content()
    │   ├── _extract_sections()
    │   └── _extract_entities()
    └── 4. Return dict


LLMService
│
├── __init__()
│   ├── Initialize Gemini (gemini-pro)
│   ├── Setup quiz parser (Pydantic)
│   └── Setup topics parser (Pydantic)
│
├── generate_quiz(title, summary, content, sections)
│   ├── 1. Create prompt with template
│   ├── 2. Truncate content if needed
│   ├── 3. Call LangChain chain
│   ├── 4. Parse JSON output
│   ├── 5. Validate questions
│   └── 6. Return List[dict]
│
└── generate_related_topics(title, content, sections)
    ├── 1. Create prompt with template
    ├── 2. Truncate content
    ├── 3. Call LangChain chain
    ├── 4. Parse JSON output
    └── 5. Return List[str]
```

---

## Database Schema

```
┌─────────────────────────────────────┐
│            quizzes                  │
├─────────────────────────────────────┤
│ id              SERIAL PRIMARY KEY  │
│ url             VARCHAR(500) UNIQUE │
│ title           VARCHAR(500)        │
│ summary         TEXT                │
│ key_entities    JSON                │
│ sections        JSON                │
│ related_topics  JSON                │
│ raw_html        TEXT                │
│ created_at      TIMESTAMP           │
│ updated_at      TIMESTAMP           │
└──────────────┬──────────────────────┘
               │
               │ 1:N (one quiz has many questions)
               │
┌──────────────▼──────────────────────┐
│           questions                 │
├─────────────────────────────────────┤
│ id              SERIAL PRIMARY KEY  │
│ quiz_id         INTEGER FOREIGN KEY │
│ question_text   TEXT                │
│ options         JSON (array[4])     │
│ correct_answer  VARCHAR(500)        │
│ explanation     TEXT                │
│ difficulty      VARCHAR(20)         │
│ section         VARCHAR(200)        │
│ order           INTEGER             │
└─────────────────────────────────────┘

Indexes:
• quizzes.url (UNIQUE)
• quizzes.created_at
• questions.quiz_id (FOREIGN KEY)
```

---

## API Request/Response Flow

```
Generate Quiz:

Client                    Backend                    Database         Gemini API
  │                         │                           │                │
  │  POST /api/generate-quiz│                           │                │
  ├────────────────────────>│                           │                │
  │  { url: "..." }         │                           │                │
  │                         │ Check cache               │                │
  │                         ├────────────┐              │                │
  │                         │            │              │                │
  │                         │<───────────┘              │                │
  │                         │ Not cached                │                │
  │                         │                           │                │
  │                         │ SELECT * FROM quizzes     │                │
  │                         │ WHERE url = ?             │                │
  │                         ├──────────────────────────>│                │
  │                         │                           │                │
  │                         │<──────────────────────────┤                │
  │                         │ Not found                 │                │
  │                         │                           │                │
  │                         │ Scrape Wikipedia          │                │
  │                         ├────────────┐              │                │
  │                         │            │              │                │
  │                         │<───────────┘              │                │
  │                         │ Raw content               │                │
  │                         │                           │                │
  │                         │ Generate quiz             │                │
  │                         ├──────────────────────────────────────────>│
  │                         │ Prompt + content          │                │
  │                         │                           │                │
  │                         │<──────────────────────────────────────────┤
  │                         │ 8 questions (JSON)        │                │
  │                         │                           │                │
  │                         │ Generate related topics   │                │
  │                         ├──────────────────────────────────────────>│
  │                         │                           │                │
  │                         │<──────────────────────────────────────────┤
  │                         │ 6 topics (JSON)           │                │
  │                         │                           │                │
  │                         │ INSERT INTO quizzes       │                │
  │                         ├──────────────────────────>│                │
  │                         │                           │                │
  │                         │ INSERT INTO questions (×8)│                │
  │                         ├──────────────────────────>│                │
  │                         │                           │                │
  │                         │<──────────────────────────┤                │
  │                         │ Success (quiz_id)         │                │
  │                         │                           │                │
  │<────────────────────────┤                           │                │
  │ 200 OK                  │                           │                │
  │ { quiz: {...} }         │                           │                │
  │                         │                           │                │
```

---

## Take Quiz Mode State Machine

```
       ┌───────────────┐
       │  View Mode    │ (Default)
       │  • See all    │
       │    answers    │
       └───────┬───────┘
               │
               │ Click "Take Quiz"
               ▼
       ┌───────────────┐
       │  Quiz Mode    │
       │  • Answers    │
       │    hidden     │
       │  • Can select │
       └───────┬───────┘
               │
               │ Select options
               │ for all questions
               ▼
       ┌───────────────┐
       │  Ready to     │
       │  Submit       │
       │  • All q's    │
       │    answered   │
       └───────┬───────┘
               │
               │ Click "Submit"
               ▼
       ┌───────────────┐
       │  Results Mode │
       │  • Show score │
       │  • Highlight  │
       │    correct/   │
       │    incorrect  │
       └───────┬───────┘
               │
               │ Click "View All Answers"
               ▼
       ┌───────────────┐
       │  View Mode    │
       │  (Back to     │
       │   start)      │
       └───────────────┘
```

---

## Deployment Architecture

```
Production Setup:

┌────────────────────────────────────────────┐
│          Users / Internet                  │
└────────────────┬───────────────────────────┘
                 │
        ┌────────┴────────┐
        │                 │
        ▼                 ▼
┌───────────────┐  ┌──────────────────┐
│    Vercel     │  │   Render.com     │
│  (Frontend)   │  │   (Backend)      │
│               │  │                  │
│  • React App  │  │  • FastAPI App   │
│  • CDN Edge   │  │  • Uvicorn       │
│  • HTTPS      │  │  • HTTPS         │
│  • Static     │  │  • Container     │
└───────────────┘  └────────┬─────────┘
                            │
                            │ Internal Network
                            ▼
                   ┌──────────────────┐
                   │   Render.com     │
                   │  (PostgreSQL)    │
                   │                  │
                   │  • Database      │
                   │  • Auto Backup   │
                   │  • Private       │
                   └──────────────────┘

External APIs:
┌──────────────────┐
│  Google Gemini   │
│  API (LLM)       │
│                  │
│  • gemini-pro    │
│  • Free Tier     │
│  • 60 req/min    │
└──────────────────┘

┌──────────────────┐
│  Wikipedia       │
│  (HTML Content)  │
│                  │
│  • Public API    │
│  • Scraping      │
│  • Rate limited  │
└──────────────────┘
```

---

## Security Architecture

```
┌─────────────────────────────────────────────┐
│         Security Measures                   │
├─────────────────────────────────────────────┤
│                                             │
│  Frontend:                                  │
│  • Environment variables (VITE_API_URL)     │
│  • No sensitive data in client              │
│  • CSP headers                              │
│  • HTTPS only (production)                  │
│                                             │
│  Backend:                                   │
│  • Environment variables (.env)             │
│  • CORS configuration                       │
│  • Input validation (Pydantic)              │
│  • SQL injection prevention (SQLAlchemy)    │
│  • API key storage (not in code)            │
│  • Rate limiting (Gemini API)               │
│                                             │
│  Database:                                  │
│  • Connection string in env vars            │
│  • PostgreSQL user permissions              │
│  • Database firewall (Render)               │
│  • Automatic backups                        │
│                                             │
│  API Keys:                                  │
│  • GEMINI_API_KEY (env var only)            │
│  • Not committed to git                     │
│  • Different keys for dev/prod              │
│                                             │
└─────────────────────────────────────────────┘
```

---

## Caching Strategy

```
Request for URL: https://en.wikipedia.org/wiki/Alan_Turing

┌─────────────┐
│   Request   │
└──────┬──────┘
       │
       ▼
┌──────────────────────┐
│ In-Memory Cache      │  ← TTL: 1 hour
│ (cachetools)         │
└──────┬───────────────┘
       │
       ├─ HIT  ────────────────┐
       │                       │
       ▼                       ▼
  ┌─────────┐         ┌──────────────┐
  │ Not     │         │ Get quiz_id  │
  │ Found   │         │ from cache   │
  └────┬────┘         └──────┬───────┘
       │                     │
       ▼                     ▼
┌──────────────────────┐  ┌──────────────┐
│ Database Check       │  │ Query DB     │
│ WHERE url = ?        │  │ by ID        │
└──────┬───────────────┘  └──────┬───────┘
       │                         │
       ├─ HIT  ─────────────┐    │
       │                    │    │
       ▼                    ▼    ▼
  ┌─────────┐         ┌────────────────┐
  │ Not     │         │ Return from    │
  │ Found   │         │ Database       │
  └────┬────┘         │ (<1 second)    │
       │              └────────────────┘
       ▼
┌──────────────────────┐
│ Generate New Quiz    │
│ • Scrape (10s)       │
│ • LLM Generate (30s) │
│ • Save to DB (1s)    │
│ • Cache result       │
└──────┬───────────────┘
       │
       ▼
  ┌─────────┐
  │ Return  │
  │ (~40s)  │
  └─────────┘

Performance:
• First request: 30-60 seconds
• Cached request: <1 second
• Database request: <2 seconds
```

---

*These diagrams provide a visual understanding of the system architecture!*
