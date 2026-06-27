# gRPC Test Framework — GRPCBin

Python/pytest automation framework for testing [grpcb.in](https://grpcb.in) public gRPC service.

## Stack

- Python 3.11
- pytest 9.0.3
- grpcio 1.81.0
- protobuf 6.33.6

## Coverage

### Functional tests (`test_gRPC.py`)

| Class | Methods | What's covered |
|---|---|---|
| `TestIndex` | `Index` | Response structure, non-empty fields |
| `TestEmpty` | `Empty` | Smoke test, empty message response |
| `TestDummyUnary` | `DummyUnary` | All 16 proto fields, boundary values, repeated fields, nested objects, combinations |
| `TestSpecificError` | `SpecificError` | All standard gRPC status codes, reason field, boundary cases (code=0, code=999, empty reason) |
| `TestRandomError` | `RandomError` | Always returns error (10 iterations), valid gRPC status code |
| `TestHeadersUnary` | `HeadersUnary` | Default headers, custom headers, special chars, empty value, invalid key |
| `TestNoResponseUnary` | `NoResponseUnary` | Always returns INTERNAL (known server bug) |
| `TestDummyServerStream` | `DummyServerStream` | 10 messages, echo, status code, cancel, empty message, concurrent streams, sequential after cancel |
| `TestDummyClientStream` | `DummyClientStream` | Known server bug documented: 1 message, multiple messages, 0 messages |
| `TestDummyBidirectionalStream` | `DummyBidirectionalStreamStream` | Echo 1:1, order, empty stream, single message, 20 messages, multiple fields, sequential streams |

### Contract tests (`test_proto_contract.py`)

Validates proto contract defined by service developers:

- All scalar field types — wrong type raises `TypeError`
- Numeric boundary values — overflow/underflow raises `ValueError`
- Repeated fields — non-iterable container, wrong element type, element overflow/underflow
- Undocumented behavior — enum accepts any int, float accepts NaN/Infinity/large values, string as iterable
- All message types — `DummyMessage`, `DummyMessage.Sub`, `SpecificErrorRequest`, `EmptyMessage`, `HeadersMessage`
- Streaming methods — invalid input behavior (`None`, wrong type, non-iterator)

**Total: 179 tests**

## Project Structure

```
grpc_practice/
├── additional/
│   ├── client.py          # GRPCBinClient wrapper
│   └── helpers.py         # DataHelper assertions
├── generated/
│   ├── grpcbin_pb2.py     # Generated protobuf classes
│   └── grpcbin_pb2_grpc.py # Generated gRPC stubs
├── proto/
│   └── grpcbin.proto      # Proto definition
├── tests/
│   ├── test_gRPC.py       # Functional tests
│   └── test_proto_contract.py # Contract tests
├── conftest.py            # Fixtures (stub, client, response_time)
└── requirements.txt
```

## Setup

```bash
# Create virtual environment
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac

# Install dependencies
pip install -r requirements.txt

# Regenerate stubs (if needed)
python -m grpc_tools.protoc \
  -I proto \
  --python_out=generated \
  --grpc_python_out=generated \
  proto/grpcbin.proto
```

## Run Tests

```bash
# All tests
pytest tests/

# Functional tests only
pytest tests/test_gRPC.py

# Contract tests only
pytest tests/test_proto_contract.py

# Specific class
pytest tests/test_gRPC.py::TestDummyUnary

# Verbose
pytest tests/ -v
```

## Target Service

**grpcb.in** — public gRPC server for testing.

- `grpc://grpcb.in:9000` — without TLS
- `grpcs://grpcb.in:9001` — with TLS (used in this project)

Server reflection enabled — no manual proto import required for tools like Postman.

## Architecture

```
conftest.py
└── stub (session scope) — single gRPC channel for all tests
└── client (session scope) — GRPCBinClient wrapping stub
└── response_time (autouse) — response time assertion per test (default 2s, configurable via @pytest.mark.slow_response)

additional/client.py
└── GRPCBinClient — encapsulates all stub calls

additional/helpers.py
└── DataHelper — shared assertions (trailer metadata, default field values)
```

## Known Issues

`DummyClientStream` always returns `INTERNAL` error regardless of input — server-side marshaling bug. Tests document this behavior as a regression guard.