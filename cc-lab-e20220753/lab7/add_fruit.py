
import json
import requests

url = 'https://va1m5g9lbj.execute-api.us-east-1.amazonaws.com/v1'

new_fruit = {
    'name': 'Grapes',
    'color': 'Green',
    'flavor': 'Sour'
}

final_url = f'{url}/fruit'

response = requests.post(final_url, json=new_fruit)

print("POST Status Code:", response.status_code)
print("POST Response:")
print(response.text)

final_url = f'{url}/fruit/Grapes'

response = requests.get(
    final_url,
    params={'color': 'Green'}
)

print("\nGET Status Code:", response.status_code)
print("GET Response:")
print(json.dumps(response.json(), indent=4))
