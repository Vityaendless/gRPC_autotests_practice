from generated import  grpcbin_pb2


class DataHelper:
    @staticmethod
    def assert_trailer_metadata(call):
        metadata = dict(call.initial_metadata())
        assert "trailer" in metadata
        assert "Grpc-Status-Details-Bin" in metadata["trailer"]

    @staticmethod
    def assert_default_fields(response, exclude=None):
        exclude = exclude or []
        if "f_string" not in exclude:
            assert response.f_string == ""
        if "f_int32" not in exclude:
            assert response.f_int32 == 0
        if "f_int64" not in exclude:
            assert response.f_int64 == 0
        if "f_float" not in exclude:
            assert response.f_float == 0.0
        if "f_bool" not in exclude:
            assert response.f_bool == False
        if "f_bytes" not in exclude:
            assert response.f_bytes == b""
        if "f_enum" not in exclude:
            assert response.f_enum == 0
        if "f_sub" not in exclude:
            assert response.f_sub == grpcbin_pb2.DummyMessage.Sub()
        if "f_strings" not in exclude:
            assert list(response.f_strings) == []
        if "f_int32s" not in exclude:
            assert list(response.f_int32s) == []
        if "f_int64s" not in exclude:
            assert list(response.f_int64s) == []
        if "f_floats" not in exclude:
            assert list(response.f_floats) == []
        if "f_bools" not in exclude:
            assert list(response.f_bools) == []
        if "f_bytess" not in exclude:
            assert list(response.f_bytess) == []
        if "f_enums" not in exclude:
            assert list(response.f_enums) == []
        if "f_subs" not in exclude:
            assert list(response.f_subs) == []
