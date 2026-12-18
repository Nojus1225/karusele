# ================================================
# IMPORTS
# ================================================
from src.engine.deck import getDeck

# ================================================
# CARD EXIST
# ================================================
async def cardExists(SUIT:str, RANK:str) -> bool:
    return SUIT in (await getDeck()) and RANK in (await getDeck())[SUIT]
