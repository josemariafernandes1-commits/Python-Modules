from .creature import Creature
from .capabilities import TransformCapability


class Flameling(Creature):
    def __init__(self) -> None:
        super().__init__("Flameling", "Fire")

    def attack(self) -> str:
        return (f"{self.name} uses Ember!")


class Pyrodon(Creature):
    def __init__(self) -> None:
        super().__init__("Pyrodon", "Fire/Flying")

    def attack(self) -> str:
        return (f"{self.name} uses Flamethrower!")


class Shiftling(Creature, TransformCapability):
    def __init__(self) -> None:
        Creature.__init__(self, "Shiftling", "Normal")
        TransformCapability.__init__(self)

    def attack(self) -> str:
        if not self.morph:
            return (f"{self.name} attacks normally.")
        else:
            return (f"{self.name} performs a boosted strike!")

    def transform(self) -> str:
        if not self.morph:
            self.morph = True
            return (f"{self.name} shifts into a sharper form!")
        else:
            return (f"{self.name} already underwent "
                    "transformation. Action failed!")

    def revert(self) -> str:
        if self.morph:
            self.morph = False
            return (f"{self.name} returns to normal.")
        else:
            return (f"{self.name} already stabilized form. Action failed!")


class Morphagon(Creature, TransformCapability):
    def __init__(self) -> None:
        Creature.__init__(self, "Morphagon", "Normal/Dragon")
        TransformCapability.__init__(self)

    def attack(self) -> str:
        if not self.morph:
            return (f"{self.name} attacks normally.")
        else:
            return (f"{self.name} unleashes a devastating morph strike!")

    def transform(self) -> str:
        if not self.morph:
            self.morph = True
            return (f"{self.name} morphs into a dragonic battle form!")
        else:
            return (f"{self.name} already underwent "
                    "transformation. Action failed!")

    def revert(self) -> str:
        if self.morph:
            self.morph = False
            return (f"{self.name} stabilizes its form.")
        else:
            return (f"{self.name} already stabilized form. Action failed!")
