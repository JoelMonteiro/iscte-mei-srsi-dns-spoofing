# SRSI — Análise de Ataques de DNS Spoofing

Trabalho de grupo da unidade curricular **Segurança em Redes e Sistemas de Informação (SRSI)**, do **Mestrado em Engenharia Informática** do **ISCTE-IUL**.

O projeto estuda os ataques de **DNS spoofing / cache poisoning**, desde o estado da arte até à validação prática e mitigação, em duas componentes: uma **teórica** (relatório em LaTeX) e uma **prática** (reprodução do ataque num laboratório isolado com Docker e BIND 9).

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
iscte-mei-srsi-dns-spoofing/
├── README.md
├── LICENSE
├── relatorio/              # componente teórica (LaTeX)
│   ├── main.tex            # relatório principal
│   └── referencias.bib     # bibliografia (BibTeX)
└── pratica/                # componente prática (laboratório Docker)
    ├── DEMO.md             # guião da demonstração on-path
    ├── commands.txt        # comandos dos vários cenários
    ├── docker-compose.yml  # topologia base do laboratório
    ├── docker-compose.demo.yml
    ├── auth/               # zona e configuração do servidor autoritativo
    ├── resolver/           # configurações do resolvedor por cenário
    ├── scripts/            # simulações de entropia e demonstração
    └── tools/              # Dockerfiles (auth, client, attacker)
```

---

## Componente teórica (relatório)

Escrito em **LaTeX** (template do ISCTE). Cobre os fundamentos do DNS, os
principais ataques (clássico, Kaminsky, fragmentação IP, SAD DNS), a formulação
matemática da probabilidade de sucesso (paradoxo do aniversário) e a comparação
das defesas.

### Compilar

```sh
cd relatorio
pdflatex main.tex
bibtex main
pdflatex main.tex
pdflatex main.tex
# ou, em alternativa:
latexmk -pdf main.tex
```

---

## Componente prática (laboratório)

Laboratório **isolado** (rede Docker `internal`, sem exposição ao exterior) com
três elementos — cliente, resolvedor recursivo (BIND 9) e servidor autoritativo —
e um atacante na mesma rede. Permite observar o envenenamento de cache e o efeito
das defesas, através de três cenários:

- **Cenário 1/2** — porta de origem fixa (entropia de 16 bits, só TXID);
- **Cenário 3** — porta de origem aleatória (~32 bits de entropia);
- **Cenário 4** — DNSSEC com validação e *trust anchor*.

Inclui ainda simulações em Python da probabilidade de colisão (paradoxo do
aniversário) e uma **demonstração on-path restrita** (`spoof_demo.py`), limitada a
um único nome (`www.exemplo.pt`) e a uma única resposta forjada dentro da rede do
laboratório.

> **Aviso:** este laboratório destina-se exclusivamente a fins académicos, numa
> rede isolada. Não deve ser utilizado contra sistemas de terceiros.

### Replicar localmente

Requisitos: **Docker Engine** (contentores Linux) e **Docker Compose**.

```sh
cd pratica
docker compose up -d --build
docker exec dns-client dig @172.28.0.20 www.exemplo.pt +short   # deve devolver 10.0.0.1
```

Para trocar de cenário, ajustar o volume do serviço `resolver` no
`docker-compose.yml` (ficheiros `resolver/named.conf.cenario*`). A sequência
completa de comandos de cada cenário está em `pratica/commands.txt`, e o guião da
demonstração on-path em `pratica/DEMO.md`.

Para correr apenas as simulações de entropia (sem Docker):

```sh
cd pratica
python3 scripts/entropy_simulation.py
python3 scripts/entropy_simulation_2_3.py
```

Verificação dos testes da demonstração:

```sh
cd pratica
python -m unittest discover -s scripts -p test_spoof_demo.py -v
```

---

## Por fazer (TODO)

- [ ] Substituir os números ilustrativos do funil PRISMA (no `main.tex`) pelas
      contagens reais obtidas ao correr as *strings* de busca nas bases
      (IEEE, ACM, Scopus…).
- [ ] Consolidar os resultados quantitativos da prática (pacotes e tempo para
      envenenar a cache, com e sem cada defesa) e integrá-los no relatório.

---

## Entrega

- **Formato:** PDF (relatório) + código-fonte. Apenas um membro do grupo submete.

---

_No desenvolvimento deste trabalho foi utilizada uma ferramenta de IA generativa
como apoio à estruturação, compreensão de conceitos e confirmação de fórmulas e
notações. Todo o conteúdo foi revisto e redigido pelos autores._
