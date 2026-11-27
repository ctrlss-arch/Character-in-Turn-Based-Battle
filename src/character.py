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

    def is_full_HP(self) -> bool:
        return self.curHP == self.HP

    def can_attack(self, target: Character) -> bool:
        return self.is_alive() and self.curMP > 0 and target.is_alive()

    def attack(self, target: Character) -> None:
        self.curMP -= 1
        target.take_damage(self.ATK)

    def take_damage(self, amount: int) -> None:
        if amount > self.curHP :
            self.curHP = 0
        else :
            self.curHP -= amount

    def can_heal(self, target: Character) -> bool:
        return self.is_alive() and target.is_alive() and self.curMP > 0

    def heal(self, target: Character) -> None:
        self.curMP -= 1
        target.take_heal(self.HEAL)

    def take_heal(self, amount: int) -> None:
        self.curHP += amount
        if self.curHP > self.HP :
            self.curHP = self.HP

