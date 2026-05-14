from collections import defaultdict

# user_id -> score
# + = нравится
# - = раздражает
relation = defaultdict(int)


def get_user_score(user_id: int) -> int:
    return relation[user_id]


def add_positive(user_id: int, amount: int = 1):
    relation[user_id] += amount
    print(f"[RELATION] +{amount} -> {user_id} = {relation[user_id]}")


def add_negative(user_id: int, amount: int = 1):
    relation[user_id] -= amount
    print(f"[RELATION] -{amount} -> {user_id} = {relation[user_id]}")


def get_mood_bias(user_id: int):
    """
    возвращает влияние на стиль
    """
    score = relation[user_id]

    if score > 5:
        return "friendly"
    if score < -5:
        return "toxic"
    return "neutral"