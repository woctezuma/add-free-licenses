from src.asf_utils import generate_addlicense_command


def test_generate_addlicense_command_with_strings():
    cmd = generate_addlicense_command(["123", "456"], "ASF", "a/")
    assert cmd == "!addlicense ASF a/123,a/456"


def test_generate_addlicense_command_with_ints():
    cmd = generate_addlicense_command([123, 456], "ASF", "a/")
    assert cmd == "!addlicense ASF a/123,a/456"


def test_generate_addlicense_command_single_id_custom_bot():
    cmd = generate_addlicense_command([42], "MyBot", "s/")
    assert cmd == "!addlicense MyBot s/42"
