#!/usr/bin/env python3
"""Log heater/power/link state once a second to catch power dropouts while heating.

Runs on the Pi (plain python3, no extra packages). Writes to
~/printer_data/logs/power-watch.log, which Mainsail shows under Logs.
Lines starting with "!!" are events worth looking at.
"""
import json, os, subprocess, time, urllib.request
from datetime import datetime

API = "http://localhost:7125"
LOG = os.path.expanduser("~/printer_data/logs/power-watch.log")
OBJS = ("webhooks=state,state_message&extruder=temperature,target,power"
        "&heater_bed=temperature,target,power&temperature_sensor%20mcu=temperature"
        "&temperature_sensor%20raspberry_pi=temperature&mcu=last_stats")

def query():
    with urllib.request.urlopen(f"{API}/printer/objects/query?{OBJS}", timeout=3) as r:
        return json.load(r)["result"]["status"]

def throttled():
    try:
        return subprocess.run(["vcgencmd", "get_throttled"], capture_output=True, text=True, timeout=3).stdout.strip()
    except Exception as e:
        return f"vcgencmd error {e}"

def dmesg_lines():
    try:
        out = subprocess.run(["dmesg"], capture_output=True, text=True, timeout=3).stdout.splitlines()
    except Exception:
        return []
    return [l for l in out if any(k in l for k in ("usb 1-", "cdc_acm", "ttyACM", "over-current", "voltage", "Under-voltage"))]

MAX_BYTES = 10 * 1024 * 1024  # rotate at 10 MB, keep one old file (.1)

def main():
    f = open(LOG, "a", buffering=1)
    def w(m):
        nonlocal f
        if f.tell() > MAX_BYTES:
            f.close()
            os.replace(LOG, LOG + ".1")
            f = open(LOG, "a", buffering=1)
        f.write(f"{datetime.now():%Y-%m-%d %H:%M:%S} {m}\n")
    w("== power-watch started ==")
    seen_dmesg = set(dmesg_lines())
    last_state = last_thr = None
    last_retx = None
    last_ok = True
    while True:
        thr = throttled()
        if thr != last_thr:
            w(f"!! pi {thr}" if last_thr is not None else f"pi {thr}")
            last_thr = thr
        for l in dmesg_lines():
            if l not in seen_dmesg:
                seen_dmesg.add(l)
                w(f"!! kernel: {l}")
        try:
            s = query()
            if not last_ok:
                w("!! moonraker/klippy reachable again")
            last_ok = True
        except Exception as e:
            if last_ok:
                w(f"!! query failed: {e}")
            last_ok = False
            time.sleep(1)
            continue
        wh = s.get("webhooks", {})
        st = wh.get("state")
        if st != last_state:
            w(f"!! klippy state {last_state} -> {st}: {wh.get('state_message', '').splitlines()[0] if wh.get('state_message') else ''}")
            last_state = st
        e, b = s.get("extruder", {}), s.get("heater_bed", {})
        ls = s.get("mcu", {}).get("last_stats", {}) or {}
        retx = ls.get("bytes_retransmit")
        if last_retx is not None and retx is not None and retx > last_retx:
            w(f"!! mcu retransmit {last_retx} -> {retx} (invalid={ls.get('bytes_invalid')})")
        last_retx = retx
        mt = s.get("temperature_sensor mcu", {}).get("temperature")
        pt = s.get("temperature_sensor raspberry_pi", {}).get("temperature")
        if (e.get("target") or b.get("target") or (e.get("power") or 0) > 0 or (b.get("power") or 0) > 0):
            w(f"E {e.get('temperature', 0):6.1f}/{e.get('target', 0):5.1f} pwm {e.get('power', 0):.2f} | "
              f"B {b.get('temperature', 0):6.1f}/{b.get('target', 0):5.1f} pwm {b.get('power', 0):.2f} | "
              f"mcu {mt if mt is None else round(mt, 1)}C pi {pt if pt is None else round(pt, 1)}C | "
              f"srtt {ls.get('srtt')} retx {retx}")
        time.sleep(1)

if __name__ == "__main__":
    main()
