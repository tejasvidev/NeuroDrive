from fastapi import FastAPI
from fastapi.responses import JSONResponse, HTMLResponse, FileResponse
from fastapi.staticfiles import StaticFiles
import uvicorn
import os

app = FastAPI()

# Shared global state (updated from test_facemesh_task.py)
driver_state = {
    "ear": 0.0,
    "mar": 0.0,
    "roll": 0.0,
    "pitch": 0.0,
    "drowsy": False,
    "yawning": False,
    "head_drop": False,
    "tilt_left": False,
    "tilt_right": False,
    "safety_score": 100.0,
    "alarm": "OFF",
}

LOG_PATH = "backend/drowsiness/logs.txt"
FRAME_PATH = "backend/static/latest_frame.jpg"

# Serve static files (for latest_frame.jpg)
os.makedirs("backend/static", exist_ok=True)
app.mount("/static", StaticFiles(directory="backend/static"), name="static")


@app.get("/status")
def get_status():
    return JSONResponse(driver_state)


@app.get("/logs")
def get_logs():
    if not os.path.exists(LOG_PATH):
        return {"logs": []}

    with open(LOG_PATH, "r") as f:
        lines = f.readlines()

    return {"logs": [line.strip() for line in lines]}


@app.post("/reset-logs")
def reset_logs():
    open(LOG_PATH, "w").close()
    return {"message": "Logs cleared successfully"}


@app.get("/frame")
def get_frame():
    frame_path = "backend/static/latest_frame.jpg"
    if not os.path.exists(frame_path):
        return JSONResponse({"error": "Frame not ready"}, status_code=404)
    return FileResponse(
        frame_path,
        media_type="image/jpeg",
        headers={"Cache-Control": "no-cache, no-store, must-revalidate"}
    )


@app.get("/dashboard")
def dashboard():
    html = """
    <html>
    <head>
        <title>NeuroDrive Dashboard</title>
        <style>
            body { font-family: Arial, sans-serif; background: #0b0b10; color: #f5f5f5; margin: 0; padding: 0; }
            .container { display: flex; flex-direction: row; padding: 20px; gap: 20px; }
            .panel { background: #15151d; padding: 15px 20px; border-radius: 10px; flex: 1; box-shadow: 0 0 10px rgba(0,0,0,0.5); }
            h2 { margin-top: 0; }
            .value { font-size: 18px; margin: 4px 0; }
            .status-ok { color: #3ddc84; }
            .status-warn { color: #ffb347; }
            .status-bad { color: #ff4b5c; }
            #video { max-width: 100%; border-radius: 8px; border: 2px solid #333; }
            ul { max-height: 300px; overflow-y: auto; padding-left: 18px; }
        </style>
    </head>
    <body>
        <div class="container">
            <div class="panel" style="flex:1.2">
                <h2>Live Camera</h2>
                <img id="video" src="/frame" style="width:100%; border-radius:10px;">
<script>
function refreshFrame() {
    const img = document.getElementById("video");
    img.src = "/frame?cache=" + new Date().getTime();  
}
setInterval(refreshFrame, 200);   // refresh every 200 ms
</script>

            </div>
            <div class="panel" style="flex:1">
                <h2>Driver State</h2>
                <div class="value" id="ear">EAR: --</div>
                <div class="value" id="mar">MAR: --</div>
                <div class="value" id="roll">Roll: --</div>
                <div class="value" id="pitch">Pitch: --</div>
                <div class="value" id="drowsy">Drowsy: --</div>
                <div class="value" id="yawning">Yawning: --</div>
                <div class="value" id="head_drop">Head Drop: --</div>
                <div class="value" id="tilt">Tilt: --</div>
                <div class="value" id="score">Safety Score: --</div>
                <div class="value" id="alarm">Alarm: --</div>
            </div>
            <div class="panel" style="flex:1">
                <h2>Event Logs</h2>
                <ul id="logs"></ul>
            </div>
        </div>

        <script>
            async function fetchStatus() {
                try {
                    const res = await fetch('/status');
                    const data = await res.json();

                    document.getElementById('ear').innerText = 'EAR: ' + data.ear.toFixed(3);
                    document.getElementById('mar').innerText = 'MAR: ' + data.mar.toFixed(3);
                    document.getElementById('roll').innerText = 'Roll: ' + data.roll.toFixed(1);
                    document.getElementById('pitch').innerText = 'Pitch: ' + data.pitch.toFixed(1);

                    document.getElementById('drowsy').innerText = 'Drowsy: ' + (data.drowsy ? 'YES' : 'NO');
                    document.getElementById('yawning').innerText = 'Yawning: ' + (data.yawning ? 'YES' : 'NO');
                    document.getElementById('head_drop').innerText = 'Head Drop: ' + (data.head_drop ? 'YES' : 'NO');
                    document.getElementById('tilt').innerText = 'Tilt: ' + (data.tilt_left ? 'LEFT' : data.tilt_right ? 'RIGHT' : 'NORMAL');

                    const scoreElem = document.getElementById('score');
                    scoreElem.innerText = 'Safety Score: ' + data.safety_score.toFixed(1);
                    if (data.safety_score > 70) {
                        scoreElem.className = 'value status-ok';
                    } else if (data.safety_score > 50) {
                        scoreElem.className = 'value status-warn';
                    } else {
                        scoreElem.className = 'value status-bad';
                    }

                    const alarmElem = document.getElementById('alarm');
                    alarmElem.innerText = 'Alarm: ' + data.alarm;
                    alarmElem.className = 'value ' + (data.alarm === 'ON' ? 'status-bad' : 'status-ok');

                } catch (e) {
                    console.error('Status fetch error', e);
                }
            }

            async function fetchLogs() {
                try {
                    const res = await fetch('/logs');
                    const data = await res.json();
                    const ul = document.getElementById('logs');
                    ul.innerHTML = '';
                    const last = data.logs.slice(-30);  // last 30 entries
                    for (const line of last.reverse()) {
                        const li = document.createElement('li');
                        li.innerText = line;
                        ul.appendChild(li);
                    }
                } catch (e) {
                    console.error('Logs fetch error', e);
                }
            }

            function refreshVideo() {
                const img = document.getElementById('video');
                img.src = '/frame?ts=' + new Date().getTime();  // cache bust
            }

            setInterval(fetchStatus, 500);
            setInterval(fetchLogs, 2000);
            setInterval(refreshVideo, 200);  // ~5 FPS
        </script>
    </body>
    </html>
    """
    return HTMLResponse(html)


if __name__ == "__main__":
    uvicorn.run("backend.main:app", host="0.0.0.0", port=8000, reload=True)
