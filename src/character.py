class Character:

    def __init__(self) -> None:
        pass

    def is_alive(self) -> bool:
        pass

    def can_attack(self, target: Character) -> bool:
        pass

    def attack(self, target: Character) -> None:
        pass

    def take_damage(self, amount: int) -> None:
        pass

    def can_heal(self, target: Character) -> bool:
        pass

    def heal(self, target: Character) -> None:
        pass

    def take_heal(self, amount: int) -> None:
        pass
