"""Smoke tests for Crucible project — 6 tests total."""
import importlib


def test_import_crucible():
    """Test 1: crucible package imports successfully."""
    mod = importlib.import_module("crucible")
    assert hasattr(mod, "__version__")


def test_mock_agents():
    """Test 2: all agent stubs are importable."""
    agent_names = [
        "element_handler", "reaction_engine", "discovery_logger",
        "recipe_book", "visual_effects", "progress_tracker", "hint_system",
    ]
    for name in agent_names:
        mod = importlib.import_module(f"crucible.agents.{name}")
        assert mod is not None


def test_server_app():
    """Test 3: FastAPI app exists and serves HTML at /."""
    from fastapi.testclient import TestClient
    from crucible.server import app
    client = TestClient(app)
    resp = client.get("/")
    assert resp.status_code == 200
    assert "Crucible" in resp.text
    assert "alchemy" in resp.text.lower() or "cauldron" in resp.text.lower()


def test_cli_app():
    """Test 4: typer CLI app is defined."""
    from crucible.cli import app
    assert app is not None
    # Should have registered commands
    commands = [cmd.callback.__name__ for cmd in app.registered_commands if cmd.callback]
    assert "run" in commands
    assert "version" in commands
    assert "reactions" in commands


def test_pipeline():
    """Test 5: reaction pipeline — combining elements yields correct results."""
    from crucible.server import REACTIONS, BASE_ELEMENTS, ELEMENT_COLORS
    assert len(BASE_ELEMENTS) == 4
    assert "Water" in BASE_ELEMENTS
    assert "Fire" in BASE_ELEMENTS
    assert all(isinstance(r, tuple) and len(r) == 3 for r in REACTIONS)
    # Spot-check known reaction
    assert ("Water", "Fire", "Steam") in REACTIONS


def test_reaction_rules():
    """Test 6: at least 30+ reactions defined with valid element references."""
    from crucible.server import REACTIONS, ALL_REACTIONS, ELEMENT_COLORS
    assert len(ALL_REACTIONS) >= 30, f"Only {len(ALL_REACTIONS)} reactions, need 30+"
    # Every reaction result should have a color defined
    for a, b, result in ALL_REACTIONS:
        assert result in ELEMENT_COLORS, f"Missing color for {result}"
    # Verify chain discovery: Steam appears as both a result and an input
    results = {r for _, _, r in ALL_REACTIONS}
    inputs = set()
    for a, b, _ in ALL_REACTIONS:
        inputs.add(a)
        inputs.add(b)
    assert "Steam" in results, "Steam should be a reaction result"
    assert "Steam" in inputs, "Steam should be used as input in chains"
