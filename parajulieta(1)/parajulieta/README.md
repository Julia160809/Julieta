# Para Julieta
Site de cartas online (Django) com CRUD completo das 10 entidades do diagrama de classes:
Remetente, Destinatário, Carta de amor, aniversário, convite, agradecimento, desculpas,
despedida, boas-vindas e condolências.

## Como rodar
```
cd para_julieta
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```
Acesse http://127.0.0.1:8000/ (cadastre primeiro um Remetente e um Destinatário).
Opcional: `python manage.py createsuperuser` para usar /admin/.

## Rotas de cada entidade (ex.: amor)
| Ação | URL |
|---|---|
| Listar | /amor/ |
| Ver | /amor/<id>/ |
| Criar | /amor/novo/ |
| Editar | /amor/<id>/editar/ |
| Excluir | /amor/<id>/excluir/ |

## Já vem pronto para testar
O `db.sqlite3` já está incluído, com dados de exemplo (Romeu, Julieta e uma carta de cada tipo).
Login do /admin/: **usuário `admin`** / **senha `admin123`**
