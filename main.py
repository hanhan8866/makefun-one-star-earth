"""Entry program for make.fun: writes the one-line entry to /output/entry.txt.
Deterministic, stdlib only, no network, no clock, no files outside the repo.\n"""
import os

LINE = '★☆☆☆☆ Would not recommend. Weather has no refund policy, gravity is non-negotiable, and the landlord has ignored maintenance requests since the dinosaurs.'

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
