@echo off
echo Satter upp virtuell miljo (venv)...
python -m venv venv

echo.
echo Aktiverar virtuell miljo och installerar paket...
call venv\Scripts\activate.bat

echo.
echo Uppgraderar pip...
python -m pip install --upgrade pip

echo.
echo Installerar beroenden fran requirements.txt...
pip install -r requirements.txt

echo.
echo Installation klar! 
echo.
echo Du kan nu starta ditt script genom att kora:
echo venv\Scripts\python.exe AutoCam.py
echo.
pause