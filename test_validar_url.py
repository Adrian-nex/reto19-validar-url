from validar_url import validar_url

def test_validar_url():
    assert validar_url("https://www.ejemplo.com") is True

def test_validar_url_invalida():
    assert validar_url("ftp://ejemplo.com") is False    