from Question import Question

quesion_prompts = [
    "What color are apples?\n(a) Red/Green\n(b) Orange\n(c) Yellow\n\n",
    "What color are Bananas?\n(a) Yellow\n(b) Pink\n(c) Red\n\n",
    "What color are Strawberries?\n(a) Brown\n(b) Red\n(c) Orange\n\n",
]

questions= [
    Question(quesion_prompts[0],"a"),
    Question(quesion_prompts[1],"a"),
    Question(quesion_prompts[2],"b"),
]

def run_test(questions):
    score= 0
    for question in questions:
        answer = input(question.prompt)
        if answer == question.answer:
            score += 1
    print(f"You got {score}/{len(questions)} correct")
run_test(questions)