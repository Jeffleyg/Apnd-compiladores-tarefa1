# APND Compiladores Tarefa 1

## Introdução
Este repositório implementa um Autômato de Pilha Não-Determinístico (APND) para reconhecimento sintático de uma gramática livre de contexto (GLC) específica.

## Gramática alvo
S ::= A S | ε
A ::= se cond entao B | enquanto cond { C }
B ::= { C } | { C } else { C }
C ::= A | exp

## Objetivo
Testar o reconhecedor com a cadeia:
`se cond entao { enquanto cond { exp } } else { exp }`

## Implementação
No arquivo `app.py`:
- A classe `APND` modela a pilha, entrada e tabela de passos.
- `delta` guarda as produções (funções de transição) para S, A, B e C.
- `EhApnd()` aplica:
  - correspondência terminal no topo da pilha,
  - expansão não-determinística de não-terminais,
  - caso sucesso na pilha+entrada vazia retorna aceito.

## Correções aplicadas
- Rejeição retorna `False` em vez de `0`.
- Corrigida a cadeia de teste para incluir o token `else` corretamente.
- Inclusão de mensagem final: `ACEITO` / `REJEITADO`.

## Saída esperada
A execução imprime o rastreamento da pilha e entrada em cada passo e o resultado final de aceitação.

## Como executar
No terminal:
```bash
python app.py
```


