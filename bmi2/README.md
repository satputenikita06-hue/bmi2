# BMI Calculator (Kivy Android)

This project contains a complete BMI Calculator app with:

- Input screen: Name, Height (cm), Weight (kg)
- Result screen: BMI value + category + color
- History screen: Scrollable saved records
- Graph screen: BMI trend line chart using matplotlib
- Local JSON storage (`bmi_data.json`)

## Project Structure

- `main.py`
- `ui.kv`
- `storage.py`
- `utils.py`
- `bmi_data.json`
- `buildozer.spec`
- `requirements.txt`
- `run_smoke_tests.py`
- `setup_windows.ps1`
- `setup_wsl.sh`
- `build_apk_wsl.sh`

## 1) Windows Setup (automated)

Run in PowerShell from this folder:

```powershell
Set-ExecutionPolicy -Scope Process Bypass
.\setup_windows.ps1
```

This does:

- Ensures Python 3.12 is installed
- Creates `.venv`
- Installs `kivy`, `matplotlib`, `cython`, `buildozer`
- Installs Java 17
- Attempts WSL Ubuntu install if running as Administrator

## 2) Run the App Locally

```powershell
.\.venv\Scripts\python main.py
```

## 3) Run Smoke Tests

```powershell
.\.venv\Scripts\python run_smoke_tests.py
```

## 4) Build APK (WSL Ubuntu)

Buildozer Android builds must run in Linux (WSL). In Ubuntu:

```bash
cd /mnt/c/Projects/bmi2
bash setup_wsl.sh
bash build_apk_wsl.sh
```

Equivalent direct build command:

```bash
buildozer -v android debug
```

## 5) APK Output Location

After successful build, APK is in:

- Windows path: `C:\Projects\bmi2\bin\*.apk`
- WSL path: `/mnt/c/Projects/bmi2/bin/*.apk`

Typical filename pattern:

- `bmiapp-1.0.0-arm64-v8a_armeabi-v7a-debug.apk`

## Notes

- Validation rules:
  - Height: 50-250 cm
  - Weight: 20-300 kg
  - No empty fields
- Data file format:
  - Name, height, weight, BMI, category, date
- Graph auto-refreshes after each new calculation.
