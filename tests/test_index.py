from generated import grpcbin_pb2


def test_index(stub):
    response, call = stub.Index.with_call(grpcbin_pb2.EmptyMessage())
    initial_metadata = dict(call.initial_metadata())
    assert "trailer" in initial_metadata
    assert "Grpc-Status-Details-Bin" in initial_metadata["trailer"]
    assert isinstance(response.description, str)
    assert response.description != ""
    assert len(response.endpoints) > 0
    for endpoint in response.endpoints:
        assert isinstance(endpoint.path, str)
        assert endpoint.path != ""
