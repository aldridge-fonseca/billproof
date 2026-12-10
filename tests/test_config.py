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
