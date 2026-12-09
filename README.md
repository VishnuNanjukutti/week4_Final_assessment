# Mini Support Assistant

## Week 4 – Weekly Assessment
GenAI Application Development

## 1. Project Overview

The Mini Support Assistant is an AI-powered support application that performs ticket classification, structured data extraction, customer and order lookup, and document-based question answering.

## 2. Technologies Used

- Python
- OpenRouter Free API
- OpenAI Python SDK
- Pydantic
- FastAPI
- Uvicorn
- SQLite
- PyMuPDF
- LangChain Text Splitters
- Sentence Transformers
- ChromaDB

## 3. Task Implementation

### Task 1 – Prompt Engineering and Golden Dataset

- Created two versions of the classifier prompt.
- Implemented all six system prompt components in version 2.
- Created a golden dataset containing 12 support tickets.
- Evaluated both prompts at temperature 0.

Results:
- Version 1: 12/12 (100%)
- Version 2: 12/12 (100%)
- Accuracy difference: 0 percentage points

Version 2 was selected because of its clearer instructions, constraints and category definitions.

### Task 2 – Structured Output with Validation

- Implemented the TicketInfo Pydantic model.
- Extracted structured JSON from five support tickets.
- Validated urgency values between 1 and 5.
- Implemented validation feedback and a maximum of three extraction attempts.
- Added graceful failure handling.

Results:
- Successful extractions: 5/5
- Simulated validation retry test: Passed
- Simulated maximum retry failure test: Passed

### Task 3 – Tool Calling

Implemented two tools:

- get_customer(customer_id)
- get_order_status(order_id)

Customer information is stored in a Python dictionary, while order information is stored in SQLite.

The LLM automatically selects the required tools and generates answers using their results.

Results:
- Multiple tool calling: Passed
- Unknown customer and order handling: Passed
- Non-existent tool handling: Passed
- Invalid argument handling: Passed

### Task 4 – RAG Assistant API

- Loaded an eight-page synthetic product manual.
- Used a chunk size of 512 and overlap of 50.
- Generated 16 document chunks.
- Used all-MiniLM-L6-v2 for 384-dimensional embeddings.
- Stored embeddings and page metadata in ChromaDB.
- Retrieved the top three relevant chunks.
- Implemented anti-hallucination instructions.
- Added structured responses and source citation validation.

Evaluation results:

| Metric | Before Fix | After Fix |
|---|---|---|
| Passed tests | 4/10 | 10/10 |
| Failed tests | 6 | 0 |
| Strict accuracy | 40% | 100% |
| Correct refusals | 4/4 | 4/4 |
| Accurate citations | 0/6 | 6/6 |

The citation-selection fix improved strict evaluation accuracy by 60 percentage points.

## 4. API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /health | Application health check |
| POST | /ask | Product manual question answering |
| POST | /classify | Support ticket classification |
| POST | /chat | Automatic tool or RAG selection |

## 5. Installation and Setup

Create a virtual environment:

```powershell
python -m venv .venv
```

Activate the virtual environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

Create a local environment file:

```powershell
Copy-Item .env.example .env
```

Configure the following environment variables with a valid OpenRouter API key:

```env
OPENROUTER_API_KEY=your_api_key_here
OPENROUTER_BASE_URL=https://openrouter.ai/api/v1
OPENROUTER_MODEL=openrouter/free
```

Initialize the SQLite database:

```powershell
python database_setup.py
```

Build the vector database:

```powershell
python vector_store.py
```

Start the FastAPI server:

```powershell
python -m uvicorn main:app --reload
```

Open Swagger UI:

http://127.0.0.1:8000/docs

## 6. Testing

Run the prompt evaluation:

```powershell
python evaluate.py
```

Run structured output extraction:

```powershell
python extract_ticket.py
```

Run validation tests:

```powershell
python test_validation.py
```

Run tool calling tests:

```powershell
python tool_chat.py
python test_tools.py
```

With the FastAPI server running, execute the RAG evaluation in a separate terminal:

```powershell
python evaluate_rag.py
```

## 7. Security

- API credentials are stored in a local .env file.
- Environment files are excluded from Git.
- SQLite queries use parameterized arguments.
- Tool execution is restricted to supported functions.
- Input and structured output validation are implemented.

## 8. Limitations

- A synthetic CloudDesk Pro product manual was used because the instructor-provided PDF was unavailable.
- OpenRouter free models may experience rate limits or availability changes.
- Evaluation datasets are small and do not guarantee accuracy for every possible question.
- Citation validation checks retrieved page membership but does not independently verify every generated claim.
- The chat endpoint selects either tool calling or RAG per request. Mixed-source answers are not currently supported.
- Customer and order records are fictional demonstration data.
- The API is a training prototype without production authentication.

## 9. Conclusion

The Mini Support Assistant successfully demonstrates prompt engineering, structured output validation, tool calling, retrieval-augmented generation, failure analysis and FastAPI integration.

All ten final RAG evaluation tests passed, and all four API endpoints were successfully demonstrated.