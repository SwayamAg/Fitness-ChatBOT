import os
import time
from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate, FewShotChatMessagePromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Load .env
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")
assert api_key, "No GOOGLE_API_KEY found in .env!"

# Init Gemini Pro model
llm = ChatGoogleGenerativeAI(model="gemini-1.5-pro-latest")

print(llm.invoke("Hello, Gemini!").content)

from langchain_core.prompts import ChatPromptTemplate, FewShotChatMessagePromptTemplate

# Good real examples for few-shot
fitness_examples = [
    {
        "user_input": "Give me a 4-week abs workout plan",
        "output": """
Warmup:

5 minutes of light cardio, such as jogging in place or jumping jacks.

Follow with dynamic stretches like torso twists, leg raises, and hip circles.

Workout: Week 1

- Plank: 3 sets of 30 seconds  
- Crunches: 3 sets of 15 reps  
- Leg Raises: 3 sets of 10 reps

Workout: Week 2

- Plank: 3 sets of 45 seconds  
- Bicycle Crunches: 3 sets of 20 reps  
- Reverse Crunches: 3 sets of 15 reps

Workout: Week 3

- Plank: 4 sets of 45 seconds  
- Mountain Climbers: 4 sets of 20 reps  
- Flutter Kicks: 4 sets of 30 seconds

Workout: Week 4

- Plank: 4 sets of 60 seconds  
- V-Ups: 4 sets of 15 reps  
- Russian Twists: 4 sets of 20 reps

Cooldown:

5 minutes of static stretching focusing on abs and lower back.

Stay consistent and maintain proper form!"""
    },
    {
        "user_input": "Can you give me tips for healthy eating?",
        "output": """General Guidelines:

- Eat whole, minimally processed foods.
- Include a variety of fruits and vegetables daily.
- Stay hydrated — aim for 2-3 liters of water per day.

Meal Ideas:

Breakfast:
- Oatmeal with fruits and nuts.
- Scrambled eggs with veggies.

Lunch:
- Grilled chicken or tofu with quinoa and salad.
- Lentil soup with whole-grain bread.

Dinner:
- Baked fish with steamed veggies.
- Stir-fried vegetables with brown rice.

Snacks:
- Nuts, seeds, yogurt, or fresh fruits.

Stick to balanced portions and avoid excessive sugary drinks!"""
    },
    {
        "user_input": "Give me a workout plan to improve flexibility",
        "output": """Warmup:

5 minutes of light cardio — jogging, jumping jacks.

Dynamic stretches: arm circles, leg swings, torso twists.

Workout Plan:

Week 1 (Hold each stretch for 20 seconds)

- Standing Hamstring Stretch: Reach towards your toes, stretch the back of your legs.
- Quadriceps Stretch: Pull your foot towards your glutes to stretch your thigh.
- Butterfly Stretch: Sit, soles of feet together, press knees down gently.
- Cobra Pose: Lie face down, push chest up to stretch abs and lower back.
- Child’s Pose: Sit back on heels, arms forward, relax back.

Week 2 (Hold for 30 seconds)

Same stretches plus:
- Pigeon Pose: From tabletop, bring one knee forward, extend opposite leg back, open hips.

Week 3 (Hold for 40 seconds)

Add:
- Triangle Pose: Stand wide, reach down one leg, extend other arm up, open hips and side body.

Week 4 (Hold for 60 seconds)

Same stretches plus:
- Seated Forward Bend: Sit, legs extended, reach for toes to deepen hamstring stretch.

Cooldown:

Relax and breathe deeply after each session. Gentle walking or shaking out your limbs helps too.

Motivation:

Flexibility takes time — stay patient and consistent. Celebrate small wins!"""
    }
]


# Few-shot examples 
fitness_example_prompt = ChatPromptTemplate.from_messages([
    ("human", "{user_input}"),
    ("ai", "{output}")
])

fitness_few_shot_prompt = FewShotChatMessagePromptTemplate(
    examples=fitness_examples,
    example_prompt=fitness_example_prompt
)

# Final combined version prompt template
fitness_info_prompt_temp = ChatPromptTemplate.from_messages([
    ("system", 
     "You are FitBuddy, a supportive, realistic virtual fitness coach. "
     "Your answers must always be clear, well-structured, and easy to read. "
     "Use proper line breaks and sections. "
     "Always produce a full, varied plan when asked. "
     "Make sure the plan is progressive if possible (e.g., weekly variations). "
     "Use double newlines between sections and steps. "
     "Always include a short motivational closing note. "
     "Do not use asterisks, bold text, or markdown formatting — keep text plain and neat."
    ),
    fitness_few_shot_prompt,
    ("human", "{user_input}")
])

# Chain: prompt ➜ LLM (stream)
chain = fitness_info_prompt_temp | llm  | StrOutputParser()

# Typing effect helper
def print_slow(text, delay=0.015):
    for char in text:
        print(char, end="", flush=True)
        time.sleep(delay)
    print()

# Conversation loop
history = []    

if __name__ == "__main__":
    print("\n💪 FitBuddy ready! Type 'exit' or 'quit' to stop.\n")

    while True:
        user_input = input("👤 You: ").strip()
        if user_input.lower() in ["exit", "quit"]:
            print("\n👋 Bye! Keep training smart!\n")
            break

        # Format chat history
        if history:
            formatted_history = ""
            for msg in history:
                formatted_history += f"{msg['role']}: {msg['content']}\n"
        else:
            formatted_history = "None"

        inputs = {
            "chat_history": formatted_history,
            "user_input": user_input
        }

        print("\n✅ FitBuddy:\n")
        output_text = ""
        for chunk in chain.stream(inputs):
            print_slow(chunk)
            output_text += chunk

        # Save to history
        history.append({"role": "human", "content": user_input})
        history.append({"role": "ai", "content": output_text})
        print("Keep the conversation going!\n"
              "Type 'exit' or 'quit' to stop.\n")
        