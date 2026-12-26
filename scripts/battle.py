"""Battle/dialogue handling by inputs only; state read for observation."""
from emu import enemy_party, battle_party
def fight_a_mash(e, log=print, max_presses=220):
    """Press A (FIGHT -> first move) until enemy party fainted + dialogue done.
    Returns True if a battle was actually fought."""
    en = enemy_party(e)
    if not en or en[0]['hp'] == 0:
        return False
    log(f'battle: enemy species {en[0]["species"]} lv{en[0]["level"]} hp{en[0]["hp"]}')
    dead_at = None
    for i in range(max_presses):
        e.press('A', hold=6, after=55)
        en = enemy_party(e)
        if (not en or en[0]['hp'] == 0) and dead_at is None:
            dead_at = i
        if dead_at is not None and i - dead_at >= 35:
            break
    log(f'battle done: party {[(m["species"],m["level"],m["hp"],m["exp"]) for m in battle_party(e)]}')
    return True
def talk_a_mash(e, presses=30):
    for _ in range(presses):
        e.press('A', hold=6, after=55)
