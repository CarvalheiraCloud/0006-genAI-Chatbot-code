import boto3
import json
import os
import platform
from botocore.exceptions import ClientError

bot_name = "Bot Assistent"
model_id = "amazon.titan-text-express-v1"

client = boto3.client(
    service_name='bedrock-runtime', 
    region_name="us-east-1")

history = []

def get_request_config():
    return json.dumps({
            "inputText": "\n".join(history),
            "textGenerationConfig": {
                "maxTokenCount": 4096,
                "stopSequences": [],
                "temperature": 0,
                "topP": 1
            }
    })

def addHistory(text:str):
    history.append(text)


######################################

if platform.system() == "Windows":
    os.system('cls')
else:
    os.system('clear')

print("######################################")
print("###        CHATBOT ACTIVATED       ###")
print("######################################")
print("IS THERE A TOPIC YOU'RE CURIOUS ABOUT?")

while True:
    user_input = input("\nUser: ")
    addHistory("User: " + user_input)

    if user_input.lower() == "exit" or user_input.lower() == "bye":
        print(bot_name + ": Bye bye!")        
        break

    if user_input.strip() == "":
        print(bot_name + ": I don't understand you!")
    else:
        try:
            modelInvoke = client.invoke_model(
                body=get_request_config(), 
                modelId=model_id, 
                accept="application/json", 
                contentType="application/json")
        except (ClientError, Exception) as e:
            print(f"ERROR: Can't invoke '{model_id}'. Reason: {e}")
            exit(1)       

        responseCall = json.loads(modelInvoke.get('body').read())
        outputBodyText = responseCall.get('results')[0].get('outputText').strip()
        #outputBodyTextToken = responseCall.get('results')[0].get('tokenCount')
        
        addHistory(outputBodyText)
        
        print("\n" + bot_name + ": " + outputBodyText.replace("Bot",""))
        #print(f'total of output tokens: {outputBodyTextToken}')