from ex3 import CreatureFactory, FlameFactory, TransformCreatureFactory


def factory_test(factory: CreatureFactory) -> None:
    print("Testing factory")
    base = factory.create_base()
    evolved = factory.create_evolved()
    print(base.describe())
    print(base.attack())
    print(evolved.describe())
    print(evolved.attack())


def battle(first: CreatureFactory, second: CreatureFactory,) -> None:
    print("Testing battle")
    creature1 = first.create_base()
    creature2 = second.create_base()
    print(creature1.describe())
    print(creature2.describe())
    print(creature1.attack())
    print(creature2.attack())


if __name__ == "__main__":
    factory_test(FlameFactory())
    print()
    factory_test(TransformCreatureFactory())
    print()
    battle(FlameFactory(), TransformCreatureFactory())
