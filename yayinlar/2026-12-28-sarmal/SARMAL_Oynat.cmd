@echo off
setlocal
pushd "%~dp0"
python -X utf8 -u "08_Kod\oynat_mcp.py"
if errorlevel 1 (
  echo SolidCraft MCP GUI 127.0.0.1:27878 baglantisini kontrol edin.
  pause
)
popd
endlocal
