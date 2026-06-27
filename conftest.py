import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "generated"))

import grpc
import pytest
import time

from additional.client import GRPCBinClient
from generated import grpcbin_pb2_grpc


@pytest.fixture(scope="session")
def stub():
    channel = grpc.secure_channel(
        "grpcb.in:9001",
        grpc.ssl_channel_credentials()
    )
    return grpcbin_pb2_grpc.GRPCBinStub(channel)


@pytest.fixture(scope="session")
def client(stub):
    return GRPCBinClient(stub)


def pytest_configure(config):
    config.addinivalue_line("markers", "slow_response(seconds): allow longer response time for streaming tests")


@pytest.fixture(autouse=True)
def response_time(request):
    marker = request.node.get_closest_marker("slow_response")
    e_t = marker.args[0] if marker else 2
    start = time.time()
    yield
    elapsed = time.time() - start
    assert elapsed < e_t, f"Response time {elapsed:.2f}s exceeded {e_t}s"
