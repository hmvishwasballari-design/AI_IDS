import csv
from typing import List, Dict


def simulate_packet_stream(sample_path: str, sample_size: int = 5) -> List[Dict]:
    rows = []
    try:
        with open(sample_path, "r", newline="") as csvfile:
            reader = csv.DictReader(csvfile)
            for i, row in enumerate(reader):
                if i >= sample_size:
                    break
                rows.append({
                    "duration": float(row.get("duration", 0)),
                    "total_fwd_pkts": int(row.get("total_fwd_pkts", 0)),
                    "total_bwd_pkts": int(row.get("total_bwd_pkts", 0)),
                    "fwd_pkt_len_mean": float(row.get("fwd_pkt_len_mean", 0)),
                    "bwd_pkt_len_mean": float(row.get("bwd_pkt_len_mean", 0)),
                    "flow_bytes_s": float(row.get("flow_bytes_s", 0)),
                    "mean_flow_pkt_len": float(row.get("mean_flow_pkt_len", 0)),
                    "protocol": row.get("protocol", "TCP"),
                })
        return rows
    except FileNotFoundError:
        return []
    except Exception:
        return []
