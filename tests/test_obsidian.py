import re
import zipfile

from autotrader import network_all, obsidian


def _data(tmp_path):
    net = {"nodes": [
        {"id": "fwd1", "kind": "blend", "family": "blend", "sharpe": 1.5, "dd": -0.1, "passed": True, "stage": "forward_test"},
        {"id": "par", "kind": "mr", "family": "ibs_reversion", "sharpe": 1.1, "dd": -0.12, "passed": False, "stage": "rejected"},
        {"id": "bad", "kind": "mr", "family": "ibs_reversion", "sharpe": 0.1, "dd": -0.5, "passed": False, "stage": "rejected"}],
        "edges": [{"s": "fwd1", "t": "par", "type": "similar"}]}
    entries = [{"name": "fwd1", "family": "blend", "parent": "par", "sprint": 2,
                "params": {"parts": [{"family": "ibs_reversion"}, {"family": "lead_lag"}]}},
               {"name": "par", "family": "ibs_reversion", "summary": "buy weak closes", "source": "paper"},
               {"name": "bad", "family": "ibs_reversion"}]
    recs = {"fwd1": {"stage": "forward_test", "tests": {"backtest": True, "monte_carlo": True, "black_day": True},
                     "backtest": {"sharpe": 1.5, "cagr": 0.12}, "forward": {"start": "2026-12-09", "live": {"days": 0}},
                     "monte_carlo": {"simulations": 1000, "profitable_pct": 1.0}, "black_day": {"passed": True}}}
    rows = network_all.collect(net, entries, state_dir=tmp_path, recs=recs, keep=True)
    return {"rows": rows, "entries": {e["name"]: e for e in entries}, "recs": recs, "net": net,
            "pipeline": {"updated": "x", "multiple_testing": {"trials": 3}},
            "sprints": [{"id": 2, "categories": ["mean_reversion"], "new_category": {"category": "correlation_regime"}}],
            "categories": {}, "new_categories": {}}


def test_vault_links_resolve_and_my_notes_survive(tmp_path):
    data = _data(tmp_path)
    vault = tmp_path / "vault"
    (vault / "My notes").mkdir(parents=True)
    (vault / "My notes" / "mine.md").write_text("keep me")
    (vault / "Strategies").mkdir()
    (vault / "Strategies" / "stale.md").write_text("old")
    out = obsidian.build(data=data, vault=vault, zip_path=tmp_path / "b.zip")
    assert (vault / "My notes" / "mine.md").read_text() == "keep me"
    assert not (vault / "Strategies" / "stale.md").exists()
    notes = {p.stem for p in vault.rglob("*.md")}
    for p in vault.rglob("*.md"):
        for target in re.findall(r"\[\[([^\]|\\]+)", p.read_text()):
            assert target in notes, (p.name, target)
    fwd = next(vault.rglob("fwd1.md")).read_text()
    assert "[[par]]" in fwd and "[[ibs_reversion (rule)|ibs_reversion]]" in fwd and "[[Sprint 2]]" in fwd
    assert "Forward test" in fwd and "stage/forward_test" in fwd
    assert "bad" in next(vault.rglob("ibs_reversion - all.md")).read_text()       # long tail listed, unlinked
    assert "[[blend (rule)\\|blend]]" in (vault / "Home.md").read_text()     # escaped inside tables
    assert out["strategies_tested"] == 3
    names = zipfile.ZipFile(tmp_path / "b.zip").namelist()
    assert "Auto Trader Brain/Home.md" in names and not any("mine.md" in n for n in names)
