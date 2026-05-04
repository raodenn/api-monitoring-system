@echo off
cd /d %~dp0

echo Running tests via Jest...
call npx jest

echo Processing results...
call python parse_results.py

echo Done!
pause