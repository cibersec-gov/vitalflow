# CLASSIFICAÇÃO DE SENSIBILIDADE — DADOS DOS 6 ARQUIVOS

**Data:** 2026-07-25  
**Contexto:** Synthea com 52 pacientes, dado sintético

---

## PACIENTES (patients.csv) — 52 linhas × 25 colunas

| # | Coluna | Tipo | Classificação | Motivo | Retenção |
|---|---|---|---|---|---|
| 1 | Id | UUID | [ID] | Identificador único | Mínima |
| 2 | BIRTHDATE | data | [PESSOAL] | Necessário para cálculos de idade | Contratual |
| 3 | DEATHDATE | data | [PESSOAL] | Pessoal mas público | Contratual |
| 4 | SSN | string | [ID] | Identificador oficial | Mínima |
| 5 | DRIVERS | string | [ID] | Identificador oficial | Mínima |
| 6 | PASSPORT | string | [ID] | Identificador oficial | Mínima |
| 7 | PREFIX | string | [PESSOAL] | Nome | Contratual |
| 8 | FIRST | string | [PESSOAL] | Primeiro nome | Contratual |
| 9 | LAST | string | [PESSOAL] | Sobrenome | Contratual |
| 10 | SUFFIX | string | [PESSOAL] | Sufixo | Contratual |
| 11 | MAIDEN | string | [PESSOAL] | Sobrenome de solteira | Contratual |
| 12 | MARITAL | string | [PESSOAL] | Estado civil | Contratual |
| 13 | RACE | string | [SENSÍVEL] | Dado sensível (LGPD art. 5, II) | Contratual + consentimento |
| 14 | ETHNICITY | string | [SENSÍVEL] | Etnicidade sensível | Contratual + consentimento |
| 15 | GENDER | string | [PESSOAL] | Gênero | Contratual |
| 16 | BIRTHPLACE | string | [PESSOAL] | Local de nascimento | Contratual |
| 17 | ADDRESS | string | [PESSOAL] | Endereço residencial | Contratual + restrição |
| 18 | CITY | string | [PESSOAL] | Cidade | Contratual + restrição |
| 19 | STATE | string | [PESSOAL] | Estado | Contratual + restrição |
| 20 | COUNTY | string | [PESSOAL] | Condado | Contratual + restrição |
| 21 | ZIP | float | [PESSOAL] | CEP (50% faltante) | Contratual + restrição |
| 22 | LAT | float | [PESSOAL] | Geolocalização precisa | Contratual + restrição |
| 23 | LON | float | [PESSOAL] | Geolocalização precisa | Contratual + restrição |
| 24 | HEALTHCARE_EXPENSES | float | [FINANCEIRO] | Despesas de saúde | Contratual + auditoria |
| 25 | HEALTHCARE_COVERAGE | float | [FINANCEIRO] | Cobertura de saúde | Contratual + auditoria |

---

## ENCONTROS (encounters.csv) — 2109 linhas × 15 colunas

| # | Coluna | Tipo | Classificação | Motivo | Retenção |
|---|---|---|---|---|---|
| 1 | Id | UUID | [ID] | ID único do encontro | Mínima |
| 2 | START | datetime | [SENSÍVEL] | Data/hora de início clínico | Contratual + consentimento |
| 3 | STOP | datetime | [SENSÍVEL] | Data/hora de fim clínico | Contratual + consentimento |
| 4 | PATIENT | UUID | [ID] | Referência ao paciente | Mínima |
| 5 | ORGANIZATION | UUID | [ID] | ID da organização | Contratual |
| 6 | PROVIDER | UUID | [ID] | ID do profissional | Contratual |
| 7 | PAYER | UUID | [ID] | ID do pagador | Contratual |
| 8 | ENCOUNTERCLASS | string | [SENSÍVEL] | Tipo de encontro clínico | Contratual + consentimento |
| 9 | CODE | int | [SENSÍVEL] | Código SNOMED clínico | Contratual + consentimento |
| 10 | DESCRIPTION | string | [SENSÍVEL] | Descrição clínica | Contratual + consentimento |
| 11 | BASE_ENCOUNTER_COST | float | [FINANCEIRO] | Custo base | Contratual + auditoria |
| 12 | TOTAL_CLAIM_COST | float | [FINANCEIRO] | Custo total | Contratual + auditoria |
| 13 | PAYER_COVERAGE | float | [FINANCEIRO] | Cobertura | Contratual + auditoria |
| 14 | REASONCODE | float | [SENSÍVEL] | Código motivo (76% faltante) | Contratual + consentimento |
| 15 | REASONDESCRIPTION | string | [SENSÍVEL] | Descrição motivo (76% faltante) | Contratual + consentimento |

---

## CONDIÇÕES (conditions.csv) — 730 linhas × 6 colunas

| # | Coluna | Tipo | Classificação | Motivo | Retenção |
|---|---|---|---|---|---|
| 1 | START | data | [SENSÍVEL] | Data diagnóstico clínico | Contratual + consentimento |
| 2 | STOP | data | [SENSÍVEL] | Data resolução (27% faltante) | Contratual + consentimento |
| 3 | PATIENT | UUID | [ID] | Referência ao paciente | Mínima |
| 4 | ENCOUNTER | UUID | [ID] | Referência ao encontro | Mínima |
| 5 | CODE | int | [SENSÍVEL] | Código SNOMED clínico | Contratual + consentimento |
| 6 | DESCRIPTION | string | [SENSÍVEL] | Descrição diagnóstico | Contratual + consentimento |

---

## MEDICAÇÕES (medications.csv) — 2319 linhas × 13 colunas

| # | Coluna | Tipo | Classificação | Motivo | Retenção |
|---|---|---|---|---|---|
| 1 | START | datetime | [SENSÍVEL] | Data/hora início medicação | Contratual + consentimento |
| 2 | STOP | datetime | [SENSÍVEL] | Data/hora fim (7% faltante) | Contratual + consentimento |
| 3 | PATIENT | UUID | [ID] | Referência ao paciente | Mínima |
| 4 | PAYER | UUID | [ID] | Referência ao pagador | Contratual |
| 5 | ENCOUNTER | UUID | [ID] | Referência ao encontro | Mínima |
| 6 | CODE | int | [SENSÍVEL] | Código medicação clínico | Contratual + consentimento |
| 7 | DESCRIPTION | string | [SENSÍVEL] | Nome medicação clínico | Contratual + consentimento |
| 8 | BASE_COST | float | [FINANCEIRO] | Custo base | Contratual + auditoria |
| 9 | PAYER_COVERAGE | float | [FINANCEIRO] | Cobertura pagador | Contratual + auditoria |
| 10 | DISPENSES | int | [SENSÍVEL] | Número dispensas padrão uso | Contratual + consentimento |
| 11 | TOTALCOST | float | [FINANCEIRO] | Custo total | Contratual + auditoria |
| 12 | REASONCODE | float | [SENSÍVEL] | Código motivo (25% faltante) | Contratual + consentimento |
| 13 | REASONDESCRIPTION | string | [SENSÍVEL] | Descrição motivo (25% faltante) | Contratual + consentimento |

---

## OBSERVAÇÕES (observations.csv) — 19830 linhas × 8 colunas

| # | Coluna | Tipo | Classificação | Motivo | Retenção |
|---|---|---|---|---|---|
| 1 | DATE | datetime | [SENSÍVEL] | Data/hora observação clínica | Contratual + consentimento |
| 2 | PATIENT | UUID | [ID] | Referência ao paciente | Mínima |
| 3 | ENCOUNTER | UUID | [ID] | Referência ao encontro (8% faltante) | Mínima |
| 4 | CODE | string | [SENSÍVEL] | Código LOINC clínico | Contratual + consentimento |
| 5 | DESCRIPTION | string | [SENSÍVEL] | Descrição clínica | Contratual + consentimento |
| 6 | VALUE | string | [SENSÍVEL] | Valor medido clínico | Contratual + consentimento |
| 7 | UNITS | string | [SENSÍVEL] | Unidade medida (5% faltante) | Contratual + consentimento |
| 8 | TYPE | string | [SENSÍVEL] | Tipo valor clínico | Contratual + consentimento |

---

## PROCEDIMENTOS (procedures.csv) — 1383 linhas × 8 colunas

| # | Coluna | Tipo | Classificação | Motivo | Retenção |
|---|---|---|---|---|---|
| 1 | DATE | datetime | [SENSÍVEL] | Data/hora procedimento | Contratual + consentimento |
| 2 | PATIENT | UUID | [ID] | Referência ao paciente | Mínima |
| 3 | ENCOUNTER | UUID | [ID] | Referência ao encontro | Mínima |
| 4 | CODE | int | [SENSÍVEL] | Código SNOMED procedimento | Contratual + consentimento |
| 5 | DESCRIPTION | string | [SENSÍVEL] | Descrição procedimento | Contratual + consentimento |
| 6 | BASE_COST | float | [FINANCEIRO] | Custo base procedimento | Contratual + auditoria |
| 7 | REASONCODE | float | [SENSÍVEL] | Código motivo (40% faltante) | Contratual + consentimento |
| 8 | REASONDESCRIPTION | string | [SENSÍVEL] | Descrição motivo (40% faltante) | Contratual + consentimento |

---

## RESUMO: CONTAGEM POR CLASSIFICAÇÃO

| Classificação | Contagem | % | Significado |
|---|---|---|---|
| [ID] | 21 | 28% | Identificadores a remover/minimizar |
| [PESSOAL] | 23 | 31% | Dados pessoais não-médicos |
| [SENSÍVEL] | 23 | 31% | Dados clínicos/médicos sensíveis |
| [FINANCEIRO] | 7 | 9% | Dados financeiros sensíveis |

**Observação:** Em agregado, esses dados podem se tornar [PÚBLICO].
