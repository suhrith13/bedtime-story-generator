"""
Demo script to show what the bedtime story generator output looks like
This simulates the system without requiring an actual OpenAI API key
"""

import time

def simulate_delay(seconds=0.5):
    """simulate API call delay"""
    time.sleep(seconds)

def demo():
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
    
    user_input = "A story about a curious robot named Bolt who wants to learn how to paint"
    print(f"[DEMO] Using example request: {user_input}\n")
    
    # Step 1: Classification
    print("🔍 Analyzing your story request...")
    simulate_delay(1)
    print("📚 Story type: EDUCATIONAL")
    
    # Step 2: Generation
    print("\n✍️  Writing your story...")
    simulate_delay(2)
    
    # Step 3: Judge Round 1
    print("\n⚖️  Judge reviewing story (Round 1)...")
    simulate_delay(1.5)
    print("   Age-Appropriateness: 8/10")
    print("   Engagement: 7/10")
    print("   Story Structure: 8/10")
    print("   Bedtime Suitability: 7/10")
    print("   Overall Score: 7.5/10")
    
    print("\n✅ Story approved by judge!")
    
    print("\n" + "="*60)
    print("📖 YOUR BEDTIME STORY")
    print("="*60 + "\n")
    
    # Sample story output
    story = """Bolt the Robot and the Colors of Kindness

In a cozy workshop filled with gears and gadgets, there lived a curious little robot named Bolt. Bolt had bright blue eyes that blinked with wonder and metal hands that could build almost anything. But there was one thing Bolt had never tried before—painting.

One sunny morning, Bolt rolled up to the window and saw children in the park creating colorful pictures on big canvases. Red flowers, blue skies, yellow suns—it all looked so beautiful! "I want to paint too," Bolt said with determination.

Bolt's friend, Maple the wise old owl, heard this and smiled. "Painting isn't just about moving a brush, Bolt. It's about seeing the world with your heart."

"But I'm a robot," Bolt replied, looking at his metal chest. "I don't have a heart like humans do."

Maple hooted softly. "You have something even better—you have kindness. And kindness can see colors everywhere."

Bolt wasn't sure what Maple meant, but decided to try anyway. The robot gathered paint jars—red, blue, yellow, and green—and found an old canvas in the workshop. But when Bolt dipped the brush in red paint and tried to paint a flower, it just looked like a wobbly circle.

"This is harder than I thought," Bolt sighed.

Just then, a little girl named Emma walked into the workshop, looking sad. "I lost my favorite toy," she said quietly.

Bolt put down the brush. "Let me help you find it!" Together, they searched high and low, until finally Bolt spotted the toy behind a toolbox. Emma's face lit up with the biggest smile.

"Thank you, Bolt! You're so kind!" she said, hugging the robot's metal arm.

As Emma left, Bolt noticed something magical. On the canvas, next to the wobbly red circle, there was now a soft pink glow—like a smile captured in paint! Bolt hadn't even touched the brush.

"That's kindness painting, Bolt," Maple explained. "Every time you help someone, every time you care, you create something beautiful in the world."

Excited now, Bolt spent the rest of the day being helpful. The robot fixed a squeaky wheel on Farmer Joe's cart, and a warm yellow appeared on the canvas—like sunshine. Bolt helped a baby bird back to its nest, and gentle green strokes appeared—like new leaves in spring.

By bedtime, Bolt's canvas was covered in the most wonderful painting—not perfect shapes or straight lines, but swirls of colors that somehow told the story of a kind robot's day.

"I did paint something," Bolt said softly, his blue eyes glowing with happiness. "I painted with kindness."

That night, Bolt placed the painting on the wall and powered down for sleep, knowing that the most beautiful art comes not from perfect technique, but from a caring heart—even if that heart is made of circuits and code.

Sweet dreams, Bolt. Tomorrow brings new colors to discover.

The End."""

    print(story)
    
    print("\n" + "="*60)
    print("Final Quality Score: 7.5/10")
    print("="*60 + "\n")
    print("😴 Sweet dreams! 🌙\n")
    
    print("\n" + "="*60)
    print("📝 HOW TO RUN WITH REAL API:")
    print("="*60)
    print("1. Get an OpenAI API key from https://platform.openai.com/")
    print("2. Set it as environment variable:")
    print("   export OPENAI_API_KEY='your-key-here'")
    print("3. Run: python bedtime_story.py")
    print("="*60 + "\n")

if __name__ == "__main__":
    demo()
