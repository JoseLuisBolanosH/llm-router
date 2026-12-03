import os
import time
from pathlib import Path

import yaml
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
config = yaml.safe_load(Path("config.yaml").read_text(encoding="utf-8"))

client = OpenAI(
    base_url = config["provider"]["base_url"],
    api_key = os.getenv("OPENROUTER_API_KEY"),
)

question = "What is the capital of Colombia?"

start = time.perf_counter()
response = client.chat.completions.create(
    model = config["models"]["cheap"],
    messages = [{"role": "user", "content": question}],
    temperature = 0,
)

elapsed = time.perf_counter() - start

print("Question:       ", question)
print("Answer:         ", response.choices[0].message.content)
print("Input tokens:   ", response.usage.prompt_tokens)
print("Output tokens:  ", response.usage.completion_tokens)
print(f"Latency:       {elapsed:.1f} s")

usage = response.usage
price = config["prices"][config["models"]["cheap"]]
cost = (usage.prompt_tokens * price["input"] + usage.completion_tokens * price["output"]) / 1_000_000
print(f"Cost:          ${cost:.7f}")