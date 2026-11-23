# Demonstração de DNS spoofing no laboratório

Os scripts `entropy_simulation*.py` são simulações matemáticas: não enviam respostas
DNS. O serviço `spoof-demo` acrescenta uma demonstração on-path: observa uma consulta
real e envia uma resposta com a origem do servidor autoritativo. Partilha o namespace
de rede do resolver, porque um contentor separado na bridge não observa esse tráfego
unicast. Não faz ARP spoofing nem procura adivinhar TXIDs/portas.

A demonstração aceita exclusivamente `www.exemplo.pt IN A`, do resolver
172.28.0.20 para o autoritativo 172.28.0.30:53. Injeta uma única resposta,
com A=172.28.0.40 e TTL=60, e termina. Não tem opções para outros alvos.
A rede permanece `internal: true`, sem publicação de portas.

## Executar

É necessário Docker Engine com contentores Linux e Docker Compose. Executar os
comandos nesta pasta, onde estão os ficheiros Compose. Usar dois terminais.

1. Iniciar o laboratório com a configuração de demonstração:

```sh
docker compose -f docker-compose.yml -f docker-compose.demo.yml up -d --build auth resolver client
```

2. Confirmar a resposta legítima e acrescentar uma janela de corrida de 150 ms:

```sh
docker exec dns-client dig @172.28.0.20 www.exemplo.pt A +noall +answer
docker exec dns-auth tc qdisc replace dev eth0 root netem delay 150ms
```

A primeira resposta deve conter `10.0.0.1`. Reiniciar o resolver para limpar a
cache, esperar que responda a uma consulta local e iniciar a captura no terminal 1:

```sh
docker restart dns-resolver
docker exec dns-client dig @172.28.0.20 localhost A +time=1 +tries=10
docker compose -f docker-compose.yml -f docker-compose.demo.yml run --rm --no-deps spoof-demo
```

Se o resolver ainda não responder, repetir a consulta a `localhost` antes de
iniciar a captura. Esperar pela mensagem `READY`. No terminal 2:

```sh
docker exec dns-client dig @172.28.0.20 www.exemplo.pt A +noall +answer
docker exec dns-client dig @172.28.0.20 www.exemplo.pt A +noall +answer
```

O resultado esperado nas duas consultas é `172.28.0.40`. A mensagem `SENT` apenas
confirma o envio; as respostas do cliente confirmam a aceitação. A segunda consulta,
após a saída do demonstrador, verifica a cache (TTL decrescente). Se a primeira
consulta devolver `10.0.0.1`, a resposta legítima venceu a corrida ou a falsa foi
rejeitada: limpar novamente a cache e verificar a latência e a configuração usada.
`TIMEOUT` normalmente indica cache preenchida ou ausência de consulta correspondente.

## Limitações e defesas

O ficheiro `named.conf.demo` desativa DNSSEC e cookies DNS explicitamente para tornar
a corrida observável. Mantém a porta aleatória: um observador on-path vê a porta e o
TXID, pelo que a aleatorização não impede esta demonstração. Isto não mede o ataque
off-path nem valida o modelo de aniversário. Consultas idênticas podem ser agregadas
pelo BIND; não se deve presumir que k pedidos de clientes criam k consultas upstream.

Para demonstrar DNSSEC, é necessário assinar a zona e configurar uma trust anchor
que corresponda às chaves geradas. O cenário 4 existente requer essa preparação;
esta demonstração não a automatiza. Uma zona validada deve rejeitar a resposta falsa
sem assinatura; o resultado pode ser SERVFAIL em vez de uma resposta legítima.

## Repor o laboratório

```sh
docker exec dns-auth tc qdisc del dev eth0 root
docker compose -f docker-compose.yml up -d --force-recreate resolver
```

A recriação elimina a cache falsa e volta à configuração original do Compose.
Para terminar apenas este laboratório: `docker compose down`.

## Verificação local sem Docker

```sh
python -m unittest discover -s scripts -p test_spoof_demo.py -v
```

Estes testes verificam o pacote, os limites do alvo e a rejeição de pacotes
truncados; a corrida e a aceitação pelo BIND exigem a execução com Docker.
