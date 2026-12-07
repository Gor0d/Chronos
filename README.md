# CHRONOS — Sprint 00 / baseline científica
Python 3.10+; motor sem dependências externas. Execute `python chronos.py` e `python -m pytest -q` (pytest necessário para testes).

EXP-001: campo fraco, Terra esférica estática, órbita circular de raio 26.560 km, sem rotação terrestre, multipolos ou excentricidade. Contribuições: GM(1/R−1/r)/c² e −v²/(2c²), com v²=GM/r. Comparação aproximada, não validação de navegação operacional.

EXP-002: diferença de taxa de relógios estáticos em Schwarzschild, calculada por racionalização para evitar cancelamento numérico; aproximação gh/c², g=GM/R². Altura radial de 1 mm, sem rotação, geóide ou gravidade local medida. Reprodução teórica, não reprodução da medição física.

Fontes: NIST https://www.nist.gov/atomic-clocks/a-powerful-tool-for-science/putting-einstein-test ; Bothwell et al. (2022), https://doi.org/10.1038/s41586-021-04349-7.

Resultados em results.json; testes em test-results.txt. Interface, API, revisão por físico e laboratório quântico ainda não implementados. Nenhuma evidência de viagem ao passado.
