from generated import grpcbin_pb2


class TestIndex:
    def test_index(self, client):
        response, call = client.index()
        client.data.assert_trailer_metadata(call)
        assert isinstance(response.description, str)
        assert response.description != ""
        assert len(response.endpoints) > 0
        for endpoint in response.endpoints:
            assert isinstance(endpoint.path, str)
            assert endpoint.path != ""


class TestEmpty:
    def test_empty(self, client):
        response, call = client.empty()
        client.data.assert_trailer_metadata(call)
        assert response == grpcbin_pb2.EmptyMessage()


class TestDummyUnary:
    def test_default(self, client):
        response, call = client.dummy_unary()
        client.data.assert_trailer_metadata(call)
        client.data.assert_default_fields(response)
