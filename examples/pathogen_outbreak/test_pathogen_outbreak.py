from pathogen_outbreak.model import PathogenModel


def test_infection_resolves_after_ten_steps():
    model = PathogenModel(n=10, infn=1, width=5, height=5, rng=42)
    citizen = model.agents[0]
    assert citizen.state == "infected"
    for _ in range(10):
        model.step()
    assert citizen.state in {"immune", "dead"}


def test_no_stage_counter():
    model = PathogenModel(n=10, infn=1, width=5, height=5, rng=42)
    assert not hasattr(model.agents[0], "stage")
