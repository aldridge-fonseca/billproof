import os
import runpy
from pathlib import Path

from billproof.config import settings


def test_blank_optional_env_values_fall_back(monkeypatch):
    for key in ("NACE_BASE_URL", "DREX_MODEL", "NDI_BASE_URL", "MOCK_MODE"):
        monkeypatch.setenv(key, "")
    settings.cache_clear()
    try:
        resolved = settings()
        assert resolved.nace_base_url == "https://console.nace.ai"
        assert resolved.drex_model == "drex-max-finance"
        assert resolved.ndi_base_url == "https://ndi-api.nace.ai/api/v1"
        assert resolved.mock_mode == "auto"
    finally:
        settings.cache_clear()


def test_only_project_env_is_loaded(tmp_path, monkeypatch):
    project = tmp_path / "project"
    config = project / "src" / "billproof" / "config.py"
    config.parent.mkdir(parents=True)
    source = Path(__file__).resolve().parents[1] / "src" / "billproof" / "config.py"
    config.write_bytes(source.read_bytes())
    (tmp_path / ".env").write_text("FRONTIER_MODEL=parent-model\n")
    (project / ".env").write_text("DREX_MODEL=project-model\nMOCK_MODE=auto\n")
    monkeypatch.setattr(os, "environ", {"MOCK_MODE": "1"})

    resolved = runpy.run_path(str(config))["settings"]()

    assert resolved.frontier_model == ""
    assert resolved.drex_model == "project-model"
    assert resolved.mock_mode == "1"
