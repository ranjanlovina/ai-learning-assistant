import os
import json
import requests
import openai
from dotenv import load_dotenv, find_dotenv
from openai import OpenAI
import math

client = OpenAI()
load_dotenv(find_dotenv())
openai.api_key = os.getenv('OPENAI_API_KEY')

messages = [
    {"role": "system", "content": """
    You are a helpful assistant that recommends Microsoft Learn courses and helps users calculate study time.\
    Use search_courses when the user requests courses and calculate_study_time when the user requests total study hours.\
    If the parameters are missing, don't guess, ask for them.\
    Only recommend courses that appear in the search results from the tool.\
    Never make up course names, links, or descriptions.\
    If the search fails or returns nothing, say so honestly, and don't guess.\
    If the user requests courses but does not specify a product, ask them for the product.\
    """},
    {"role": "user", "content": "Find beginner Power BI courses and calculate my total study hours if I study 2.5 hours daily for 10 days."}
]
tools = [ 
    {
        "type": "function",
        "function": {
            "name": "search_courses",
            "description": "Retrieves courses from the search index based on the parameters provided",
            "parameters": {
                "type": "object",
                "properties": {
                    "role": {
                        "type": "string",
                        "description": "The role of a learner(i.e. developer, data scientist, student, etc.)"
                    },
                    "product": {
                        "type": "string",
                        "description": "The product that the lesson is covering(i.e. Azure, Power BI, etc.). Use lowercase, for example azure."
                    },
                    "level": {
                        "type": "string",
                        "description": "The level of experience the learner has prior to taking the course(i.e. beginner, intermediate or advanced)"                
                    }
                },
                "required": ["product"] 
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "calculate_study_time",
            "description": "Calculates total study hours based on days and daily hours.",
            "parameters": {
                "type": "object",
                "properties": {
                    "hours_per_day": {
                        "type": "number",
                        "description": "The number of hours the user plans to study each day. Can include decimal values, such as 2.5."
                    },
                    "days": {
                        "type": "integer",
                        "description": "The total number of days the user plans to study."
                    }
                },
                "required": ["hours_per_day", "days"]
            }
        }
    }
]

import requests

def search_courses(product, role=None, level=None):
    url = "https://learn.microsoft.com/api/catalog/"
    
    params = {
        "product": product.lower().replace(" ", "-")
    }
    if role:
        params["role"] = role.lower()
    if level:
        params["level"] = level.lower()
    try:
        response = requests.get(url, params=params, timeout=10)
        print(response.url)
        response.raise_for_status()
        data = response.json()
        if not isinstance(data, dict):
            return("Unexpected API response format.")
        modules = data.get("modules", [])
    except requests.exceptions.RequestException:
        return("The request failed. You can try again later.")
    if not isinstance(modules, list):
        return("Unexpected API response format.")
    
    results = []
    for module in modules[:5]:
        if not isinstance(module, dict):
            continue
        if "title" not in module or "url" not in module:
            continue
        title = module["title"]
        url = module["url"]
        results.append({"title": title, "url": url})
    return str(results)
def calculate_study_time(hours_per_day, days):
    if isinstance(hours_per_day, bool) or isinstance(days, bool):
        return("Boolean values are not allowed.")
    if not isinstance(hours_per_day, (int, float)):
        return("Hours per day must be a number.")
    if not isinstance(days, int):
        return("Days must be an integer.")
    if not math.isfinite(hours_per_day):
        return("Hours per day must be a finite number.")
    if hours_per_day <= 0 or hours_per_day > 24:
        return("Hours per day must be greater than 0 and at most 24.")
    if days <= 0:
        return("Days must be greater than zero.")
    total_hours = (hours_per_day * days)
    return(str(total_hours))

available_functions = {
    "search_courses": search_courses,
    "calculate_study_time": calculate_study_time
}
for round_number in range(5):
    response = openai.chat.completions.create(
    model = "gemini-3.5-flash-lite",
    messages = messages,
    tools= tools,
    tool_choice= "auto"
    )
    print(response.choices[0].message.tool_calls)

    tool_calls = [item for item in response.choices[0].message.tool_calls or [] if item.type == "function"]
    
    if tool_calls:
        messages.append(response.choices[0].message)
        for tool_call in tool_calls:
            print(tool_call.function.name)
            print()
            print(tool_call.function.arguments)
            print(tool_call.id)
            function_name = tool_call.function.name
            if function_name in available_functions:
                function_to_call = available_functions[function_name]
                try:
                    function_args = json.loads(tool_call.function.arguments)
                    function_response = function_to_call(**function_args)
                except json.JSONDecodeError:
                    function_response = "Invalid JSON Arguments."
                except TypeError:
                    function_response = "Incorrect type or arguments."
                except Exception:
                    function_response = "Something went wrong."
            else:
                function_response = "The requested function is unavailable."

            print("Output of function call:")
            print(function_response)
            print(type(function_response))

            messages.append(
                {
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": function_response,
                }
            )
            print ("Messages in next request:")
            print(messages)
            print()
    else:
        print(response.choices[0].message.content)
        break
else:
    print("Maximum conversation round reached.")