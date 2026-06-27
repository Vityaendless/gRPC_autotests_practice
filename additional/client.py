from generated import  grpcbin_pb2
from additional.helpers import DataHelper


class GRPCBinClient:
    def __init__(self, stub):
        self.stub = stub
        self.data = DataHelper()

    def index(self):
        return self.stub.Index.with_call(grpcbin_pb2.EmptyMessage())

    def empty(self):
        return self.stub.Empty.with_call(grpcbin_pb2.EmptyMessage())

    def dummy_unary(self, **kwargs):
        return self.stub.DummyUnary.with_call(grpcbin_pb2.DummyMessage(**kwargs))

    def specific_error(self, code, reason):
        return self.stub.SpecificError.with_call(grpcbin_pb2.SpecificErrorRequest(code=code, reason=reason))

    def random_error(self):
        return self.stub.RandomError.with_call(grpcbin_pb2.EmptyMessage())

    def headers_unary(self, metadata=None):
        return self.stub.HeadersUnary.with_call(grpcbin_pb2.EmptyMessage(), metadata=metadata)

    def no_response_unary(self):
        return self.stub.NoResponseUnary.with_call(grpcbin_pb2.EmptyMessage())

    def dummy_server_stream(self, message):
        return self.stub.DummyServerStream(message)

    def dummy_client_stream(self, message_iterator):
        return self.stub.DummyClientStream(message_iterator)

    def dummy_bidirectional_stream(self, message_iterator):
        return self.stub.DummyBidirectionalStreamStream(message_iterator)
