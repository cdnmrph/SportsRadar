import requests
import json
from datetime import datetime
from config import *

todays_date = datetime.now().strftime("%Y-%m-%d")
timezone = "America/Chicago"

baseball = {
    "url" : BASEBALL_URL,
    "headers" : {
        "x-rapidapi-key" : X_RAPIDAPI_KEY,
        "x-rapidapi-host": MLB_API_HOST
    },
    "query_params" : {
        "league" : "MLB",
        "date" : todays_date,
        "timezone" : timezone,
        "limit" : 3
    }
}

soccer = {
    "url" : SOCCER_URL,
    "headers" : {
        "x-rapidapi-key" : X_RAPIDAPI_KEY,
        "x-rapidapi-host": SOCCER_API_HOST
    },
    "query_params" : {
        "date" : todays_date,
        "timezone" : timezone,
        "limit" : 3
    }
}

football = {
    "url" : FOOTBALL_URL,
    "headers" : {
        "x-rapidapi-key" : X_RAPIDAPI_KEY,
        "x-rapidapi-host": FOOTBALL_API_HOST
    },
    "query_params" : {
            "date" : todays_date,
            "timezone" : timezone,
            "limit" : 3
        }
}

sport_configs = {"baseball": baseball, "soccer": soccer, "football" : football}
favorite_sports = []
print("Enter sports & type exit when done")

exit_loop = 0
sport_num = 0
while(exit_loop != 1):
    sport_num = sport_num + 1
    sport = input(f"Enter sport {sport_num}: ")
    if (sport != ("exit")):
        favorite_sports.append(sport)
    else:
        exit_loop = 1
        break
print(favorite_sports)


for sport_name in favorite_sports:
    print(f"\n=== {sport_name.upper()} ===")
    current_sport_req = sport_configs[sport_name]
    
    
    response = requests.get(current_sport_req["url"], headers=current_sport_req["headers"], params=current_sport_req["query_params"])
    status_code = response.status_code
    json_data = response.json()
    
    print(f"Status Code: {status_code}")
    print("Response Data:")
    print(json.dumps(json_data, indent=2))
    
    if status_code == 200 and "data" in json_data:
        print(json.dumps(json_data, indent=2))
    else:
        print(f"Error: {json_data}")










