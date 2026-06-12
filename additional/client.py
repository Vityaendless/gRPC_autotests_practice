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
