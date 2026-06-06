#!/bin/bash

TARGET="20:29"

while true; do
    NOW=$(date +%H:%M)
    if [ "$NOW" = "$TARGET" ]; then
        break
    fi
    sleep 30
done

cd /home/fraud/PUMP || exit 1
/home/fraud/PUMP/venv/bin/python /home/fraud/PUMP/visual/control_pump.py
