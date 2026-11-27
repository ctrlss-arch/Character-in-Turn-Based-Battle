from __future__ import annotations

class Character:

    def __init__(self, HP: int, MP: int, ATK: int, HEAL: int) -> None:
        self.HP = HP
        self.curHP = HP
        self.MP = MP
        self.curMP = MP
        self.ATK = ATK
        self.HEAL = HEAL

    def is_alive(self) -> bool:
        return self.curHP > 0

    def can_attack(self, target: Character) -> bool:
        return self.is_alive() and self.curMP > 0 and target.is_alive()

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
