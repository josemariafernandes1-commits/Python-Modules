from abc import ABC, abstractmethod
from ex3 import Creature, TransformCapability


class InvalidCreatureError(Exception):
    pass


class BattleStrategy(ABC):
    name: str

    @abstractmethod
    def act(self, creature: Creature) -> None:
        ...

    @abstractmethod
    def is_valid(self, creature: Creature) -> bool:
        ...


class NormalStrategy(BattleStrategy):
    name = "Normal"

    def act(self, creature: Creature) -> None:
        if not self.is_valid(creature):
            raise InvalidCreatureError("Invalid Creature "
                                       f"'{type(creature).__name__}' "
                                       "for this aggressive strategy")
        print(creature.attack())

    def is_valid(self, creature: Creature) -> bool:
        return isinstance(creature, Creature)


class AggressiveStrategy(BattleStrategy):
    name = "Aggressive"

    def act(self, creature: Creature) -> None:
        if not isinstance(creature, TransformCapability):
            raise InvalidCreatureError("Invalid Creature "
                                       f"'{type(creature).__name__}' "
                                       "for this aggressive strategy")
        print(creature.transform())
        print(creature.attack())
        print(creature.revert())

    def is_valid(self, creature: Creature) -> bool:
        return isinstance(creature, TransformCapability)
