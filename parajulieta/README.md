# Para Julieta
Site de cartas online (Django). Cada pessoa cria sua conta (vira **Remetente e Destinatário** ao mesmo tempo),
escolhe um tipo de carta, digita o **nome** de quem vai receber e envia.

## Como rodar
```
cd para_julieta
pip install -r requirements.txt
python manage.py runserver
```
O `db.sqlite3` já vem pronto. Testes automáticos: `python manage.py test`.

## Contas para testar
| Usuário | Senha | Observação |
|---|---|---|
| romeu | senha@2026 | nome de envio: Romeu |
| julieta | senha@2026 | nome de envio: Julieta |
| admin | admin123 | só para o /admin/ |

## Regras
- Cadastro (`/cadastro/`) cria usuário + Remetente + Destinatário.
- Em `/conta/` a pessoa vê, edita e exclui **só a própria conta** (excluir apaga também as cartas dela).
- 8 tipos de carta, cada um com CRUD: `/amor/`, `/aniversario/`, `/convite/`, `/agradecimento/`, `/desculpa/`,
  `/despedida/`, `/boasvindas/`, `/condolencias/` (+ `novo/`, `<id>/`, `<id>/editar/`, `<id>/excluir/`).
- Quem recebe a carta pode **ler**; só quem enviou pode **editar/excluir**. Terceiros não veem a carta.
