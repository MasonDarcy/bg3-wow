"""Extract pristine 3.3.5a DBCs from the client MPQs into data/dbc.stock (base for every patch build)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import mpq

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "dbc.stock"
from hostenv import DBC_REFERENCE as REFERENCE   # only used for the list of names (local.json "dbc_reference")
OUT.mkdir(parents=True, exist_ok=True)
names = sorted({p.name for p in REFERENCE.glob("*.dbc")})
chain = mpq.Chain()
missing = []
for n in names:
    data = chain.read("DBFilesClient" + chr(92) + n)
    if data is None:
        missing.append(n)
        continue
    (OUT / n).write_bytes(data)
chain.close()
print(f"extracted {len(names) - len(missing)} dbc, missing {missing}")
