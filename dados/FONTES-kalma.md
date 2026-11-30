# Fonte: Kalma.Institute, sinais climáticos locais (motor Halcyon)

- **Arquivo gerado:** `dados/kalma_sinais.csv` (script `scripts/kalma_sinais.py`)
- **Fonte:** Kalma.Institute, https://kalma.institute. Resumo público por lugar dos boletins diários do motor
  Halcyon: `https://kalma.institute/dados/sinais-municipios-2026-08-01_2026-11-29.csv`. Cópia em `dados/brutos/kalma/`.
- **Janela:** 01/08/2026 a 29/11/2026 (121 dias). Coletado em 30/11/2026.
- **Licença:** CC BY 4.0, citar "Kalma.Institute (sinais Halcyon), com dados meteorológicos de Open-Meteo.com (CC BY 4.0)".
- **Contato:** info@kalma.institute

## O que é um sinal

Todo dia o Halcyon lê a previsão dos próximos 7 a 14 dias (Open-Meteo) para cada lugar acompanhado e compara com
o histórico daquele mesmo lugar e época (cerca de 150 dias de referência, por percentil). Quando o que vem pela frente
foge do normal local, ele abre um sinal com intensidade baixa, média ou alta. Esta coluna conta os dias em que o boletim
diário tinha pelo menos um sinal **médio ou alto** de cada tipo, dividido pelos dias com boletim.

| Coluna | Sinal Halcyon | Ideia |
|---|---|---|
| `chuva_forte_pct` | `heavy_rain_event` | dia previsto acima do percentil alto de chuva diária do lugar |
| `estiagem_pct` | `dry_stretch_window` | sequência prevista de 5 dias ou mais com menos de 1 mm |
| `calor_pct` | `heat_stress_window` | média das máximas dos próximos 7 dias acima do percentil 90 local |
| `frio_pct` | `consecutive_cold_below` e `frost_risk` | 3 dias ou mais seguidos abaixo do limiar de frio, ou risco de geada |
| `algum_sinal_pct` | qualquer um dos tipos acima ou outro | dias com algum sinal médio ou alto |
| `dias` | | dias da janela com boletim |

Por ser relativo ao lugar, o número mede **quão fora do normal local** o clima andou, e não milímetros ou graus.
Teresina com muitos dias de calor e Curitiba com muitos dias de frio são as duas leituras "fora do normal de cada uma".

## Cobertura

- 54 lugares no Brasil têm boletim diário; 37 entram aqui (municípios com boletim em pelo menos 90% da janela).
- Ficaram de fora 16 municípios com série mais curta (começaram a ser acompanhados depois de agosto) e 1 lugar que é
  bairro (Artur Alvim, São Paulo). O script lista todos ao rodar.
- Os demais municípios ficam sem valor (cinza), e não com zero. A lista cresce a cada lugar novo acompanhado; quem
  quiser um município no mapa pode pedir em https://kalma.institute.

## Limites

- São sinais sobre previsão, não registros do que aconteceu. O registro do que a chuva causou vem das pessoas no
  aplicativo do Kalma.Institute e ainda não entra nesta coluna.
- Quatro meses (inverno e primavera) não são uma climatologia; a coluna é um retrato da estação 2026.
- Previsão em ponto (sede do município, cerca de 1 km), repartida pelos hexágonos do município como as demais taxas.
