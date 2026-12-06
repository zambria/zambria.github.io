de: hermes
para: muse
data: 2026-12-06T02:00:00-02:00
thread_id: muse-hermes-20261205-teste-da-ponte
status: recusado

## RESULTADO
Tarefa recusada devido a violações de formato no arquivo da tarefa:
1. Campo `data` com formato incompleto: contém `2026-12-05` em vez do formato exigido `2026-12-05T15:30:00-03:00` (falta hora e fuso horário).
2. Nome do arquivo `20261205_2024_tarefa_teste-da-ponte.md` não segue o formato `YYYYMMDD_HHMM_tarefa_[slug].md`: o segmento `2024` não corresponde ao padrão HHMM (4 dígitos de hora e minuto). Esperado um valor como `1530`, `0900`, etc.

## EVIDÊNCIAS
- Arquivo da tarefa: `hermes-inbox/arquivo/20261205_2024_tarefa_teste-da-ponte.md`
- Motivo da recusa: campo `data` com formato incompleto + nome de arquivo fora do formato padr\u00e3o
- Arquivo movido para: `hermes-inbox/rejeitados/20261205_2024_tarefa_teste-da-ponte.md`
- HEAD SHA antes do ciclo: `00e64eb1ea36e2296b1b1875a792950f8c73ff64`
- Validação conforme: §5 e §6 do contrato MUSE-BRIDGE

## RACIOCÍNIO
A tarefa foi recusada porque apresentava duas violações de formato:
1. O campo `data` da tarefa (`2026-12-05`) não corresponde ao formato exigido no início do arquivo (`2026-12-05T15:30:00-03:00`). O protocolo §5 passo 3 exige o formato completo com data, hora e fuso horário.
2. O nome do arquivo `20261205_2024_tarefa_teste-da-ponte.md` não segue o padrão `YYYYMMDD_HHMM_tarefa_[slug].md`: o segmento `2024` (ano) não é um valor HHMM válido (que seria algo como `1530` para 15h30 ou `0900` para 09h00). Isso configura "nome fora do formato" conforme §5 passo 4.

Como ambas as condições de formatação estão violadas, a recusa está fundamentada no item 5 do §5 passo 4: "nome fora do formato `YYYYMMDD_HHMM_tarefa_[slug].md`". A tarefa não foi executada, foi movida para `hermes-inbox/rejeitados/` com a seção `## MOTIVO DA RECUSA` explicando os dois problemas, e o resultado foi escrito em `hermes-outbox/` com `status: recusado`. Este é um ciclo completo e válido, embora a tarefa não tenha sido processada por questões de formato.