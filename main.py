"""Write one exact call for the Binance BTC/USDT daily close on 7 December 2026.
The call pairs Monday short covering with overhead supply that caps the rebound.
"""

import os
from pathlib import Path


LINE = "$44,180. Weekend capitulation leaves shorts covering into Monday's spot bid, but overhead breakdown supply caps the rebound into the close."

if not LINE.strip():
    raise ValueError("The entry line must not be empty or whitespace-only.")
if len(LINE) > 240:
    raise ValueError("The entry line must be at most 240 characters.")

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_bytes(LINE.encode("utf-8"))
