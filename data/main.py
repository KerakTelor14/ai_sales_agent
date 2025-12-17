# main.py

from data_loader import load_sales_data
from agent import run_agent

df = load_sales_data()

print("AI Sales Agent (CSV powered)")
print("Type 'exit' to quit\n")

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Agent: Goodbye!")
        break

    response = run_agent(user_input, df)
    print("Agent:", response)
