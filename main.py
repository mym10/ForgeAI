from dotenv import load_dotenv
from openai import OpenAI
from planner.planner import Planner

def main():
    load_dotenv()
    client = OpenAI()
    planner = Planner(client)

    task = input("Enter task: ")
    plan = planner.create_plan(task)

    print(plan)

if __name__ == "__main__":
    main()