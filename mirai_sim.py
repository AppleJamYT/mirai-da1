# Classroom SIMULATION of Mirai's infection steps.
# It only prints text. It opens no network connections and touches no files.
import sys

STEPS = {
 "1": ("Scanning for open Telnet ports",
       ["probe 192.0.2.10:23    closed", "probe 192.0.2.27:2323  closed", "probe 192.0.2.44:23    OPEN"]),
 "2": ("Trying factory passwords",
       ["default pair 1 ... denied", "default pair 2 ... denied", "default pair 3 ... login accepted"]),
 "3": ("Report, then load",
       ["report received: 192.0.2.44", "checking processor ... MIPS", "sending MIPS build (pretend)"]),
 "4": ("Settling in and spreading",
       ["original file ... deleted (pretend)", "process name ... k3j9x2qa", "telnet and ssh ... stopped (pretend)", "scanning started (pretend)"]),
 "5": ("Later versions: software flaws",
       ["probing router management service (pretend)", "default password ... not needed", "known flaw found: device exposed"]),
}

step = sys.argv[1] if len(sys.argv) > 1 else ""
if step not in STEPS:
    sys.exit("Usage: python mirai_sim.py 1   (choose 1 to 5)")
title, lines = STEPS[step]
print("=== SIMULATION ONLY | Abhiraj Nair 24BYB1070 ===")
print(f"Step {step}: {title}\n")
for line in lines:
    print("  " + line)
