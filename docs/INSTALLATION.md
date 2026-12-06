# Development Setup

Exact setup depends on Raspberry Pi OS, ROS 2 distribution, MCU board and sensor/driver models. Confirm OS compatibility before installing ROS 2.

## API scaffold
```bash
cd ai-server
python -m venv .venv
# Linux/macOS: source .venv/bin/activate
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
pip install -e ".[dev]"
uvicorn campus_api.main:app --host 127.0.0.1 --port 8000 --reload
```
Health endpoint: http://127.0.0.1:8000/health. This is a local scaffold; it does not connect to Ollama or control the robot.

## ESP32
The PlatformIO project is diagnostic-only with no motor outputs enabled. Confirm actual board and pin mapping before build/flash. Do not connect motor power during initial validation.
