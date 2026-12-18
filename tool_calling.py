from google import genai
from pydantic import BaseModel
from dotenv import load_dotenv
import os

load_dotenv()

client = genai.Client(
    api_key=os.getenv('GEMINI_API')
    )

# The problem: Model does not have access to real time data
'''response = client.interactions.create(
    model=os.getenv('LLM_MODEL'),
    system_instruction='You are a helpful AI Assistant.',
    input='What is the current weather in Nagpur today',
)'''

# print(response.output_text)


# here we'll create a temporary dummy weather function
# 1. define the actual python function
def get_weather(city: str) -> dict:
    return {
        'city': city,
        'temprature': 20,
        'unit': 'celcius',
        'condition': 'sunny'
    }


# 2. Describe the function to the model (the tool defination)
tools = [
    {
        'type': 'function',
        'name': 'get_weather',
        'description': 'get the current weather for a given city.',
        'parameters': {
            'type': 'object',
            'properties':{
                'city': {
                    'type': 'string',
                    'description': 'The city to get weather for.'
                }
            },
            'required': ['city']
        }
    }
]


# 3 - send the tools and questions to the ai model
response = client.interactions.create(
    model=os.getenv('LLM_MODEL'),
    system_instruction='You are a helpful AI Assistant.',
    input='What is the current weather in Nagpur today',
    tools=tools
)


# 4. Inspect the response and execute the requested function
function_results = []

for step in response.steps:
    if step.type == 'function_call':
        if step.name == 'get_weather':
            res = get_weather(**step.arguments)
            print("Python function result:", res)

            function_results.append({
                'type':'function_result',
                'name': step.name,
                'call_id': step.id,
                'result': res 
            })


# 5. Send the function result back to Gemini
if function_results:
    final_response = client.interactions.create(
        model=os.getenv('LLM_MODEL'),
        previous_interaction_id=response.id,
        tools=tools,
        input=function_results
    )

    print("\nFinal AI response:")
    print(final_response.output_text)

else:
    print(response.output_text)