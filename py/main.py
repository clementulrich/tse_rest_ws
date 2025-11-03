from fastapi import FastAPI
from pydantic import BaseModel
from typing import List


app = FastAPI()

class Driver (BaseModel):
    name :str
    number: int
    nationality: str

class Team (BaseModel):
    name: str
    drivers: List[Driver]


data = {
    'teams': [
        Team(name='McLaren', drivers=[
            Driver(name='Oscar Piastri', number=81, nationality='Australian'),
            Driver(name='Lando Norris', number=4, nationality='British')
        ]),
        Team(name='Ferrari', drivers=[
            Driver(name='Charles Leclerc', number=16, nationality='Monacan'),
            Driver(name='Lewis Hamilton', number=44, nationality='British')
        ]),
        Team(name='Mercedes', drivers=[
            Driver(name='George Russell', number=16, nationality='British'),
            Driver(name='Kimi Antonelli', number=44, nationality='Italian')
        ])
    ]
}


@app.get("/teams")
def get_teams():
    return data["teams"]


@app.get("/teams/{idx}")
def get_team(idx: int):
    if (idx <= (len(data['teams']) - 1)):
        return data['teams'][idx]
    else:
        return {'message': "Team does not exist"}


@app.get("/teams/{team_idx}/drivers/{driver_idx}")
def get_driver(team_idx: int, driver_idx: int):
    if (team_idx <= (len(data['teams']) - 1)):
        team = data['teams'][team_idx]
        if driver_idx <= (len(team.drivers) - 1):
            return team.drivers[driver_idx]
        else:
            return {'message': "Driver does not exist"}
    else:
        return {'message': "Team does not exist"}


@app.post("/teams")
def post_team(team: str):
    if team in data['teams']:
        return {'message': "Team already exists"}
    else:
        data['teams'].append(team)
        return {'message': "Team added"}


@app.post("/teams/{team_idx}/drivers")
def post_driver(team_idx: int, driver: Driver):
    if team_idx >= len(data['teams']):
        return {'message': 'Team does not exist'}  
    data['teams'][team_idx].drivers.append(driver)
    return {'message': 'Driver added'}


@app.delete("/teams/{idx}")
def delete_team(idx: int):
    if (idx <= (len(data['teams']) - 1)):
        data['teams'].pop(idx)
        return {'message':'Team deleted'}
    else:
        return {'message': "Team does not exist"}


@app.delete("/teams/{team_idx}/drivers/{driver_idx}")
def delete_driver(team_idx: int, driver_idx: int):
    if team_idx >= len(data['teams']):
        return {'message': 'Team does not exist'}
    team = data['teams'][team_idx]
    if driver_idx >= len(team.drivers):
        return {'message': 'Driver does not exist'}
    team.drivers.pop(driver_idx)
    return {'message': 'Driver deleted'}


@app.put("/teams/{idx}")
def update_team(idx: int, team: str):
    if (idx <= (len(data['teams']) - 1)):
        data['teams'][idx] = team
        return {'message':'Team updated'}    
    else:
        return {'message': "Team does not exist"}