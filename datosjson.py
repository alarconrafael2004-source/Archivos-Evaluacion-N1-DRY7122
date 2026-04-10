import json

with open("myfile.json") as json_file:
    ourjson = json.load(json_file)

token = ourjson.get("token")
expires = ourjson.get("expires_in")

print("Token:", token)
print("Tiempo antes de expirar:", expires)
