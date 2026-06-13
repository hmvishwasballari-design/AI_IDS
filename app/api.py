from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
from .model import predict_single, load_model

app = FastAPI(title="AI IDS Service", version="1.0")


class TrafficPayload(BaseModel):
    duration: float
    total_fwd_pkts: int
    total_bwd_pkts: int
    fwd_pkt_len_mean: float
    bwd_pkt_len_mean: float
    flow_bytes_s: float
    mean_flow_pkt_len: float
    protocol: str


class BatchPayload(BaseModel):
    flows: List[TrafficPayload]


@app.on_event("startup")
def startup_event():
    load_model()


@app.get("/health")
def health_check():
    return {"status": "ok", "message": "AI IDS is ready"}


@app.post("/predict")
def predict(payload: TrafficPayload):
    result = predict_single(payload.dict())
    return result


@app.post("/batch_predict")
def batch_predict(payload: BatchPayload):
    results = [predict_single(flow.dict()) for flow in payload.flows]
    return {"count": len(results), "results": results}
