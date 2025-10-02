import json
from itertools import cycle
import datetime
import random

def get_prompts(prompt_file):
    with open(prompt_file) as json_data:
        data = json.load(json_data)
        return data

def select_prompts(prompts):
    selections = []
    for k, v in zip(
        zip(prompts["inktober"], prompts["drawctober"]), cycle(prompts["drawlloween"])
    ):
        selections.append(list(list(k) + [v]))
    return selections

def select_one_prompt(daily_prompts):
    today_selection = []
    today = datetime.datetime.today().day
    number = random.randrange(0, len(daily_prompts[0]) - 1)
    daily_prompt = daily_prompts[today][number]
    return daily_prompt

def run_prompt_decider():
    print("Hello from prompt-decider!")
    prompts = get_prompts("prompts.json")
    daily_prompts = select_prompts(prompts)
    todays_prompt = select_one_prompt(daily_prompts)
    return todays_prompt

if __name__ == "__main__":
    pass

