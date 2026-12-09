"""Architecture diagram definitions.

Writes docs/diagrams/sketch-*.svg. Edit the specs here, never the SVGs.
Output is deterministic (seeded jitter).
"""

from pathlib import Path

from sketch import write_all

OUT = Path(__file__).resolve().parent

DIAGRAMS = {
    "sketch-architecture": {
        "title": "Simulated data-center hall: loopback protocols to one API",
        "subtitle": "SIMULATED_DATACENTER_NOT_A_CUSTOMER_SITE. Devices are simulators on "
        "127.0.0.1. No real equipment is contacted.",
        "rows": [
            {
                "label": "Simulated devices",
                "color": "gray",
                "boxes": [
                    ("rf", "Redfish server", "loopback HTTP", "white"),
                    ("mb", "Modbus PDU", "loopback TCP", "white"),
                    ("cool", "Cooling + sensor", "fault injection", "white"),
                ],
            },
            {
                "groups": [
                    {
                        "label": "Collection",
                        "color": "blue",
                        "frac": 2,
                        "cols": 1,
                        "boxes": [
                            ("ad", "Protocol adapters", "timeout · reconnect", "blue"),
                        ],
                    },
                    {
                        "label": "Side components (built and tested in CI)",
                        "color": "purple",
                        "frac": 2,
                        "cols": 2,
                        "boxes": [
                            ("go", "Go collector", "go test passed", "white"),
                            ("cpp", "C++ agent", "SYN-SENS-CPP-0001\nhardware not contacted",
                             "white"),
                        ],
                    },
                ]
            },
            {
                "label": "Control plane (measured)",
                "color": "green",
                "chain": True,
                "boxes": [
                    ("norm", "Normalized readings", "340 stored · 0 errors", "green"),
                    ("store", "In-memory history", None, "yellow"),
                    ("alert", "Alerts", "one per sensor fault", "orange"),
                    ("api", "API + audit", "observer commands rejected", "purple"),
                ],
            },
            {
                "label": "Production counterparts (not started here)",
                "color": "gray",
                "fill": "white",
                "dash": "6 5",
                "boxes": [
                    ("pg", "PostgreSQL", None),
                    ("prom", "Prometheus", None),
                    ("graf", "Grafana", None),
                    ("bac", "BACnet · SNMP", None),
                ],
            },
        ],
        "edges": [
            ("rf", "ad", None),
            ("mb", "ad", None),
            ("cool", "ad", None),
            ("ad", "norm", None),
        ],
        "notes": [
            "One in-process pass over 100 devices: per-device p95 10.1 µs, error rate 0.0. "
            "Deployment decision NO-GO.",
        ],
    },
}

if __name__ == "__main__":
    write_all(DIAGRAMS, OUT)
