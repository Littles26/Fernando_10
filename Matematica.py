class Matematica:
    def somar(self,*args):
        return sum(args)

    def mult(self, *args):
        produto = 1
        for numero in args:
            produto *= numero
        return produto

    def subtrair(self,*args):
        result = 0
        for numero in args:
            result -= numero
        return result

    def div(self, *args):
        quociente = 1
        for numero in args:
            quociente /= numero
        return quociente
teste = Matematica()
print(teste.mult(2,2,2))
print(teste.subtrair(4,2,1))
print(teste.div(2,2,2))