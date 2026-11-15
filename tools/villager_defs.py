"""The P() helper for villagers_*.py (SPOILERS files): one villager's own talk as a dict (townsfolk._build_people)."""


def P(name, like, greets, asides, checks, win, lose, after, gift=None, card=None):
    d = dict(name=name, like=like, greets=greets if isinstance(greets, list) else [greets],
             asides=asides if isinstance(asides, list) else [asides], checks=checks, win=win, lose=lose, after=after)
    if gift is not None:
        d["gift"] = gift
    if card is not None:
        d["card"] = card
    return d
