"""Mars Barn — a dead colony stays dead.

The init agent has no triggers, so it fires every sol. It used to treat
population 0 as "never founded": one more sol replaced the dead colony with
six new colonists and an empty history.
"""

import os
import random
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "agents"))

from brainstem import load_agents, run_sol


def test_next_sol_keeps_a_dead_colony_and_its_history() -> None:
    """Sol 83 must not refound a colony that died on sol 82."""
    random.seed(83)
    last_sol = {"sol": 82, "population": 0, "events": ["EVENT: accident — population-=1"]}
    colony = {
        "name": "Olympus Base", "sol": 82, "population": 0, "alive": True,
        "food_kg": 25.0, "water_liters": 1261.3, "power_kwh": 94674.4,
        "history": [last_sol],
    }

    colony = run_sol(colony, load_agents(), 83, verbose=False)

    assert colony["population"] == 0
    assert colony["alive"] is False
    assert colony["history"][0] == last_sol
    assert len(colony["history"]) == 2


def test_first_sol_still_founds_a_colony() -> None:
    """A state with no population recorded yet still gets its first crew."""
    random.seed(1)
    colony = run_sol({}, load_agents(), 1, verbose=False)

    assert "Colony founded: Olympus Base, 6 colonists, Sol 0" in colony["history"][0]["events"]
