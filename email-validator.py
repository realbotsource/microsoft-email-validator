import requests

url = "https://microsoft-validator.p.rapidapi.com/check"

querystring = {"emailAddress":"test@example"}

headers = {
	"x-rapidapi-key": "YOUR_RAPIDAPI_KEY",
	"x-rapidapi-host": "microsoft-validator.p.rapidapi.com"
}

response = requests.get(url, headers=headers, params=querystring)

print(response.json())
