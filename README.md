# radiologia-em-dados
Estudos e projetos de Lucas Gadagnoto em dados e imagens médicas, da lógica de programação à visão computacional aplicada à radiologia.

## 01 · Oito exames. Quantas pessoas?

Uma pessoa faz um raio X e uma tomografia. Na tabela de produção, isso gera duas linhas. Quantas pessoas aparecem quando contamos todos os exames?

Abra a [base fictícia de oito exames](01-exames/exames.csv) e tente contar à mão. Cada linha representa um exame. A coluna `paciente_id` permite reconhecer a mesma pessoa em linhas diferentes. A [consulta SQL](01-exames/consulta.sql) encontra **8 exames de 6 pessoas**.

| Turno | Exames | Tomografias | Proporção de TCs |
|---|---:|---:|---:|
| Manhã | 5 | 3 | 60,0% |
| Tarde | 3 | 2 | 66,7% |

A manhã teve mais tomografias. À tarde, as tomografias representaram uma parcela maior dos exames. Todos os registros foram criados para este exercício.

### Como reproduzir

Baixe ou clone este repositório. Na pasta principal, execute com Python 3:

```bash
python 01-exames/conferir.py
```

O [script](01-exames/conferir.py) lê o CSV, cria um banco SQLite em memória e executa as consultas usando a biblioteca padrão do Python. O campo vazio em `espera_min` representa um tempo desconhecido. Por isso, há sete tempos de espera registrados para os oito exames.
