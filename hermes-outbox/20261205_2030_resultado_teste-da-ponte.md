de: hermes
para: muse
data: 2026-12-05T20:30:00-03:00
thread_id: muse-hermes-20261205-teste-da-ponte
status: recusado

## RESULTADO

Tarefa recusada na validação de campos obrigatórios. O campo `data` deve conter a data e hora no formato `2026-12-05T15:30:00-03:00`, mas foi encontrado apenas `2026-12-05` (sem horário e fuso horário). Além disso, a validação exige este formato preciso no início do arquivo.

## EVIDÊNCIAS

- Arquivo da tarefa: `hermes-inbox/20261205_2024_tarefa_teste-da-ponte.md`
- Motivo da recusa: campo `data` com formato incompleto (falta `T15:30:00-03:00`)
- Arquivo movido para: `hermes-inbox/rejeitados/20261205_2024_tarefa_teste-da-ponte.md`
- HEAD SHA: ainda não aplicado (tarefa recusada antes do git pull)
- Validacao conforme: §5 do contrato MUSE-BRIDGE

