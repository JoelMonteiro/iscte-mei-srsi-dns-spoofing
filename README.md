# SRSI — Análise de Ataques de DNS Spoofing

Trabalho de grupo da unidade curricular **Segurança em Redes e Sistemas de Informação (SRSI)**, do **Mestrado em Engenharia Informática** do **ISCTE-IUL**.

O projeto estuda os ataques de **DNS spoofing / cache poisoning**, desde o estado da arte até à validação prática e mitigação, em duas componentes: uma **teórica** (relatório) e uma **prática** (reprodução do ataque em laboratório isolado).

---

## Autores

| Nome | Nº |
|------|-----|
| Francisco Oliveira | 142646 |
| Joel Monteiro | 65738 |
| Sérgio Garrido | 142574 |

**Docente:** Daniel Caçador

---

## Estrutura do repositório

```
srsi-dns-spoofing/
├── README.md              # este ficheiro
├── relatorio/             # componente teórica (primeira fase - LaTeX)
│   ├── main.tex           # ficheiro principal do relatório
│   └── referencias.bib    # base bibliográfica (BibTeX)
├── pratica/               # componente prática (fase seguinte)
│   └── ...                # scripts, configuração das VMs, etc.
└── resultados/            # 
```

---

## Componente teórica (relatório)

Escrito em **LaTeX**, seguindo o template do ISCTE. Cobre os fundamentos do DNS,
os principais ataques (clássico, Kaminsky, fragmentação IP, SAD DNS), a
formulação matemática da probabilidade de sucesso e a comparação das defesas.

## Componente prática

> **Estado:** em desenvolvimento (fase seguinte do projeto).

Reprodução de um ataque de DNS spoofing num ambiente de laboratório isolado
(máquinas virtuais Kali/Ubuntu), com medição do esforço do ataque com e sem as
diferentes defesas ativas. Ferramentas previstas: Ettercap/Bettercap, Python e
Wireshark.

---

## Por fazer (TODO)

- [ ] Desenvolver a componente prática e documentar os resultados.
- [ ] Correr as *strings* de busca nas bases (IEEE, ACM, Scopus…) e substituir os números ilustrativos do funil PRISMA pelas contagens reais.

---

## Entrega

- **Prazo:** 30 de outubro de 2026, 23:59.
- **Formato:** PDF + ZIP com o código-fonte (LaTeX). Apenas um membro de grupo submete.

---

_No desenvolvimento deste trabalho foi utilizada uma ferramenta de IA generativa
como apoio à estruturação, compreensão de conceitos e confirmação de fórmulas e
notações. Todo o conteúdo foi revisto e redigido pelos autores._

## Demonstração prática de spoofing

Foi acrescentada uma demonstração on-path, limitada à rede Docker interna e a
`www.exemplo.pt`. O [guião de execução](relatorio/Projeto_pra%CC%81tica/DEMO.md)
explica como observar a resposta falsa e verificar a cache. Os scripts de entropia
continuam a ser simulações matemáticas independentes.
