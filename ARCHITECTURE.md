# System Architecture

## Block Diagram

```
┌─────────────────┐
│   User Input    │
│  Story Request  │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   Classifier    │
│  (Categories:   │
│   adventure,    │
│  educational,   │
│    bedtime)     │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Storyteller    │
│ Category-based  │
│     Prompts     │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   LLM Judge     │
│  Evaluates on:  │
│ • Age-appropriate│
│ • Engagement    │
│ • Structure     │
│ • Bedtime ready │
└────────┬────────┘
         │
    ┌────┴────┐
    │         │
    ▼         ▼
  Pass?      Fail?
 (≥7.5)     (<7.5)
    │         │
    │         ▼
    │   ┌─────────────┐
    │   │  Refine?    │
    │   │ (max 2x)    │
    │   └──────┬──────┘
    │          │
    │          │ Yes
    │          └──────┐
    │                 │
    ▼                 ▼
┌─────────────────────────┐
│    Final Story          │
│  (Quality Score ≥7.5)   │
└─────────────────────────┘
```

## Component Details

### 1. Classifier
- **Input:** User's story request (text)
- **Output:** Category (adventure/educational/bedtime)
- **Method:** Simple GPT-3.5 classification prompt
- **Temperature:** 0.0 (deterministic)

### 2. Storyteller
- **Input:** Story request + category + optional feedback
- **Output:** Generated story (600-800 words)
- **Method:** Category-specific prompts with story arc structure
- **Temperature:** 0.7 (creative)

### 3. Judge
- **Input:** Story + original request + category
- **Output:** JSON with scores and feedback
- **Evaluation Dimensions:**
  - Age-appropriateness (1-10)
  - Engagement (1-10)
  - Story structure (1-10)
  - Bedtime suitability (1-10)
- **Pass Threshold:** Overall score ≥ 7.5
- **Temperature:** 0.1 (consistent evaluation)

### 4. Refinement Loop
- **Max Iterations:** 2
- **Process:** If judge score < 7.5, send feedback to Storyteller
- **Termination:** Story passes OR max iterations reached

## Data Flow

```
User → Classifier → Storyteller → Judge
                         ↑          |
                         |          ↓
                         ←──── Feedback
                              (if score < 7.5)
```

## Prompting Strategies

1. **Role-based prompting:** "You are a children's storyteller..."
2. **Structured output:** Clear story arc requirements
3. **Constraint specification:** Age range, length, tone
4. **Iterative refinement:** Judge feedback loop
5. **Temperature tuning:** 0.7 for generation, 0.1 for evaluation
6. **Category-specific strategies:** Different prompts for different story types
