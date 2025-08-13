import openai

openai.api_key = "insert here your openai api key"

company_requests = '''insert here the job description with its requirements'''

def generate(user_input):

    
   
    prompt = '''Make an objective analysis of how the candidate fits in our job requirements with a percentage of how good of a fit it could be using a list of pros and cons. Don't make an introduction on the candidate, just compare and see if its fit. Here are the company requirements''' + company_requests + user_input
    


    response = openai.chat.completions.create(model = "gpt-3.5-turbo",
                     messages = [ {'role': 'user', 'content': prompt }],
                     max_tokens = 400)

    ai_output = response.choices[0].message.content.strip()

    return ai_output

