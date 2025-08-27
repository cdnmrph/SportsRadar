import requests
import json
from datetime import datetime

x_rapidapi_key = "990c8794-f0fe-4a59-9ee4-7ee1bbb1d142"

todays_date = datetime.now().strftime("%Y-%m-%d")
timezone = "America/Chicago"

baseball = {
    "url" : "https://baseball.highlightly.net/matches",
    "headers" : {
        "x-rapidapi-key" : x_rapidapi_key,
        "x-rapidapi-host": "mlb-college-baseball-api.p.rapidapi.com"
    },
    "query_params" : {
        "league" : "MLB",
        "date" : todays_date,
        "timezone" : timezone,
        "limit" : 3
    }
}

soccer = {
    "url" : "https://soccer.highlightly.net/matches",
    "headers" : {
        "x-rapidapi-key" : x_rapidapi_key,
        "x-rapidapi-host": "football-highlights-api.p.rapidapi.com"
    },
    "query_params" : {
        "date" : todays_date,
        "timezone" : timezone,
        "limit" : 3
    }
}

football = {
    "url" : "https://american-football.highlightly.net",
    "headers" : {
        "x-rapidapi-key" : x_rapidapi_key,
        "x-rapidapi-host": "nfl-ncaa-highlights-api.p.rapidapi.com"
    },
    "query_params" : {
            "date" : todays_date,
            "timezone" : timezone,
            "limit" : 3
        }
}


# Choose which sport to query (baseball or soccer)
sport_configs = {"baseball": baseball, "soccer": soccer, "football" : football}
#print(sport_configs.items())
sport_url = sport_configs["soccer"].get("url")
print(sport_url)
print(sport_configs.get("soccer"))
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










