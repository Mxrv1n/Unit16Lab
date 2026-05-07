from pathlib import Path
import csv
from datetime import datetime

path = Path("OHUR.csv")
lines = path.read_text(encoding="utf-8").splitlines()

print (lines)