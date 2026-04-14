from enum import Enum
from pydantic import BaseModel, PositiveInt, Field

class RolJugador(Enum):
    basico= "basico"
    premium = "premium"

class Jugador(BaseModel):
    id: PositiveInt
    name: str = Field(max_length=20)
    rol: RolJugador

dic_jugador = {
    'id': 1,
    'name': 'Juan',
    'rol': 'basico'
}

jugador = Jugador(**dic_jugador)
print(jugador.model_dump_json())