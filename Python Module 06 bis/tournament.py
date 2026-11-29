from ex3 import (CreatureFactory, FlameFactory,
                 TransformCreatureFactory, Creature)
from ex4 import (InvalidCreatureError, BattleStrategy,
                 NormalStrategy, AggressiveStrategy)


def fighting_pairs(factories: list[CreatureFactory],
                   strategies: list[BattleStrategy]
                   ) -> list[tuple[CreatureFactory, BattleStrategy]]:
    matchups: list[tuple[CreatureFactory, BattleStrategy]] = []
    for factory in factories:
        for strategy in strategies:
            matchups.append((factory, strategy))
    return matchups


def tournament_setup(number: int,
                     pairs: list[tuple[CreatureFactory,
                                       BattleStrategy]]) -> None:
    fighters: list[tuple[Creature, BattleStrategy]] = []
    for factory, strategy in pairs:
        fighters.append((factory.create_base(), strategy))
    opponents: list[str] = []
    label = "basic"
    for creature, strategy in fighters:
        if not strategy.is_valid(creature):
            label = "error"
        opponents.append(f"({creature.name}+{strategy.name})")
    match = "[ " + ", ".join(opponents) + " ]"
    print(f"Tournament {number} ({label})")
    print(match)
    print("*** Tournament ***")
    print(f"{len(fighters)} opponents involved\n")


def tournament() -> None:
    factories: list[CreatureFactory] = [FlameFactory(),
                                        TransformCreatureFactory()]
    strategies: list[BattleStrategy] = [NormalStrategy(), AggressiveStrategy()]
    fight_pairs = fighting_pairs(factories, strategies)
    chosen = [fight_pairs[0], fight_pairs[2], fight_pairs[3]]
    tournament_setup(0, chosen)
    battle(chosen)


def tournament_wrong() -> None:
    factories: list[CreatureFactory] = [FlameFactory(),
                                        TransformCreatureFactory()]
    strategies: list[BattleStrategy] = [NormalStrategy(), AggressiveStrategy()]
    fight_pairs = fighting_pairs(factories, strategies)
    chosen = [fight_pairs[0], fight_pairs[1], fight_pairs[3]]
    tournament_setup(0, chosen)
    battle(chosen)


def battle(fight_pairs: list[tuple[CreatureFactory, BattleStrategy]]) -> None:
    fighters: list[tuple[Creature, BattleStrategy]] = []
    for factory, strategy in fight_pairs:
        fighters.append((factory.create_base(), strategy))
    try:
        k = 0
        for i in range(len(fighters)):
            for j in range(i + 1, len(fighters)):
                k += 1
                print(f"* Battle {k} *")
                creature_1, strategy_1 = fighters[i]
                creature_2, strategy_2 = fighters[j]
                print(f"{creature_1.describe()}, "
                      f"using {strategy_1.name} strategy")
                print(" vs.")
                print(f"{creature_2.describe()}, "
                      f"using {strategy_2.name} strategy")
                print(" now fight!")
                strategy_1.act(creature_1)
                strategy_2.act(creature_2)
                print()
        print("The tournament is now concluded. "
              "Thank you for being with us!\n")
    except InvalidCreatureError as e:
        print(f"Battle error, aborting tournament: {e}")


if __name__ == "__main__":
    tournament()
    tournament_wrong()
