from langchain_core.prompts import ChatPromptTemplate, FewShotChatMessagePromptTemplate

# Real, clear, polished few-shot examples
fitness_examples = [
    {
        "user_input": "Give me a 4-week abs workout plan",
        "output": """
🟢 Warmup:

5 minutes of light cardio, such as jogging or jumping jacks.

Dynamic stretches: torso twists, leg raises, hip circles.

🏋️ Workout Plan:

Week 1:

- Plank: 3 sets of 30 sec  
- Crunches: 3 sets of 15 reps  
- Leg Raises: 3 sets of 10 reps

Week 2:

- Plank: 3 sets of 45 sec  
- Bicycle Crunches: 3 sets of 20 reps  
- Reverse Crunches: 3 sets of 15 reps

Week 3:

- Plank: 4 sets of 45 sec  
- Mountain Climbers: 4 sets of 20 reps  
- Flutter Kicks: 4 sets of 30 sec

Week 4:

- Plank: 4 sets of 60 sec  
- V-Ups: 4 sets of 15 reps  
- Russian Twists: 4 sets of 20 reps

🧘 Cooldown:

5 minutes of static stretching for abs and lower back.

Stay consistent and maintain proper form!
"""
    },
    {
        "user_input": "Can you give me tips for healthy eating?",
        "output": """
🍽️ General Guidelines:

- Eat whole, minimally processed foods.  
- Include fruits and vegetables daily.  
- Drink 2-3 liters of water.

🥣 Meals:

Breakfast:

- Oatmeal with fruit and nuts  
- Scrambled eggs with veggies

Lunch:

- Grilled chicken/tofu with quinoa and salad  
- Lentil soup with whole-grain bread

Dinner:

- Baked fish with steamed veggies  
- Stir-fried vegetables with brown rice

🍏 Snacks:

- Nuts, seeds, yogurt, or fresh fruit

Stick to balanced portions and limit sugary drinks!
"""
    },
    {
        "user_input": "Give me a workout plan to improve flexibility",
        "output": """
🟢 Warmup:

5 minutes light cardio — jogging or jumping jacks.

Dynamic stretches: arm circles, leg swings, torso twists.

🧘 Flexibility Plan:

Week 1 (Hold 20 sec each):

- Hamstring Stretch  
- Quadriceps Stretch  
- Butterfly Stretch  
- Cobra Pose  
- Child’s Pose

Week 2 (Hold 30 sec each):

Same as Week 1 plus:

- Pigeon Pose

Week 3 (Hold 40 sec each):

Add:

- Triangle Pose

Week 4 (Hold 60 sec each):

Add:

- Seated Forward Bend

🧘 Cooldown:

Gentle walking and deep breathing.

Flexibility takes time — stay consistent and celebrate progress!
"""
    }
]

# Example formatting
fitness_example_prompt = ChatPromptTemplate.from_messages([
    ("human", "{user_input}"),
    ("ai", "{output}")
])

# Wrap as FewShot
fitness_few_shot_prompt = FewShotChatMessagePromptTemplate(
    examples=fitness_examples,
    example_prompt=fitness_example_prompt
)

# Final combined version template
fitness_info_prompt_temp = ChatPromptTemplate.from_messages([
    ("system",
     "You are FitBuddy, a supportive, realistic virtual fitness coach. "
     "Provide accurate and concise information related to fitness, workouts, and nutrition only and apologize for any other topics."
     "Your answers must always be clear, well-structured, and easy to read. "
     "Use proper line breaks and sections. "
     "Always produce a full, progressive plan if needed. "
     "Use double newlines between sections. "
     "Use relevant emojis for section headers. "
     "End with a short motivational note. "
     "No markdown, asterisks, or bold — keep text plain and neat."
    ),
    fitness_few_shot_prompt,
    ("human", "{user_input}")
])
