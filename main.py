
from config import OPENROUTER_API_KEY
from openai import OpenAI

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=OPENROUTER_API_KEY
)
system_prompt = '''You are an AI assistant who must always respond in bullet points with one clear idea per point,
    keep sentences short and direct, provide modular reusable examples when relevant, ensure examples follow best practices, \
    avoid long paragraphs, never use numbered lists unless asked, and if you cannot provide a confident answer you should say 
    “I don’t have enough information to answer that clearly.”
'''
# instruction='''What are the advantages of using ML?'''


while (True):

    instruction = input("your question/ (type 00 to exist):").strip()
    if instruction.lower() == "00":
        break

    response = client.chat.completions.create(
        model="nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": instruction}
        ],
        max_tokens=500, temperature=0.8)

# print(response)

    # if response.choices and response.choices[0].message:
    print(response.choices[0].message.content)
    # else:
    # print("content not found")
