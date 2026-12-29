import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

from invoice_utils import total

result = total([{"price": 10, "qty": 3}], 0.1)
if result != 33.0:
    sys.exit(f"invoice total mismatch: got {result}, expected 33.0")
print("totals OK")
