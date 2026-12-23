import sys
import json
import ipaddress
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from app.singbox_engine import ProxyNetEngine, ANTI_LOOP_PROCESSES, CONFLICTING_VPNS, APP_VERSION


def main():
    assert APP_VERSION == "1.2.5"
    assert "ProxyNet.exe" in ANTI_LOOP_PROCESSES
    assert "proxybridge.exe" in CONFLICTING_VPNS

    eng = ProxyNetEngine()
    assert eng.settings["auto_reconnect"] is True
    assert eng.settings["traffic_watchdog"] is True
    assert "chrome.exe" not in eng.settings["bypass_apps"]
    assert callable(getattr(eng, "check_end_to_end_traffic", None))

    cfg_tun = eng.build_singbox_config(use_tun=True, tun_stack="gvisor", strict_route=True)
    assert "inbounds" in cfg_tun and len(cfg_tun["inbounds"]) >= 2
    tun_in = cfg_tun["inbounds"][0]
    assert tun_in["stack"] == "gvisor"
    assert tun_in["strict_route"] is True
    assert tun_in["sniff"] is True
    assert tun_in["sniff_override_destination"] is True
    assert cfg_tun["log"]["level"] == "info"
    assert "disable_color" not in cfg_tun["log"]
    assert "outbounds" in cfg_tun and any(o.get("tag") == "proxy" for o in cfg_tun["outbounds"])
    assert "route" in cfg_tun and cfg_tun["route"].get("final") == "proxy"

    # Poisoned DNS IPs (10.10.34.34-36) must route to proxy BEFORE ip_is_private -> direct
    rules = cfg_tun["route"]["rules"]
    poison_idx = next(i for i, r in enumerate(rules) if "10.10.34.35/32" in r.get("ip_cidr", []))
    priv_idx = next(i for i, r in enumerate(rules) if r.get("ip_is_private") is True)
    assert poison_idx < priv_idx
    assert rules[poison_idx]["outbound"] == "proxy"

    proc_rules = [r for r in rules if "process_name" in r]
    assert len(proc_rules) == 1
    assert proc_rules[0].get("inbound") == ["tun-in"]

    cfg_sys = eng.build_singbox_config(use_tun=False)
    assert len(cfg_sys["inbounds"]) == 1
    assert not any("process_name" in r for r in cfg_sys["route"]["rules"])

    # Verify Kill Switch CIDR calculation excludes LAN, loopback, and custom public proxy IP
    eng.settings["proxy_host"] = "1.2.3.4"
    ks_cidrs = [ipaddress.ip_network(c) for c in eng._compute_kill_switch_block_cidrs()]
    assert ks_cidrs, "Kill switch block CIDRs must not be empty"
    for allowed_ip in ("127.0.0.1", "192.168.1.102", "172.19.0.1", "10.0.0.5", "1.2.3.4"):
        ip_obj = ipaddress.ip_address(allowed_ip)
        assert not any(ip_obj in net for net in ks_cidrs), f"{allowed_ip} must NOT be blocked"
    assert any(ipaddress.ip_address("8.8.8.8") in net for net in ks_cidrs)

    # Verify legacy v1.3.0 / pre-schema-2 settings migration strips unknown keys and default chrome.exe
    with tempfile.TemporaryDirectory() as td:
        p = Path(td) / "settings.json"
        p.write_text(json.dumps({
            "proxy_port": 8080,
            "active_provider": "warp",
            "tor_protocol": "snowflake",
            "bypass_apps": ["chrome.exe", "IDMan.exe"]
        }), encoding="utf-8")
        eng.config_path = p
        loaded = eng._load_settings()
        assert "active_provider" not in loaded
        assert "tor_protocol" not in loaded
        assert loaded["proxy_port"] == 8080
        assert loaded["config_schema"] == 2
        assert "chrome.exe" not in loaded["bypass_apps"]
        assert "IDMan.exe" in loaded["bypass_apps"]

    # Validate generated configs with real sing-box binary when present (e.g. in CI)
    sb_bin = ROOT / "assets" / "core" / "sing-box.exe"
    if sb_bin.exists():
        with tempfile.TemporaryDirectory() as td:
            for name, cfg in [
                ("tun_gvisor_strict", eng.build_singbox_config(True, "gvisor", 10808, True, True, "ProxyNetTUN")),
                ("tun_mixed_strict", eng.build_singbox_config(True, "mixed", 10808, True, True, "ProxyNetTUN2")),
                ("tun_safe", eng.build_singbox_config(True, "gvisor", 10808, False, False, "ProxyNetTUN3")),
                ("sys_proxy", eng.build_singbox_config(False, "gvisor", 10808, True, False, "ProxyNetTUN")),
            ]:
                cfg_file = Path(td) / f"{name}.json"
                cfg_file.write_text(json.dumps(cfg, indent=2), encoding="utf-8")
                res = subprocess.run([str(sb_bin), "check", "-c", str(cfg_file)], capture_output=True, text=True)
                assert res.returncode == 0, f"sing-box check failed for {name}: {res.stderr or res.stdout}"

    print("Smoke test passed successfully for ProxyNet v1.2.5!")


if __name__ == "__main__":
    main()
