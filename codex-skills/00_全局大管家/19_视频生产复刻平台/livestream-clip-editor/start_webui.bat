@echo off
setlocal
cd /d "%~dp0"
chcp 65001 >nul
set "PYTHONIOENCODING=utf-8"
set "VENV_PY=%~dp0.venv\Scripts\python.exe"

if not exist "%VENV_PY%" (
    echo [1/3] Creating project virtual environment...
    where py >nul 2>nul
    if not errorlevel 1 (
        py -3 -m venv .venv
    ) else (
        where python >nul 2>nul
        if errorlevel 1 (
            echo ERROR: Python 3.10 or newer was not found. Install Python and enable PATH.
            pause
            exit /b 1
        )
        python -m venv .venv
    )
    if errorlevel 1 (
        echo ERROR: Could not create .venv.
        pause
        exit /b 1
    )
)

"%VENV_PY%" -c "import gradio, faster_whisper, PIL, numpy" >nul 2>nul
if errorlevel 1 (
    echo [2/3] Installing project dependencies. This may take a while on first run...
    "%VENV_PY%" -m pip install -i https://pypi.tuna.tsinghua.edu.cn/simple -r requirements.txt
    if errorlevel 1 (
        echo ERROR: Dependency installation failed. Check the Python version and network connection.
        pause
        exit /b 1
    )
)

where ffmpeg >nul 2>nul
if errorlevel 1 (
    echo ERROR: ffmpeg was not found in PATH. Install FFmpeg, add it to PATH, then restart this script.
    pause
    exit /b 1
)
where ffprobe >nul 2>nul
if errorlevel 1 (
    echo ERROR: ffprobe was not found in PATH. Install FFmpeg, add it to PATH, then restart this script.
    pause
    exit /b 1
)

echo [3/3] Starting the local interface at http://127.0.0.1:7860
"%VENV_PY%" -u app.py
if errorlevel 1 (
    echo ERROR: The interface stopped with an error. Review the messages above.
    pause
)
endlocal
