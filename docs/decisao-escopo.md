# ADR-01: Escopo de Tabelas na v1

**Status:** Aceito  
**Data:** 2026-07-25  
**Contexto:**

O Synthea gerou 16 arquivos CSV, totalizando 30.898 linhas. Modelar todas as 16 tabelas em paralelo aumentaria o escopo em 50%, afetando o cronograma.

**Decisão:**

Na v1 do ecossistema, modelar **6 tabelas** no esquema estrela (core):

1. **patients** — dimensão paciente (53 linhas)
2. **encounters** — fato encontro (2.110 linhas)
3. **conditions** — dimensão condição diagnóstica (731 linhas)
4. **medications** — dimensão medicação (2.320 linhas)
5. **observations** — **fato de grão fino** (19.831 linhas — observações clínicas)
6. **procedures** — dimensão procedimento (1.384 linhas)

As outras 10 tabelas (allergies, careplans, devices, imaging_studies, immunizations, organizations, payers, payer_transitions, providers, supplies) **entram em v2**.

**Justificativa:**

As 6 tabelasRespondem ao ciclo analítico da clínica:
- *Quem?* → patients
- *O quê aconteceu?* → encounters + procedures
- *Com que diagnóstico?* → conditions
- *Com que tratamento?* → medications
- *Com que medidas?* → observations

As 10 tabelasNão respondemnenhuma pergunta de v1:
- allergies, immunizations, careplans — contexto do paciente, não analítica de eventos
- imaging_studies, devices, supplies — tipos específicos de eventos (fora de v1)
- organizations, providers, payers, payer_transitions — contexto operacional/financeiro (Projeto 2/4, não v1)

**Consequências:**

- ✅ Cronograma respeitado (12–16 semanas vs 20+)
- ✅ Star schema compacto e documentável
- ✅ Não compromete v2
- ⚠️ observations.csv precisa de tratamento especial (19.831 linhas = 86% do volume)

**Observação técnica:**

observations é um **fato de grão fino**, não uma dimensão. Cada linha é um evento medido (ex.: "pressão sistólica = 120 mmHg" em determinado encontro/paciente/data). O design final (congelar ou explodir?) é decidido na Etapa 3.3.

**Referências:**

- Seção 4 (Escopo) do guia do Projeto 1
- Seção 5 (Arquitetura) — diagrama de pipeline
- Decisão de dado: Synthea v1.0.0 com semente 12345
