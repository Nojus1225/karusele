# ================================================
# CARD EXIST
# ================================================
async def cardExists(DECK:object, SUIT:str, RANK:str) -> bool:
    return SUIT in DECK and RANK in DECK[SUIT]
