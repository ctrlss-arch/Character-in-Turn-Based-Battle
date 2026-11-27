from hypothesis import given, settings, Verbosity, strategies as st
from src import Character

@given(st.integers(min_value=0), st.integers(min_value=0), st.integers(min_value=0))
def test_can_attack(HP_a, MP_a, HP_t):
    attacker = Character(HP_a, MP_a, 0, 0)
    target = Character(HP_t, 0, 0, 0)
    if HP_a>0 and MP_a>0 and HP_t>0:
        assert attacker.can_attack(target) == True
    else:
        assert attacker.can_attack(target) == False
    
def test_attack():
    pass

def test_can_heal():
    pass

def test_heal():
    pass
