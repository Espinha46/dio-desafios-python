# Classificador de Sequência

Desafio da DIO, trilha **Santander Dados com Python e IA**, curso *Python em Desafios de Lógica para Engenharia de Dados*.

## O problema

Ler uma linha com zero ou mais inteiros separados por espaço e classificar a sequência:

- `crescente`: cada número é maior ou igual ao anterior
- `decrescente`: cada número é menor ou igual ao anterior
- `misto`: qualquer outro caso, e também quando tem menos de dois números

## Exemplos

| Entrada | Saída |
|---------|-------|
| 1 2 2 5 | crescente |
| 9 7 7 3 | decrescente |
| 4 1 6 | misto |
| 8 | misto |

## Como resolvi

O código já vinha com a estrutura pronta e faltava só a condição que quebra a ordem crescente. Duas flags (`eh_crescente` e `eh_decrescente`) começam como `True`, e o `for` compara cada número com o anterior: se o atual for menor, derruba a flag de crescente; se for maior, derruba a de decrescente. Como a comparação é estrita (`<` e `>`), valores iguais não derrubam nenhuma, e é por isso que `1 2 2 5` continua crescente.

Linha vazia e um número só caem no `misto` antes do laço, porque não dá pra tirar tendência de menos de dois valores.

## Rodando

```bash
python solucao.py
```

Depois é só digitar os números separados por espaço, por exemplo `1 2 2 5`.
