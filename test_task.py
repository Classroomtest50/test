from task import hello, addition


def test_hello(capsys):
    hello()
    assert capsys.readouterr().out.strip() == "hello world"


def test_addition():
    assert addition(2, 3) == 5
