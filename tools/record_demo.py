#!/usr/bin/env python3
"""Record real offline commands as a 32-second terminal demo and local player."""

import json
from pathlib import Path
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[1]


def main():
    events = []
    started = time.monotonic()
    output = Path("out") / f"demo-{int(time.time())}"

    def wait_until(seconds):
        time.sleep(max(0, seconds - (time.monotonic() - started)))

    def emit(text):
        events.append([round(time.monotonic() - started, 3), "o", text.replace("\n", "\r\n")])

    def command(args, display):
        emit("$ " + display + "\n")
        result = subprocess.run([sys.executable] + args, cwd=ROOT, capture_output=True, text=True, timeout=25)
        emit(result.stdout + result.stderr)
        if result.returncode:
            raise RuntimeError("The offline demo command failed.")

    emit("STABLECOIN SNAPSHOT AUDIT\nSynthetic offline demonstration / no API key or network\n\n")
    wait_until(2)
    command(["run.py", "--mode", "fixture", "--output", str(output)], f"python run.py --mode fixture --output {output}")
    wait_until(9)
    emit("\nOne run -> brief / editable slides / article draft / figures / data\n\n")
    command(["tools/verify_artifacts.py", str(output)], f"python tools/verify_artifacts.py {output}")
    wait_until(17)
    emit("\nSelected synthetic observations from snapshot.json:\n")
    snapshot = json.loads((ROOT / output / "snapshot.json").read_text())
    emit("Asset    USD/token     Signed deviation (bp)     Source time (UTC)\n")
    for row in snapshot["records"]:
        emit(f"{row['symbol']:<9}{row['price_usd']:<14}{row['peg_deviation_bps']:<26}{row['quote_observed_at_utc']}\n")
    wait_until(24)
    emit(f"\nOpen {output}/report.html\nMeeting: presentation.pptx / Writing: article.md / Spreadsheet: snapshot.csv\nSources, dates and data issues stay attached. Analyst interpretation requires review.\n")
    wait_until(32)
    emit("\nEnd of synthetic demonstration.\n")
    header = {"version": 2, "width": 120, "height": 30, "timestamp": int(time.time()),
              "title": "Stablecoin Snapshot Audit — real offline fixture commands",
              "env": {"TERM": "xterm-256color"}}
    target = ROOT / "docs" / "demo"
    target.mkdir(parents=True, exist_ok=True)
    (target / "terminal-demo.cast").write_text("\n".join(json.dumps(item) for item in [header] + events) + "\n")
    payload = json.dumps({"duration": events[-1][0], "events": events}).replace("<", "\\u003c")
    html = '''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Stablecoin Snapshot Audit — terminal demo</title><style>
*{box-sizing:border-box}body{margin:0;background:#f2f4f8;color:#14253d;font:16px/1.5 Arial,sans-serif}main{max-width:1250px;margin:40px auto;padding:24px}h1{font-size:30px}p{color:#53627a}.terminal{min-height:470px;padding:26px;border-radius:12px;background:#102035;color:#e5edf8;box-shadow:0 12px 40px #14253d20}pre{margin:0;font:15px/1.55 ui-monospace,SFMono-Regular,Consolas,monospace;white-space:pre-wrap;overflow-wrap:anywhere}.controls{display:flex;align-items:center;gap:15px;margin:22px 0}button{border:0;border-radius:6px;padding:12px 20px;background:#2459d3;color:white;font-size:15px;cursor:pointer}input{flex:1}a{color:#2459d3}.note{font-size:13px}</style></head><body><main><p>OFFLINE / SYNTHETIC / ACTUAL COMMAND EXECUTION</p><h1>One research pack, ready to inspect and reuse</h1><p>A recorded fixture run, artifact verification and inspection of the resulting data. No credentials or live market values.</p><div class="terminal"><pre id="screen" aria-live="off"></pre></div><div class="controls"><button id="play">Play</button><button id="restart">Restart</button><input id="seek" type="range" min="0" max="32" step="0.1" value="0" aria-label="Playback time"><span id="time">0 / 32s</span></div><p class="note">Everything plays locally. <a href="terminal-demo.cast" download>Download the asciinema recording</a> · <a href="../../examples/research-light/report.html">Open the sample report</a></p></main><script>
const recording=PAYLOAD;let position=0,playing=false,previous=performance.now();const screen=document.querySelector('#screen'),seek=document.querySelector('#seek'),play=document.querySelector('#play');seek.max=recording.duration;
function render(){screen.textContent=recording.events.filter(e=>e[0]<=position).map(e=>e[2]).join('');seek.value=position;document.querySelector('#time').textContent=Math.floor(position)+' / '+Math.round(recording.duration)+'s';play.textContent=playing?'Pause':'Play'}
play.onclick=()=>{playing=!playing;if(position>=recording.duration)position=0;previous=performance.now();render()};document.querySelector('#restart').onclick=()=>{position=0;playing=true;previous=performance.now();render()};seek.oninput=()=>{position=Number(seek.value);previous=performance.now();render()};function tick(now){if(playing){position=Math.min(recording.duration,position+(now-previous)/1000);if(position>=recording.duration)playing=false;render()}previous=now;requestAnimationFrame(tick)}render();requestAnimationFrame(tick);
</script></body></html>'''
    (target / "terminal-demo.html").write_text(html.replace("PAYLOAD", payload))
    print(json.dumps({"status": "recorded", "duration_seconds": events[-1][0], "commands": "executed offline", "directory": "docs/demo"}))


if __name__ == "__main__":
    main()
