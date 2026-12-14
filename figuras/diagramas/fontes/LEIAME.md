# Fontes das figuras de `figuras/diagramas`

Estas fontes geram as figuras da pasta de cima. O LaTeX não as usa.

- **`.mmd` (Mermaid):** as fontes de `01_sistema`, `02_firmware_esp32`, `02b_firmware_obd`, `03_visao`, `04_gerenciador_eventos`, `05_hw_geral` e `07_hw_aquisicao`. São cópias das que ficam no repositório `diagramas` (`mermaid/sem_observacoes/`, e `mermaid/` para o `07`, que usa a versão com observações). Para gerar o PNG, use o `@mermaid-js/mermaid-cli` 12.2.0 com `mmdc -i <arquivo>.mmd -o <arquivo>.png -s 2 -b white`. O tema pede a fonte Segoe UI; sem ela, a Selawik da Microsoft dá o mesmo resultado. O 11.x falha no `03_visao`.
- **`.svg`:** as fontes de `esquematico_simplificado` (que não tinha fonte editável), `diagrama_funcional_oficial`, `diagrama_funcional` (o mesmo, com os títulos "CAIXA ROXA" e "CAIXA LARANJA") e `posicionamento_pecas`. As duas últimas foram refeitas a partir dos `.ai` do repositório `diagramas`, que não mudaram. Para gerar o PNG, abra o SVG no navegador e capture no tamanho dele, ou use o Inkscape (`inkscape <arquivo>.svg -o <arquivo>.png`).
