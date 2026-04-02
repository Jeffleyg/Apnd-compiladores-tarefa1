class APND:
    def __init__(self, tokens):
        self.entrada = tokens + ["$"]
        self.pilha = ["$", "S"]
        self.tabelaSaida= []
        self.step = 1 
        
        self.delta = {
            "S": [["A", "S"], []],
            "A": [
                ["se", "cond", "entao", "B"],
                ["enquanto", "cond", "{", "C", "}"]
            ],
            "B": [
                ["{", "C", "}"],
                ["{", "C", "}", "else", "{", "C", "}"]
            ],
            "C":[
                ["A"],
                ["exp"]
            ]
        }
    
    def aceitar(self, simbolo):
        return simbolo not in self.delta
    
    def proxima(self, acao):
        self.tabelaSaida.append([
            self.step,
            " ".join(self.pilha),
            " ".join(self.entrada),
            acao
        ])
        self.step += 1
            
    def executar(self):
        return self.EhApnd(self.entrada.copy(), self.pilha.copy())
    
    def EhApnd(self, entrada, pilha):
        self.proxima("Inicio")
        
        if pilha == ["$"] and entrada ==["$"]:
            self.proxima("Ok")
            return True
        
        if not pilha:
            return False
        
        topoDaPilha = pilha.pop()
        simbolo = entrada[0] if entrada else None
        
        if topoDaPilha == simbolo:
            self.proxima(f"|-----'{topoDaPilha}'")
            return self.EhApnd(entrada[1:], pilha)
            
        if topoDaPilha in self.delta:
            for i in self.delta[topoDaPilha]:
                nova_pilha = pilha.copy()
                
                for s in reversed(i):
                    if s != "":
                        nova_pilha.append(s)
                
                self.proxima(
                    f"{topoDaPilha} -> {' '.join(i) if i else 'E'}"
                )
                
                if self.EhApnd(entrada.copy(), nova_pilha):
                    return True
        return False
    
    def printTabela(self):
        print("\nTeste APND\n")
        print(f"{'Passo':<6} {'Pilha':<40} {'entrada':<50} {'açao'}")
        print("-" * 100)
        
        for linha in self.tabelaSaida:
            print(f"{linha[0]:<6} {linha[1]:<40} {linha[2]:<50} {linha[3]}")

entrada = "se cond entao { enquanto cond { exp } } else { exp }"
tokens = entrada.split()

apnd = APND(tokens)
resultado = apnd.executar()
print(f"\nResultado: {'ACEITO' if resultado else 'REJEITADO'}\n")
apnd.printTabela()