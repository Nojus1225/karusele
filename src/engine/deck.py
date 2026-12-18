# ================================================
# IMPORTS
# ================================================
from src.utils.cardExists import cardExists

# ================================================
# DECK
# ================================================
deck:object = {}

# ================================================
# CARDS TYPES
# ================================================
SUITS:object = ["♠", "♥", "♦", "♣"]
RANKS:object = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "A", "K", "Q"]

# ================================================
# GET DECK
# ================================================
async def getDeck() -> object:
    return deck

# ================================================
# CREATE DECK
# ================================================
async def createDeck() -> bool:
    for SUIT in SUITS:
        deck[SUIT] = []
        for RANK in RANKS:
            deck[SUIT].append(RANK)
    deck["JOKER"] = ["11", "15", "20"]
    return True

# ================================================
# REMOVE CARD FROM DECK
# ================================================
async def removeCard(SUIT:str, RANK:str) -> bool:
    if (await cardExists(DECK=deck, SUIT=SUIT, RANK=RANK)):
        deck[SUIT].remove(RANK)
        return True
    else:
        return False
