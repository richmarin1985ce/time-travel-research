"""Versioned SQLite checkpoint store. Stores data; never actuates hardware."""
from dataclasses import dataclass, asdict
from datetime import datetime, timezone
from hashlib import sha256
import json
from math import isfinite
import sqlite3
from .coordinates import Geodetic, vector, quaternion_normalized

SCHEMA = 1

def canonical(obj):
    return json.dumps(obj,sort_keys=True,separators=(",",":"),allow_nan=False)

def normalized_utc(value: str):
    t=datetime.fromisoformat(value.replace("Z","+00:00"))
    if t.tzinfo is None or t.utcoffset() is None:
        raise ValueError("UTC timestamp requires explicit offset")
    return t.astimezone(timezone.utc).isoformat().replace("+00:00","Z")

@dataclass(frozen=True)
class Checkpoint:
    id: str
    observed_utc: str
    logical_s: float
    position: Geodetic
    velocity_ecef_mps: tuple
    orientation_wxyz: tuple
    position_sigma_m: float
    source: str = "synthetic"
    frame: str = "WGS84_ECEF"
    schema: int = SCHEMA

    def __post_init__(self):
        if not self.id.strip() or len(self.id)>128: raise ValueError("invalid checkpoint id")
        if not isinstance(self.position, Geodetic): raise ValueError("invalid position")
        if self.frame!="WGS84_ECEF" or self.schema!=SCHEMA: raise ValueError("unsupported schema/frame")
        if self.source not in ("synthetic","ordinary_sensor"): raise ValueError("unknown provenance")
        if not isfinite(self.logical_s) or self.logical_s<0: raise ValueError("invalid logical time")
        if not isfinite(self.position_sigma_m) or self.position_sigma_m<0: raise ValueError("invalid uncertainty")
        object.__setattr__(self,"observed_utc",normalized_utc(self.observed_utc))
        object.__setattr__(self,"velocity_ecef_mps",vector(self.velocity_ecef_mps))
        object.__setattr__(self,"orientation_wxyz",quaternion_normalized(self.orientation_wxyz))

    def encode(self): return canonical(asdict(self))
    @classmethod
    def decode(cls, encoded):
        data=json.loads(encoded)
        data["position"]=Geodetic(**data["position"])
        return cls(**data)

class Store:
    def __init__(self, path):
        self.db=sqlite3.connect(path)
        self.db.execute("PRAGMA foreign_keys=ON")
        version=self.db.execute("PRAGMA user_version").fetchone()[0]
        if version not in (0,SCHEMA):
            self.db.close()
            raise ValueError("unknown database schema version")
        with self.db:
            self.db.execute("CREATE TABLE IF NOT EXISTS checkpoints (id TEXT PRIMARY KEY, payload TEXT NOT NULL, digest TEXT NOT NULL)")
            self.db.execute("CREATE TABLE IF NOT EXISTS events (seq INTEGER PRIMARY KEY, kind TEXT NOT NULL, payload TEXT NOT NULL)")
            self.db.execute("PRAGMA user_version=1")
    def close(self): self.db.close()
    def __enter__(self): return self
    def __exit__(self, *exc): self.close()
    def add(self, cp):
        payload=cp.encode()
        with self.db:
            self.db.execute("INSERT INTO checkpoints VALUES (?,?,?)",(cp.id,payload,sha256(payload.encode()).hexdigest()))
    def get(self, id):
        row=self.db.execute("SELECT payload,digest FROM checkpoints WHERE id=?",(id,)).fetchone()
        if row is None: raise KeyError(id)
        payload,digest=row
        if sha256(payload.encode()).hexdigest()!=digest: raise ValueError("checkpoint digest mismatch")
        cp=Checkpoint.decode(payload)
        if cp.id!=id: raise ValueError("checkpoint identity mismatch")
        return cp
    def log(self, kind, payload):
        with self.db:
            self.db.execute("INSERT INTO events(kind,payload) VALUES (?,?)",(kind,canonical(payload)))
    def events(self):
        return [(seq,kind,json.loads(payload)) for seq,kind,payload in self.db.execute("SELECT seq,kind,payload FROM events ORDER BY seq")]
