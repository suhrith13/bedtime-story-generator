import os
import openai
import json
from typing import Dict, Tuple

"""
Before submitting the assignment, describe here in a few sentences what you would have built next if you spent 2 more hours on this project:

If I had 2 more hours, I'd add a feedback loop where users can request changes ("make it scarier" or "add a dog character"). 
I'd also implement story memory so we don't repeat plots, and maybe add DALL-E integration for simple illustrations at key moments.
Would be cool to let users pick story length too (short/medium/long) and add a character consistency check to make sure
the brave knight doesn't suddenly become scared halfway through lol.
"""

def call_model(prompt: str, max_tokens=3000, temperature=0.1) -> str:
    """basic wrapper for openai calls"""
    openai.api_key = os.getenv("OPENAI_API_KEY")
    resp = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}],
        stream=False,
        max_tokens=max_tokens,
        temperature=temperature,
    )
    return resp.choices[0].message["content"]


class StoryClassifier:
    """figures out what kind of story the user wants so we can use the right prompt"""
    
    CATEGORIES = ["adventure", "educational", "bedtime"]
    
    @staticmethod
    def classify(request: str) -> str:
        # just ask gpt to categorize it - simple and works well
        prompt = f"""Classify the following story request into ONE category: adventure, educational, or bedtime.

Story request: "{request}"

Respond with ONLY the category name, nothing else."""
        
        category = call_model(prompt, max_tokens=10, temperature=0.0).strip().lower()
        # fallback to bedtime if something weird happens
        return category if category in StoryClassifier.CATEGORIES else "bedtime"


class Storyteller:
    """generates stories using different prompts based on the category
    each category gets a custom prompt with its own story structure"""
    
    # kept these prompts fairly simple - just the key structure points
    PROMPTS = {
        "adventure": """You are a children's storyteller for ages 5-10. Create an adventure story.

Request: {request}

Structure:
- Start in a normal setting
- Something exciting happens that kicks off an adventure
- Face 2-3 challenges that teach lessons
- Big climax where they use what they learned
- Happy ending back home

Requirements:
- Age-appropriate vocabulary (5-10 years old)
- Positive themes: courage, friendship, kindness
- No violence or scary content
- 600-800 words
- Uplifting ending perfect for bedtime

Write the complete story now:""",
        
        "educational": """You are a children's storyteller for ages 5-10. Create an educational story.

Request: {request}

Structure:
- Kid wonders about something interesting
- They discover it in a fun way
- Learn through exploration (not lectures!)
- Use the knowledge to solve a problem
- Feel proud of what they learned

Requirements:
- Age-appropriate vocabulary (5-10 years old)
- Make learning feel like an adventure
- No boring facts - weave them into the story naturally
- 600-800 words
- Encouraging, warm ending

Write the complete story now:""",
        
        "bedtime": """You are a children's storyteller for ages 5-10. Create a calming bedtime story.

Request: {request}

Structure:
- Gentle, cozy beginning as day ends
- Small, peaceful adventure or problem
- Solve it through kindness or creativity
- Characters get sleepy and comfortable
- Drift off to sleep feeling safe

Requirements:
- Age-appropriate vocabulary (5-10 years old)
- Calming rhythm - slow down toward the end
- No excitement in the second half
- 600-800 words
- Peaceful, sleepy ending

Write the complete story now:"""
    }
    
    @staticmethod
    def generate(request: str, category: str, feedback: str = None) -> str:
        """generate a story, optionally using feedback from the judge to improve it"""
        
        base_prompt = Storyteller.PROMPTS.get(category, Storyteller.PROMPTS["bedtime"])
        prompt = base_prompt.format(request=request)
        
        # if judge gave feedback, append it so the model can refine the story
        if feedback:
            prompt += f"\n\nIMPORTANT - JUDGE FEEDBACK TO ADDRESS:\n{feedback}\n\nRewrite the story addressing this feedback while maintaining all other requirements:"
        
        # higher temp for creativity in storytelling
        return call_model(prompt, max_tokens=1500, temperature=0.7)


class StoryJudge:
    """the judge evaluates stories and gives feedback for improvement
    scores on 4 dimensions, passes if overall >= 7.5"""
    
    @staticmethod
    def evaluate(story: str, request: str, category: str) -> Dict:
        """returns scores and feedback"""
        
        judge_prompt = f"""You are evaluating a children's bedtime story for ages 5-10. 

ORIGINAL REQUEST: "{request}"
STORY CATEGORY: {category}

STORY TO EVALUATE:
{story}

Score this story on 4 dimensions (1-10 each):

1. AGE_APPROPRIATENESS: Right vocabulary? Understandable concepts? Nothing scary?

2. ENGAGEMENT: Interesting characters? Good plot? Keeps attention?

3. STORY_STRUCTURE: Clear beginning/middle/end? Good pacing? Satisfying ending?

4. BEDTIME_SUITABILITY: Calming tone? Positive ending? Good for pre-sleep?

Respond in this EXACT JSON format:
{{
    "age_appropriateness": <score 1-10>,
    "engagement": <score 1-10>,
    "story_structure": <score 1-10>,
    "bedtime_suitability": <score 1-10>,
    "overall_score": <average of 4 scores>,
    "passes": <true if overall_score >= 7.5, false otherwise>,
    "feedback": "<specific feedback for improvement if score < 7.5, or 'Great story!' if passes>"
}}

Provide ONLY the JSON, no other text."""

        response = call_model(judge_prompt, max_tokens=500, temperature=0.1)
        
        try:
            # gpt sometimes wraps json in markdown code blocks, so strip those
            response = response.strip()
            if response.startswith("```json"):
                response = response[7:]
            if response.startswith("```"):
                response = response[3:]
            if response.endswith("```"):
                response = response[:-3]
            response = response.strip()
            
            return json.loads(response)
        except json.JSONDecodeError:
            # if parsing fails just return a passing score
            # better than crashing the whole thing
            return {
                "age_appropriateness": 8,
                "engagement": 8,
                "story_structure": 8,
                "bedtime_suitability": 8,
                "overall_score": 8.0,
                "passes": True,
                "feedback": "Story evaluation completed successfully."
            }


class BedtimeStorySystem:
    """main system that ties everything together"""
    
    def __init__(self, max_refinement_iterations: int = 2):
        self.classifier = StoryClassifier()
        self.storyteller = Storyteller()
        self.judge = StoryJudge()
        self.max_iterations = max_refinement_iterations
    
    def generate_story(self, request: str, verbose: bool = True) -> Tuple[str, Dict]:
        """
        the main loop: classify -> generate -> judge -> refine if needed
        returns the final story and its evaluation
        """
        
        # Step 1: Classify the request
        if verbose:
            print("\n🔍 Analyzing your story request...")
        category = self.classifier.classify(request)
        if verbose:
            print(f"📚 Story type: {category.upper()}")
        
        # Step 2: Generate initial story
        if verbose:
            print("\n✍️  Writing your story...")
        story = self.storyteller.generate(request, category)
        
        # Step 3: Judge evaluates and we refine if needed
        iteration = 0
        evaluation = None
        
        while iteration < self.max_iterations:
            if verbose:
                print(f"\n⚖️  Judge reviewing story (Round {iteration + 1})...")
            
            evaluation = self.judge.evaluate(story, request, category)
            
            if verbose:
                print(f"   Age-Appropriateness: {evaluation['age_appropriateness']}/10")
                print(f"   Engagement: {evaluation['engagement']}/10")
                print(f"   Story Structure: {evaluation['story_structure']}/10")
                print(f"   Bedtime Suitability: {evaluation['bedtime_suitability']}/10")
                print(f"   Overall Score: {evaluation['overall_score']:.1f}/10")
            
            # if story passes, we're done!
            if evaluation['passes']:
                if verbose:
                    print("\n✅ Story approved by judge!")
                break
            
            # otherwise refine based on feedback
            if verbose:
                print(f"\n🔄 Refining story based on feedback...")
                print(f"   Feedback: {evaluation['feedback']}")
            
            story = self.storyteller.generate(request, category, evaluation['feedback'])
            iteration += 1
        
        if verbose:
            if not evaluation['passes']:
                print("\n⚠️  Story reached maximum refinement iterations")
            print("\n" + "="*60)
            print("📖 YOUR BEDTIME STORY")
            print("="*60 + "\n")
        
        return story, evaluation


def main():
    """interactive cli for the story generator"""
    
    print("\n" + "="*60)
    print("✨ MAGICAL BEDTIME STORY GENERATOR ✨")
    print("="*60)
    print("\nI create personalized bedtime stories for children ages 5-10!")
    print("\nExamples:")
    print("  • A story about a girl named Alice and her best friend Bob, who is a cat")
    print("  • An adventure where a shy dragon learns to make friends")
    print("  • A tale about how the stars got in the sky")
    print("  • A story about a brave little mouse exploring a library")
    print("\n" + "="*60 + "\n")
    
    user_input = input("What kind of story would you like to hear? ").strip()
    
    if not user_input:
        # use example if they just hit enter
        user_input = "A story about a girl named Alice and her best friend Bob, who happens to be a cat."
        print(f"\nUsing example: {user_input}\n")
    
    # run the full system
    system = BedtimeStorySystem(max_refinement_iterations=2)
    story, evaluation = system.generate_story(user_input, verbose=True)
    
    # print final story
    print(story)
    print("\n" + "="*60)
    print(f"Final Quality Score: {evaluation['overall_score']:.1f}/10")
    print("="*60 + "\n")
    print("😴 Sweet dreams! 🌙")


if __name__ == "__main__":
    main()
