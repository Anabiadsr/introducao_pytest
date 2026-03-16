from calculadora import somar 
def test_somar_dois_numeros():
    assert somar (2,3) ==5
    def test_erro_ao_somar():
    assert somar (3,3) ==5
  