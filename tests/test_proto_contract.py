import grpc
import math
import pytest
from generated import grpcbin_pb2


class TestProtoContractValidation:

    # --- Неверные типы и границы DummyMessage ---

    @pytest.mark.parametrize("kwargs,error", [
        ({"f_int32": "not a number"}, TypeError),
        ({"f_int64": "not a number"}, TypeError),
        ({"f_float": "not a float"}, TypeError),
        ({"f_bool": "not a bool"}, TypeError),
        ({"f_bytes": "string instead of bytes"}, TypeError),
        ({"f_sub": "not a sub"}, TypeError),
        ({"f_string": 12345}, TypeError),
        ({"f_int32": 2147483648}, ValueError),
        ({"f_int32": -2147483649}, ValueError),
        ({"f_int64": 9223372036854775808}, ValueError),
        ({"f_int64": -9223372036854775809}, ValueError),
    ])
    def test_dummy_message_invalid_scalar_field(self, kwargs, error):
        with pytest.raises(error):
            grpcbin_pb2.DummyMessage(**kwargs)

    # --- Неочевидное поведение параметров ---

    def test_float_accepts_nan(self):
        msg = grpcbin_pb2.DummyMessage(f_float=float('nan'))
        assert math.isnan(msg.f_float)

    def test_float_accepts_positive_infinity(self):
        msg = grpcbin_pb2.DummyMessage(f_float=float('inf'))
        assert math.isinf(msg.f_float)

    def test_float_large_value_converts_to_infinity(self):
        msg = grpcbin_pb2.DummyMessage(f_float=1e308)
        assert math.isinf(msg.f_float)

    def test_float_large_negative_value_converts_to_infinity(self):
        msg = grpcbin_pb2.DummyMessage(f_float=-1e308)
        assert math.isinf(msg.f_float)

    def test_enum_accepts_any_int_value(self):
        msg = grpcbin_pb2.DummyMessage(f_enum=999)
        assert msg.f_enum == 999

    # --- Repeated поля — не итерируемые ---

    @pytest.mark.parametrize("kwargs", [
        {"f_int32s": 123},
        {"f_bools": True},
        {"f_subs": grpcbin_pb2.DummyMessage.Sub()},
        {"f_bytess": "not a list"},
        {"f_floats": 1.5},
        {"f_enums": 1},
        {"f_int64s": 123},
    ])
    def test_dummy_message_repeated_field_not_iterable(self, kwargs):
        with pytest.raises(TypeError):
            grpcbin_pb2.DummyMessage(**kwargs)

    # --- Repeated поля — неверный тип и границы ---

    @pytest.mark.parametrize("kwargs,error", [
        ({"f_strings": ["hello", 123]}, TypeError),
        ({"f_bytess": [b"hello", "not bytes"]}, TypeError),
        ({"f_int32s": [1, "not int"]}, TypeError),
        ({"f_subs": [grpcbin_pb2.DummyMessage.Sub(), "not a sub"]}, TypeError),
        ({"f_bools": [True, "not bool"]}, TypeError),
        ({"f_int64s": [1, "not int"]}, TypeError),
        ({"f_floats": [1.5, "not float"]}, TypeError),
        ({"f_enums": [0, "not int"]}, ValueError),
        ({"f_int32s": [1, 2147483648]}, ValueError),
        ({"f_int32s": [1, -2147483649]}, ValueError),
        ({"f_int64s": [1, 9223372036854775808]}, ValueError),
        ({"f_int64s": [1, -9223372036854775809]}, ValueError),
    ])
    def test_dummy_message_repeated_field_invalid_element(self, kwargs, error):
        with pytest.raises(error):
            grpcbin_pb2.DummyMessage(**kwargs)

    # --- Неочевидное поведение repeated полей ---

    def test_strings_accepts_string_as_iterable(self):
        msg = grpcbin_pb2.DummyMessage(f_strings="abc")
        assert list(msg.f_strings) == ["a", "b", "c"]

    def test_floats_large_value_converts_to_infinity(self):
        msg = grpcbin_pb2.DummyMessage(f_floats=[1.5, 1e308])
        assert math.isinf(msg.f_floats[1])

    def test_floats_large_negative_value_converts_to_infinity(self):
        msg = grpcbin_pb2.DummyMessage(f_floats=[1.5, -1e308])
        assert math.isinf(msg.f_floats[1])

    def test_bytess_accepts_empty_bytes_element(self):
        msg = grpcbin_pb2.DummyMessage(f_bytess=[b"hello", b""])
        assert msg.f_bytess[1] == b""

    # --- DummyMessage.Sub ---

    def test_sub_wrong_type_string_raises_type_error(self):
        with pytest.raises(TypeError):
            grpcbin_pb2.DummyMessage.Sub(f_string=123)

    # --- SpecificErrorRequest ---

    @pytest.mark.parametrize("kwargs,error", [
        ({"code": "abc"}, TypeError),
        ({"code": -1}, ValueError),
        ({"code": 4294967296}, ValueError),
        ({"reason": 123}, TypeError),
    ])
    def test_specific_error_request_invalid_field(self, kwargs, error):
        with pytest.raises(error):
            grpcbin_pb2.SpecificErrorRequest(**kwargs)

    def test_specific_error_code_zero_is_valid(self):
        msg = grpcbin_pb2.SpecificErrorRequest(code=0)
        assert msg.code == 0

    def test_specific_error_code_max_uint32_is_valid(self):
        msg = grpcbin_pb2.SpecificErrorRequest(code=4294967295)
        assert msg.code == 4294967295

    # --- EmptyMessage ---

    def test_empty_message_unknown_field_raises_value_error(self):
        with pytest.raises(ValueError):
            grpcbin_pb2.EmptyMessage(unknown_field="test")

    # --- HeadersMessage ---

    @pytest.mark.parametrize("kwargs,error", [
        ({"Metadata": "not a dict"}, TypeError),
        ({"Metadata": {"key": "not a Values object"}}, TypeError),
    ])
    def test_headers_message_invalid_metadata(self, kwargs, error):
        with pytest.raises(error):
            grpcbin_pb2.HeadersMessage(**kwargs)

    def test_headers_message_values_wrong_element_type_raises_type_error(self):
        with pytest.raises(TypeError):
            grpcbin_pb2.HeadersMessage.Values(values=[123])

    def test_headers_message_values_accepts_string_as_iterable(self):
        msg = grpcbin_pb2.HeadersMessage.Values(values="abc")
        assert list(msg.values) == ["a", "b", "c"]

    # --- Стриминговые методы — невалидный ввод ---

    def test_client_stream_single_message_not_iterator_raises_unknown(self, client):
        with pytest.raises(grpc.RpcError) as exc_info:
            list(client.dummy_client_stream(grpcbin_pb2.DummyMessage(f_string="hello")))
        assert exc_info.value.code() == grpc.StatusCode.UNKNOWN
        assert "iterating requests" in exc_info.value.details().lower()

    def test_client_stream_iterator_with_none_raises_internal(self, client):
        with pytest.raises(grpc.RpcError) as exc_info:
            list(client.dummy_client_stream(iter([None])))
        assert exc_info.value.code() == grpc.StatusCode.INTERNAL
        assert "serializing request" in exc_info.value.details().lower()

    @pytest.mark.parametrize("invalid_input", [None, "not a message"])
    def test_server_stream_invalid_message_raises_internal(self, client, invalid_input):
        with pytest.raises(grpc.RpcError) as exc_info:
            list(client.dummy_server_stream(invalid_input))
        assert exc_info.value.code() == grpc.StatusCode.INTERNAL
        assert "serializing request" in exc_info.value.details().lower()

    @pytest.mark.parametrize("invalid_input", [
        grpcbin_pb2.DummyMessage(f_string="hello"),
        None,
        "not a message",
    ])
    def test_bidi_stream_non_iterator_raises_unknown(self, client, invalid_input):
        with pytest.raises(grpc.RpcError) as exc_info:
            list(client.dummy_bidirectional_stream(invalid_input))
        assert exc_info.value.code() == grpc.StatusCode.UNKNOWN
        assert "iterating requests" in exc_info.value.details().lower()

    def test_bidi_stream_iterator_with_none_raises_internal(self, client):
        with pytest.raises(grpc.RpcError) as exc_info:
            list(client.dummy_bidirectional_stream(iter([None])))
        assert exc_info.value.code() == grpc.StatusCode.INTERNAL
        assert "serializing request" in exc_info.value.details().lower()
