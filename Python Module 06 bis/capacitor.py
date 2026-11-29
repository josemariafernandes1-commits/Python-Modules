from ex3 import TransformCreatureFactory, TransformCapability


def capacitor() -> None:
    print("Testing Creature with transform capability base:")
    transform = TransformCreatureFactory()
    base = transform.create_base()
    if isinstance(base, TransformCapability):
        print(base.describe())
        print(base.attack())
        print(base.transform())
        print(base.attack())
        print(base.revert())
    else:
        print("Invalid creature for transformation!")
    print("\nTesting Creature with transform capability evolved:")
    transform = TransformCreatureFactory()
    evolved = transform.create_evolved()
    if isinstance(evolved, TransformCapability):
        print(evolved.describe())
        print(evolved.attack())
        print(evolved.transform())
        print(evolved.attack())
        print(evolved.revert())
    else:
        print("Invalid creature for transformation!")


if __name__ == "__main__":
    capacitor()
