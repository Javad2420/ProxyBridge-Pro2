import sys
import json
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from app.singbox_engine import ProxyNetEngine, ANTI_LOOP_PROCESSES, APP_VERSION


def main():
    assert APP_VERSION == "1.2.4"
    assert "ProxyNet.exe" in ANTI_LOOP_PROCESSES

    eng = ProxyNetEngine()
    assert eng.settings["auto_reconnect"] is True
    assert eng.settings["traffic_watchdog"] is True
    assert "chrome.exe" not in eng.settings["bypass_apps"]
    assert callable(getattr(eng, "check_end_to_end_traffic", None))

    cfg_tun = eng.build_singbox_config(use_tun=True, tun_stack="gvisor")
    assert "inbounds" in cfg_tun and len(cfg_tun["inbounds"]) >= 2
    assert cfg_tun["inbounds"][0]["stack"] == "gvisor"
    assert cfg_tun["log"]["level"] == "info"
    assert cfg_tun["log"].get("disable_color") is True
    assert "outbounds" in cfg_tun and any(o.get("tag") == "proxy" for o in cfg_tun["outbounds"])
    assert "route" in cfg_tun and cfg_tun["route"].get("final") == "proxy"

    proc_rules = [r for r in cfg_tun["route"]["rules"] if "process_name" in r]
    assert len(proc_rules) == 1
    assert proc_rules[0].get("inbound") == ["tun-in"]

    cfg_sys = eng.build_singbox_config(use_tun=False)
    assert len(cfg_sys["inbounds"]) == 1
    assert not any("process_name" in r for r in cfg_sys["route"]["rules"])

    # Verify leftover v1.3.0 keys in settings.json are ignored safely
    with tempfile.TemporaryDirectory() as td:
        p = Path(td) / "settings.json"
        p.write_text(json.dumps({
            "proxy_port": 8080,
            "active_provider": "warp",
            "tor_protocol": "snowflake"
        }), encoding="utf-8")
        eng.config_path = p
        loaded = eng._load_settings()
        assert "active_provider" not in loaded
        assert "tor_protocol" not in loaded
        assert loaded["proxy_port"] == 8080

    print("Smoke test passed successfully for ProxyNet v1.2.4!")


if __name__ == "__main__":
    main()
