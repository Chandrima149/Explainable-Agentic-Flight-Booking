# Explainable Agentic Flight Booking

A terminal-based flight discovery and demo booking system. Describe a journey in natural language, compare ranked flights, inspect the explanation, and optionally complete a Razorpay test checkout to generate a demo PDF ticket.

**Demo only:** Flights come from a local dataset. Booking references, seats and tickets are generated locally and do not reserve airline seats or authorize travel.

## Explore the system

Expand the architecture and component sections below. In GitHub and other Mermaid-compatible viewers, the diagrams render automatically. Select a component link to inspect its source.

<details open>
<summary>Whole-system architecture</summary>

```mermaid
flowchart TD
    U[User in terminal] --> CLI[run_booking.py]
    CLI --> W[Workflow orchestrator]
    W --> I[Intent agent]
    I <--> L[Groq or OpenAI LLM]
    I --> S[Search agent]
    D[(data/flights.json)] --> S
    S --> P[Pricing and scoring]
    P --> C[Constraint filter]
    C --> R[Recommendation]
    R --> E[Explanation agent]
    E <--> L
    E --> W
    W --> CLI
    CLI --> Q{Book selected flight?}
    Q -->|Yes| B[Pending demo booking]
    Q -->|No| U
    B --> T[Razorpay test payment link]
    T --> X[Browser checkout]
    X --> V[Verify payment via Razorpay]
    V -->|Verified| F[Confirm demo booking]
    V -->|Unverified| H[Leave booking pending]
    F --> G[PDF and QR generator]
    G --> O[(generated_tickets)]
    CSV[(Clean_Dataset.csv)] --> CV[convert_dataset.py]
    CV --> D
    GEN[generate_flights.py] --> D
    TEST[Evaluation cases] --> EV[Agent evaluation and baseline]
    EV --> W
    D --> EV
    EV --> RES[(results JSON)]
```
</details>

<details>
<summary>Agent responsibilities</summary>

| Component | Responsibility |
| --- | --- |
| [Intent](agents/intent.py) | Uses the LLM to extract route, date, budget, duration, stops and airlines. |
| [Search](agents/search.py) | Matches origin and destination against local flights using case-insensitive exact matches. |
| [Pricing](agents/pricing.py) | Scores price, duration and convenience using weighted normalization. Lower scores win. |
| [Constraints](agents/constraint.py) | Removes flights exceeding budget, duration or stops and records removals. Airline preferences produce notes. |
| [Recommendation](agents/recommend.py) | Returns up to five surviving ranked flights. |
| [Explanation](agents/explain.py) | Uses the LLM to summarize the selection and trade-offs from workflow data. |
| [Booking](agents/booking.py) | Validates passenger details, simulates availability and confirms a demo booking after verified payment. |
| [Payment](agents/payment.py) | Creates and verifies Razorpay test payment links in INR. |
</details>

<details>
<summary>Recommendation sequence</summary>

```mermaid
sequenceDiagram
    actor User
    participant CLI
    participant Workflow
    participant Intent
    participant LLM
    participant Search
    participant Score as Pricing
    participant Filter as Constraints
    participant Recommend
    participant Explain
    User->>CLI: Flight request
    CLI->>Workflow: Raw text
    Workflow->>Intent: Extract preferences
    Intent->>LLM: Prompt
    LLM-->>Intent: Structured response
    Workflow->>Search: Request
    Search-->>Workflow: Candidates
    alt No candidates
        Workflow-->>CLI: Unsuccessful result
    else Candidates found
        Workflow->>Score: Score candidates
        Workflow->>Filter: Apply constraints
        Workflow->>Recommend: Select top results
        Workflow->>Explain: Explain selection
        opt Selection exists
            Explain->>LLM: Generate explanation
        end
        Workflow-->>CLI: Results and traces
    end
    CLI-->>User: Display outcome
```
</details>

## Quick start

Run commands from the repository root. Python 3.11 or newer supports the type syntax used here. The existing dependency pins may require a compatible Python version.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

On macOS or Linux, activate with `source .venv/bin/activate`.

Create a file named `.env` in the repository root. Supply either LLM key for recommendations. Groq takes precedence when both are set. Razorpay test credentials are needed for checkout.

```dotenv
GROQ_API_KEY=
OPENAI_API_KEY=
RAZORPAY_KEY_ID=
RAZORPAY_KEY_SECRET=
```

Keep credentials private. No `env.env.example` file was present in the repository when this guide was written. The variables above come from the application code.

Run the chat

```powershell
python run_booking.py
```

Try `Find a flight from DEL to CCU under 9000 with at most 1 stop`. Enter `quit` to exit. If you choose to book, provide passenger details, open the payment link and return to the terminal for verification. Use test mode credentials and test checkout only.

## How ranking works

The default score is `0.50 × normalized price + 0.30 × normalized duration − 0.20 × convenience`. Price and duration are min-max normalized across the search candidates. The request model supports weight overrides for programmatic use. Constraints are applied after scoring.

The date is extracted but the current search does not filter by date. City names are not mapped to airport codes during search, so use codes such as DEL and CCU. Results are based on stored data and do not reflect live availability.

## Project map

| Path | Purpose |
| --- | --- |
| [run_booking.py](run_booking.py) | Interactive CLI, route check and checkout flow |
| [core/workflow.py](core/workflow.py) | Sequential agent orchestration and traces |
| [core/models.py](core/models.py) | Pydantic request, flight and result models |
| [core/llm.py](core/llm.py) | Groq and OpenAI client selection |
| [data](data) | Source CSV and searchable JSON |
| [convert_dataset.py](convert_dataset.py) | Converts sampled CSV rows to flight JSON |
| [generate_flights.py](generate_flights.py) | Generates synthetic flight records |
| [tickets/ticket_generator.py](tickets/ticket_generator.py) | Builds demo PDF tickets with QR codes |
| [generated_tickets](generated_tickets) | Generated demo PDFs |
| [evaluation](evaluation) | Test cases, baseline and evaluation runners |
| [results](results) | Saved evaluation output |

## Data and evaluation

The bundled JSON is ready to use. The following optional scripts **overwrite** `data/flights.json`. Back up the file first if you need its current contents.

```powershell
python convert_dataset.py
# Or generate synthetic records instead
python generate_flights.py
```

The CSV converter samples up to 8,000 rows and adds generated departure times and aircraft information. Synthetic generation uses randomized records. Both scripts use fixed historical base dates.

Run evaluations from the repository root

```powershell
python -m evaluation.run_baseline
python -m evaluation.run_eval
```

The baseline uses local data. Agent evaluation calls the configured LLM and may incur provider usage charges. The runners write JSON files under `results/`. Edit [test_cases.json](evaluation/test_cases.json) to explore different requests.

## Troubleshooting

| Symptom | Check |
| --- | --- |
| No API key found | Set an LLM key in `.env` and restart the process. |
| No matching route | Use exact airport codes present in `data/flights.json`. |
| No suitable flight | Review budget, maximum duration and stops. |
| Payment link fails | Check Razorpay test credentials and network access. |
| Payment remains pending | Complete test checkout and wait for verification. Avoid repeating payment if the status is unclear. |
| Module not found | Activate the virtual environment and install the requirements. |

## License

This project is released under the [MIT License](LICENSE). You may use, modify, distribute and sell copies of the software, provided the copyright and permission notices are retained. The software is provided without warranty.

MIT was chosen to make the college project easy to reuse and build upon. Third-party dependencies and datasets may have their own terms. Check those terms before redistributing their material.
