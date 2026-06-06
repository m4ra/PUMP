#!/bin/bash

sleep 10

cd /home/fraud/PUMP || exit 1
/home/fraud/PUMP/venv/bin/python /home/fraud/PUMP/visual/control_pump.py
