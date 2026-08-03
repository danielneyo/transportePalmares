from fastapi import FastAPI, HTTPException 
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI() 

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


DADOS_ONIBUS = {
    "origem":"Palmares",
    "destinos": [
        {
            "Cidade":"Catende",
            "horarios": {
                "Dia_Util":["05:30","06:30","17:00","18:15"],
                "sabado":["05:30","06:30","17:00","18:15"],
                "Domingo":["20:00"]
            }
        },
        {
            "Cidade":"Caruaru",
            "horarios":{
                "Dia_Util":["05:30","06:30","07:30","08:30","09:30","10:30","11:30","12:30","13:30","14:30","15:30","16:30","17:30","18:30"],
                "sabado":["05:30","06:30","07:30","08:30","09:30","10:30","11:30","12:30","13:30","14:30","15:30","16:30","17:30","18:30"],
                "Domingo":["06:30","07:30","08:30","09:30","10:30","11:30","12:30","13:30","14:30","15:30","16:30","17:30","18:30"]
            }
        },
        {
            "Cidade":"Tamandaré",
            "horarios":{
                "Dia_Util":["05:30","11:00","15:00"],
                "sabado":["05:30","11:00","15:00"],
                "Domingo":["05:30","11:00","15:00"]

            }
        },
        {
            "Cidade":"São José da Coroa Grande",
            "horarios":{
                "Dia_Util":["06:30","07:30","08:30","10:00","12:50","17:00"],
                "sabado":["06:30","07:30","08:30","10:00","12:50","17:00"],
                "Domingo":["06:30","07:30","08:30","10:00","12:50","17:00"]
            }
        },
        {
            "Cidade":"Gameleira",
            "horarios":{
                "Dia_Util":["06:00","07:00","09:00","11:30","13:30","16:30"],
                "sabado":["06:00","07:00","09:00","11:30","13:30","16:30"],
                "Domingo":["07:00","09:00","11:30","14:30"]
            }
        },
        {
            "Cidade":"Santa Tereza",
            "horarios":{
                "Dia_Util":["07:30","11:30","13:30","15:30","17:30"],
                "sabado":["07:30","11:30","13:30","15:30","17:30"]
            }
        },
        {
            "Cidade":"Joaquim Nabuco",
            "horarios":{
                "Dia_Util":["06:40","07:20","08:00","08:40","09:20","12:00","14:00","16:00","18:00","19:00"],
                "sabado":["06:40","07:20","08:00","08:40","09:20","12:00","14:00","16:00","18:00","19:00"],
                "Domingo":["07:00","09:00","11:00","15:00","18:00"]
            }
        },
        {
            "Cidade":"Recife",
            "horarios":{
                "Dia_Util":["04:30","05:30","06:30","07:30","09:00","11:00","12:30","14:00","15:30","17:30"],
                "sabado":["05:30","06:30","07:30","09:00","11:00","12:30","14:00","15:30","17:30"],
                "Domingo":["05:30","07:30","10:30","12:30","14:30","17:30"]
            }
        }
    ]
} 

# Rota para pegar todos os dados 

@app.get("/")

def lista_todos():
    return DADOS_ONIBUS

@app.get("/horarios/{cidade}")

def obter_horarios(cidade:str):
    for destino in DADOS_ONIBUS["destinos"]:
        if destino["Cidade"].lower() == cidade.lower():
            return destino
    raise HTTPException(status_code=404, detail="Cidade não Encontrada!!!")