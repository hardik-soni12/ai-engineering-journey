from .database import tempDB
from .config import settings

def context_manager(user_input: str) -> str:
    ttl_data: str = ''
    for i, data in tempDB.items():
        ttl_data += str(data.get('user', '')) + '\n' + str(data.get('model_response', 'no result')) + '\n'
    ttl_data += '\n' + user_input

    return ttl_data
