
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from qiskit import QuantumCircuit

from modules.quantum_engine import (
    run_circuit,
    build_bell_circuit,
    build_gate_demo,
    build_user_circuit,
)

app = FastAPI(
    title="Quantum Lab API",
    description="API de simulação de computação quântica com Qiskit Aer",
    version="1.0.0",
)


class GateRequest(BaseModel):
    gate: str
    qubits: int = Field(default=1, ge=1, le=5)
    shots: int = Field(default=1024, ge=1, le=5000)


class BellRequest(BaseModel):
    shots: int = Field(default=1024, ge=1, le=5000)


class Operation(BaseModel):
    gate: str
    qubits: list[int]


class CircuitRequest(BaseModel):
    num_qubits: int = Field(ge=1, le=5)
    operations: list[Operation]
    shots: int = Field(default=1024, ge=1, le=5000)


@app.get("/")
def home():
    return {
        "name": "Quantum Lab",
        "status": "online",
        "engine": "Qiskit Aer",
        "version": "1.0.0",
    }


@app.get("/api/health")
def health():
    return {"status": "healthy"}


@app.post("/api/simulate/bell")
def simulate_bell(data: BellRequest):
    try:
        circuit = build_bell_circuit()
        return run_circuit(circuit, shots=data.shots)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/simulate/gate")
def simulate_gate(data: GateRequest):
    try:
        circuit = build_gate_demo(
            data.gate,
            qubits=data.qubits
        )
        return run_circuit(circuit, shots=data.shots)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/simulate/circuit")
def simulate_custom_circuit(data: CircuitRequest):
    try:
        operations = [
            operation.model_dump()
            for operation in data.operations
        ]

        circuit = build_user_circuit(
            data.num_qubits,
            operations
        )

        return run_circuit(circuit, shots=data.shots)

    except (ValueError, KeyError, IndexError) as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
