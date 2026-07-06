import os
import json
import boto3
from dotenv import load_dotenv

load_dotenv()

print("AI Chatbot Started 🚀")

bedrock = boto3.client(
    "bedrock-runtime",
    region_name="us-west-2"
)

print("Bedrock connected successfully ✅")

while True:
    user_input = input("\nYou: ")

    if user_input.lower() in ["exit", "quit"]:
        print("Goodbye! 👋")
        break

    response = bedrock.invoke_model(
        modelId="arn:aws:bedrock:us-west-2:120415018323:inference-profile/global.amazon.nova-2-lite-v1:0",
        body=json.dumps({
            "messages": [
                {
                    "role": "user",
                    "content": [
                        {
                            "text": user_input
                        }
                    ]
                }
            ]
        }),
        contentType="application/json",
        accept="application/json"
    )

    response_body = json.loads(response["body"].read())

    print(response_body)   # Temporary debugging

    # Ippo answer extract panna try pannadhe
    # Mudhala JSON structure paapom
    

   