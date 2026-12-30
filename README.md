# Plataforma de Análise Financeira

Carteira, valuation (Bazin, Graham, Gordon), comparador, simulador de aportes e relatório com IA para ativos da B3.
Conteúdo educacional: não é recomendação de investimento.

## Rodar

```bash
pip install -r requirements.txt
streamlit run app.py
pytest            # testes da lógica, dados e fluxo das telas
```

## Estrutura

```
app.py            navegação e tema
views/            uma tela por arquivo (só interface)
core/             valuation e carteira: funções puras, sem rede nem Streamlit
providers/        market (Yahoo → brapi), macro (Banco Central)
services/ai.py    Gemini (SDK google-genai)
storage.py        SQLite ou Postgres: carteira + cache de cotações
assets/style.css  visual
```

Regra de manutenção: **regra de negócio vai em `core/`, dados externos em `providers/`, e as telas só montam a interface.**
Trocar a fonte de dados ou a IA mexe em um arquivo só.

## Configuração e modos de execução

Consulte `.streamlit/secrets.toml.example`. **O modo padrão é privado; sem senha
configurada de 12 a 256 caracteres, a interface permanece bloqueada.**

- **Privado** (`APP_MODE=private`): configure uma senha exclusiva e forte em
  `APP_PASSWORD`; opcionalmente configure `DATABASE_URL` para persistência.
  Este modo é para uso individual, em instância privada. Uma senha compartilhada não
  equivale a controle de acesso por usuário. Use HTTPS e controle de acesso da hospedagem.
  As posições persistem para a instância; não compartilhe a senha.
- **Demonstração pública** (`APP_MODE=demo`): rota única somente leitura com ativos,
  preços e quantidades inventados; não importa as telas privadas, não lê nem grava
  banco, não consulta cotações e não chama IA. Hospede em instância separada,
  sem copiar segredos, banco ou variáveis do ambiente privado.
- **IA no modo privado**: a geração de relatório exige consentimento explícito
  antes de enviar dados de carteira ao provedor externo; consulte os termos do serviço.
- Outros valores de `APP_MODE` bloqueiam o aplicativo.

## Homologação

```bash
python -m unittest discover -s tests -p test_security.py -v
python -m unittest discover -s tests -p test_app_security.py -v
pytest
```

A revisão não torna o protótipo um produto multiusuário. Antes da implantação
privada, revisar HTTPS, gestão de segredos, limitação de tentativas, dependências,
backup e autorização por usuário. Antes da implantação pública, testar o modo demo
em uma instância independente, sem segredo e sem conexão de banco. Não publicar
credenciais, arquivos SQLite ou dados de carteira.

Nenhuma mudança de hospedagem é necessária para revisar esta branch.
