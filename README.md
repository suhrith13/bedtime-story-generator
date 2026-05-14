# Bedtime Story Generator

A bedtime story generator for kids (ages 5-10) that uses an LLM judge to improve story quality.

## How It Works

The system has three main parts:

**1. Classifier** - Figures out what type of story you want: adventure, educational, or bedtime.

**2. Storyteller** - Generates the story using a custom prompt for that category.

**3. Judge** - Evaluates the story on 4 things:
- Is it age-appropriate?
- Is it engaging?
- Does it have good structure?
- Is it good for bedtime?

If the judge scores it below 7.5/10, we refine it and try again (up to 2 times).

## The Flow

See [ARCHITECTURE.md](ARCHITECTURE.md) for detailed block diagram.

```
User Request 
    ↓
Classifier → Storyteller → Judge
    ↓                        ↓
Score >= 7.5?               NO → Refine (max 2x)
    ↓
   YES → Return story
```

## Setup

```bash
# Install
pip install -r requirements.txt

# Set API key
export OPENAI_API_KEY="your-key-here"

# Run
python bedtime_story.py
```

## Example Output

```
What kind of story would you like to hear? A story about a robot learning to paint

🔍 Analyzing your story request...
📚 Story type: EDUCATIONAL

✍️  Writing your story...

⚖️  Judge reviewing story (Round 1)...
   Age-Appropriateness: 9/10
   Engagement: 8/10
   Story Structure: 9/10
   Bedtime Suitability: 8/10
   Overall Score: 8.5/10

✅ Story approved by judge!

[Story content...]
```

## Design Choices

**Why category-specific prompts?** Different stories need different structures. Adventure needs excitement, educational needs to teach naturally, bedtime needs to be calming.

**Why a judge?** Quality control. The judge catches issues and gives specific feedback for improvement.

**Why only 2 refinements?** Diminishing returns after the first refinement, and keeps response time reasonable.

## Tech Stack

- GPT-3.5-turbo
- Python 3.7+
- Temperature: 0.7 for generation, 0.1 for evaluation
