from hypothesis import given, strategies as st
from src.character import Character

@given(st.integers(min_value=0), st.integers(min_value=0), st.integers(min_value=0))
def test_can_attack(HP_a, MP_a, HP_t):
    attacker = Character(HP_a, MP_a, 0, 0)
    target = Character(HP_t, 0, 0, 0)
    if HP_a>0 and MP_a>0 and HP_t>0:
        assert attacker.can_attack(target) == True
    else:
        assert attacker.can_attack(target) == False
    
@given(st.integers(min_value=0), st.integers(min_value=1, max_value=10), st.integers(min_value=1))
def test_attack(ATK_a, MP_a, HP_t):
    attacker = Character(1, MP_a, ATK_a, 0)
    target = Character(HP_t, 0, 0, 0)

    attacker.attack(target)

    assert attacker.curMP == MP_a - 1
    if ATK_a >= HP_t :
        assert target.curHP == 0 and not target.is_alive()
    else :
        assert target.curHP == HP_t - ATK_a and target.is_alive()

    while attacker.can_attack(target):
        attacker.attack(target)
    assert not target.is_alive() or attacker.curMP <= 0

@given(st.integers(min_value=0), st.integers(min_value=0), st.integers(min_value=0))
def test_can_heal(HP_h, MP_h, HP_t):
    healer = Character(HP_h, MP_h, 0, 0)
    target = Character(HP_t, 0, 0, 0)
    if HP_h > 0 and MP_h > 0 and HP_t > 0 :
        assert healer.can_heal(target)
    else :
        assert not healer.can_heal(target)

@given(st.integers(min_value=1), st.integers(min_value=0), st.integers(min_value=1))
def test_heal(MP_h, HEAL_h, HP_t):
    healer = Character(1, MP_h, 0, HEAL_h)
    target = Character(HP_t, 0, 0, 0)
    ATK_e = 10
    enemy = Character(1, 1, ATK_e, 0)

    enemy.attack(target)
    if healer.can_heal(target) :
        healer.heal(target)

        assert healer.curMP == MP_h - 1
        if HEAL_h >= ATK_e:
            assert target.is_full_HP()
        else :
            assert target.curHP == HP_t - ATK_e + HEAL_h
    else :
        assert not target.is_alive()
    