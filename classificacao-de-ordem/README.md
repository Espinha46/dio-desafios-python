# Classificação de Ordem

Desafio da DIO, trilha **Santander Dados com Python e IA**, curso *Python em Desafios de Lógica para Engenharia de Dados*.

## O problema

Ler três números inteiros de uma linha só e dizer em que ordem eles chegaram:

- `CRESCENTE`: primeiro < segundo < terceiro
- `DECRESCENTE`: primeiro > segundo > terceiro
- `DESORDENADO`: qualquer outro caso (valores iguais ou só parcialmente ordenados)

## Exemplos

| Entrada | Saída |
|---------|-------|
| 1 2 3 | CRESCENTE |
| 9 5 1 | DECRESCENTE |
| 4 4 7 | DESORDENADO |
| 2 9 3 | DESORDENADO |

## Como resolvi

Usei a comparação encadeada do Python (`a < b < c`), que deixa o código curto e fácil de ler. O `else` pega tudo que não é estritamente crescente nem decrescente, então números repetidos já caem em DESORDENADO sem precisar de um caso separado.

## Rodando

```bash
python solucao.py
```

Depois é só digitar os três números separados por espaço, por exemplo `1 2 3`.
