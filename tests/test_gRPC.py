import grpc
import pytest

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

    @pytest.mark.parametrize("string_amount", ["helllo", ""])
    def test_string_correct_amount(self, client, string_amount):
        response, call = client.dummy_unary(f_string=string_amount)
        client.data.assert_trailer_metadata(call)
        client.data.assert_default_fields(response, exclude="f_string")
        assert response.f_string == string_amount

    @pytest.mark.parametrize("int32_amount", [-2147483648, 2147483647, 0, 1, -1])
    def test_int32_correct_amount(self, client, int32_amount):
        response, call = client.dummy_unary(f_int32=int32_amount)
        client.data.assert_trailer_metadata(call)
        client.data.assert_default_fields(response, exclude="f_int32")
        assert response.f_int32 == int32_amount

    @pytest.mark.parametrize("int64_amount", [0, -9223372036854775808, 9223372036854775807,-2147483649, 2147483640])
    def test_int64_correct_amount(self, client, int64_amount):
        response, call = client.dummy_unary(f_int64=int64_amount)
        client.data.assert_trailer_metadata(call)
        client.data.assert_default_fields(response, exclude="f_int64")
        assert response.f_int64 == int64_amount

    MAX_FLOAT32 = 3.4028235e+38
    MIN_FLOAT32 = 1.1754944e-38

    @pytest.mark.parametrize("float_amount", [0.0, 1.5, -1.5, 1.1, MAX_FLOAT32, -MAX_FLOAT32, MIN_FLOAT32])
    def test_float_correct_amount(self, client, float_amount):
        response, call = client.dummy_unary(f_float=float_amount)
        client.data.assert_trailer_metadata(call)
        client.data.assert_default_fields(response, exclude="f_float")
        assert response.f_float == pytest.approx(float_amount, rel=1e-6)

    @pytest.mark.parametrize("bool_amount", [True, False])
    def test_bool_correct_amount(self, client, bool_amount):
        response, call = client.dummy_unary(f_bool=bool_amount)
        client.data.assert_trailer_metadata(call)
        client.data.assert_default_fields(response, exclude="f_bool")
        assert response.f_bool == bool_amount

    @pytest.mark.parametrize("bytes_amount", [b"", b"hello", b"\x00\xff"])
    def test_bytes_correct_amount(self, client, bytes_amount):
        response, call = client.dummy_unary(f_bytes=bytes_amount)
        client.data.assert_trailer_metadata(call)
        client.data.assert_default_fields(response, exclude="f_bytes")
        assert response.f_bytes == bytes_amount

    @pytest.mark.parametrize("sub_string", ["hello", ""])
    def test_sub_correct_amount(self, client, sub_string):
        sub = grpcbin_pb2.DummyMessage.Sub(f_string=sub_string)
        response, call = client.dummy_unary(f_sub=sub)
        client.data.assert_trailer_metadata(call)
        client.data.assert_default_fields(response, exclude="f_sub")
        assert response.f_sub.f_string == sub_string

    @pytest.mark.parametrize("enum_value", [grpcbin_pb2.DummyMessage.ENUM_0, grpcbin_pb2.DummyMessage.ENUM_1, grpcbin_pb2.DummyMessage.ENUM_2])
    def test_enum_correct_amount(self, client, enum_value):
        response, call = client.dummy_unary(f_enum=enum_value)
        client.data.assert_trailer_metadata(call)
        client.data.assert_default_fields(response, exclude="f_enum")
        assert response.f_enum == enum_value

    @pytest.mark.parametrize("strings_value", [[], ["hello"], ["hello", "world"], [""], ["hello", ""]])
    def test_strings_correct_amount(self, client, strings_value):
        response, call = client.dummy_unary(f_strings=strings_value)
        client.data.assert_trailer_metadata(call)
        client.data.assert_default_fields(response, exclude="f_strings")
        assert list(response.f_strings) == strings_value

    @pytest.mark.parametrize("int32s_value", [[], [1], [1, -1, 2147483647, -2147483648]])
    def test_int32s_correct_amount(self, client, int32s_value):
        response, call = client.dummy_unary(f_int32s=int32s_value)
        client.data.assert_trailer_metadata(call)
        client.data.assert_default_fields(response, exclude="f_int32s")
        assert list(response.f_int32s) == int32s_value

    @pytest.mark.parametrize("int64s_value", [[], [1], [1, -1, 9223372036854775807, -9223372036854775808]])
    def test_int64s_correct_amount(self, client, int64s_value):
        response, call = client.dummy_unary(f_int64s=int64s_value)
        client.data.assert_trailer_metadata(call)
        client.data.assert_default_fields(response, exclude="f_int64s")
        assert list(response.f_int64s) == int64s_value

    @pytest.mark.parametrize("floats_value", [[], [1.5], [1.5, -1.5, 0.0], [1.1]])
    def test_floats_correct_amount(self, client, floats_value):
        response, call = client.dummy_unary(f_floats=floats_value)
        client.data.assert_trailer_metadata(call)
        client.data.assert_default_fields(response, exclude="f_floats")
        assert list(response.f_floats) == pytest.approx(floats_value, rel=1e-6)

    @pytest.mark.parametrize("bools_value", [[], [True], [False], [True, False]])
    def test_bools_correct_amount(self, client, bools_value):
        response, call = client.dummy_unary(f_bools=bools_value)
        client.data.assert_trailer_metadata(call)
        client.data.assert_default_fields(response, exclude="f_bools")
        assert list(response.f_bools) == bools_value

    @pytest.mark.parametrize("bytess_value", [[], [b"hello"], [b"hello", b"world"], [b""]])
    def test_bytess_correct_amount(self, client, bytess_value):
        response, call = client.dummy_unary(f_bytess=bytess_value)
        client.data.assert_trailer_metadata(call)
        client.data.assert_default_fields(response, exclude="f_bytess")
        assert list(response.f_bytess) == bytess_value

    @pytest.mark.parametrize("enums_value", [
        [],
        [grpcbin_pb2.DummyMessage.ENUM_0],
        [grpcbin_pb2.DummyMessage.ENUM_0, grpcbin_pb2.DummyMessage.ENUM_1, grpcbin_pb2.DummyMessage.ENUM_2],
    ])
    def test_enums_correct_amount(self, client, enums_value):
        response, call = client.dummy_unary(f_enums=enums_value)
        client.data.assert_trailer_metadata(call)
        client.data.assert_default_fields(response, exclude="f_enums")
        assert list(response.f_enums) == enums_value

    @pytest.mark.parametrize("subs_value", [
        [],
        [grpcbin_pb2.DummyMessage.Sub(f_string="hello")],
        [grpcbin_pb2.DummyMessage.Sub(f_string="hello"), grpcbin_pb2.DummyMessage.Sub(f_string="world")],
        [grpcbin_pb2.DummyMessage.Sub(f_string="")],
    ])
    def test_subs_correct_amount(self, client, subs_value):
        response, call = client.dummy_unary(f_subs=subs_value)
        client.data.assert_trailer_metadata(call)
        client.data.assert_default_fields(response, exclude="f_subs")
        assert list(response.f_subs) == subs_value

    def test_dummy_unary_two_fields(self, client):
        response, call = client.dummy_unary(f_string="hello", f_int32=42)
        client.data.assert_trailer_metadata(call)
        client.data.assert_default_fields(response, exclude=["f_string", "f_int32"])
        assert response.f_string == "hello"
        assert response.f_int32 == 42

    def test_dummy_unary_all_fields(self, client):
        response, call = client.dummy_unary(
            f_string="hello",
            f_int32=42,
            f_int64=9223372036854775807,
            f_float=1.5,
            f_bool=True,
            f_bytes=b"world",
            f_enum=grpcbin_pb2.DummyMessage.ENUM_1,
            f_sub=grpcbin_pb2.DummyMessage.Sub(f_string="sub"),
            f_strings=["a", "b"],
            f_int32s=[1, -1],
            f_int64s=[1, -1],
            f_floats=[1.5, -1.5],
            f_bools=[True, False],
            f_bytess=[b"hello", b"world"],
            f_enums=[grpcbin_pb2.DummyMessage.ENUM_0, grpcbin_pb2.DummyMessage.ENUM_2],
            f_subs=[grpcbin_pb2.DummyMessage.Sub(f_string="a"), grpcbin_pb2.DummyMessage.Sub(f_string="b")],
        )
        client.data.assert_trailer_metadata(call)
        assert response.f_string == "hello"
        assert response.f_int32 == 42
        assert response.f_int64 == 9223372036854775807
        assert response.f_float == pytest.approx(1.5, rel=1e-6)
        assert response.f_bool == True
        assert response.f_bytes == b"world"
        assert response.f_enum == grpcbin_pb2.DummyMessage.ENUM_1
        assert response.f_sub == grpcbin_pb2.DummyMessage.Sub(f_string="sub")
        assert list(response.f_strings) == ["a", "b"]
        assert list(response.f_int32s) == [1, -1]
        assert list(response.f_int64s) == [1, -1]
        assert list(response.f_floats) == pytest.approx([1.5, -1.5], rel=1e-6)
        assert list(response.f_bools) == [True, False]
        assert list(response.f_bytess) == [b"hello", b"world"]
        assert list(response.f_enums) == [grpcbin_pb2.DummyMessage.ENUM_0, grpcbin_pb2.DummyMessage.ENUM_2]
        assert list(response.f_subs) == [grpcbin_pb2.DummyMessage.Sub(f_string="a"),
                                         grpcbin_pb2.DummyMessage.Sub(f_string="b")]


class TestSpecificError:
    @pytest.mark.parametrize("code, expected_status", [
        (1, grpc.StatusCode.CANCELLED),
        (2, grpc.StatusCode.UNKNOWN),
        (3, grpc.StatusCode.INVALID_ARGUMENT),
        (4, grpc.StatusCode.DEADLINE_EXCEEDED),
        (5, grpc.StatusCode.NOT_FOUND),
        (6, grpc.StatusCode.ALREADY_EXISTS),
        (7, grpc.StatusCode.PERMISSION_DENIED),
        (8, grpc.StatusCode.RESOURCE_EXHAUSTED),
        (13, grpc.StatusCode.INTERNAL),
        (16, grpc.StatusCode.UNAUTHENTICATED),
    ])
    def test_returns_specific_error_code(self, client, code, expected_status):
        with pytest.raises(grpc.RpcError) as exc_info:
            client.specific_error(code=code, reason="test reason")
        error = exc_info.value
        assert error.code() == expected_status
        assert error.details() == "test reason"
        client.data.assert_trailer_metadata(error)

    def test_returns_specific_reason(self, client):
        with pytest.raises(grpc.RpcError) as exc_info:
            client.specific_error(code=5, reason="my custom reason")
        error = exc_info.value
        assert error.code() == grpc.StatusCode.NOT_FOUND
        assert error.details() == "my custom reason"
        client.data.assert_trailer_metadata(error)

    def test_code_zero_returns_ok(self, client):
        response, call = client.specific_error(code=0, reason="")
        client.data.assert_trailer_metadata(call)
        assert response == grpcbin_pb2.EmptyMessage()

    def test_invalid_code_returns_unknown_status(self, client):
        with pytest.raises(grpc.RpcError) as exc_info:
            client.specific_error(code=999, reason="test error")
        error = exc_info.value
        assert error.code() == grpc.StatusCode.UNKNOWN
        assert error.details() == "test error"
        client.data.assert_trailer_metadata(error)

    def test_empty_reason_is_accepted(self, client):
        with pytest.raises(grpc.RpcError) as exc_info:
            client.specific_error(code=5, reason="")
        error = exc_info.value
        assert error.code() == grpc.StatusCode.NOT_FOUND
        assert error.details() == "NotFound"
        client.data.assert_trailer_metadata(error)


class TestRandomError:
    @pytest.mark.parametrize("_", range(10))
    def test_always_returns_error(self, client, _):
        with pytest.raises(grpc.RpcError) as exc_info:
            client.random_error()
        assert exc_info.value.code() != grpc.StatusCode.OK
        client.data.assert_trailer_metadata(exc_info.value)

    @pytest.mark.parametrize("_", range(10))
    def test_returns_valid_grpc_code(self, client, _):
        valid_codes = set(grpc.StatusCode)
        with pytest.raises(grpc.RpcError) as exc_info:
            client.random_error()
        assert exc_info.value.code() in valid_codes


class TestHeadersUnary:
    def test_default_headers_present(self, client):
        response, call = client.headers_unary()
        client.data.assert_trailer_metadata(call)
        assert "content-type" in response.Metadata
        assert "user-agent" in response.Metadata

    def test_custom_header_is_reflected(self, client):
        metadata = [("x-custom-header", "hello")]
        response, call = client.headers_unary(metadata=metadata)
        client.data.assert_trailer_metadata(call)
        assert "x-custom-header" in response.Metadata
        assert "hello" in response.Metadata["x-custom-header"].values

    def test_multiple_custom_headers_are_reflected(self, client):
        metadata = [("x-header-one", "value1"), ("x-header-two", "value2")]
        response, call = client.headers_unary(metadata=metadata)
        client.data.assert_trailer_metadata(call)
        assert "x-header-one" in response.Metadata
        assert "x-header-two" in response.Metadata
        assert "value1" in response.Metadata["x-header-one"].values
        assert "value2" in response.Metadata["x-header-two"].values

    def test_empty_header_value_is_reflected(self, client):
        metadata = [("x-custom-header", "")]
        response, call = client.headers_unary(metadata=metadata)
        client.data.assert_trailer_metadata(call)
        assert "x-custom-header" in response.Metadata
        assert "" in response.Metadata["x-custom-header"].values

    def test_special_chars_in_value_are_reflected(self, client):
        metadata = [("x-custom-header", "!@#$%")]
        response, call = client.headers_unary(metadata=metadata)
        client.data.assert_trailer_metadata(call)
        assert "x-custom-header" in response.Metadata
        assert "!@#$%" in response.Metadata["x-custom-header"].values

    def test_empty_key_raises_client_error(self, client):
        with pytest.raises(grpc.RpcError) as exc_info:
            client.headers_unary(metadata=[("", "hello")])
        assert exc_info.value.code() == grpc.StatusCode.INTERNAL
        assert "invalid metadata" in exc_info.value.details().lower()


class TestNoResponseUnary:
    def test_always_returns_internal_error(self, client):
        with pytest.raises(grpc.RpcError) as exc_info:
            client.no_response_unary()
        error = exc_info.value
        assert error.code() == grpc.StatusCode.INTERNAL
        assert "marshal" in error.details().lower()
        client.data.assert_trailer_metadata(error)

