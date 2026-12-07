# Esquina do Pão

Site de encomendas para padaria feito com Django. O cliente monta o pedido pelo site, agenda o horário e retira no balcão expresso (ou recebe em casa), sem pegar fila.

## Funcionalidades

- Página inicial com destaques e horário das próximas fornadas
- Cardápio com filtro por categoria e busca
- Página de cada produto
- Carrinho (guardado na sessão)
- Cadastro e login de clientes
- Agendamento do pedido: retirada na loja ou entrega (taxa de R$ 5,00)
- "Meus pedidos" com acompanhamento do status
- Painel admin para a padaria cadastrar produtos e mudar o status dos pedidos

## Como rodar

```bash
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # Linux/Mac
pip install -r requirements.txt
python manage.py migrate
python manage.py popular          # produtos de exemplo
python manage.py createsuperuser  # acesso ao /admin
python manage.py runserver
```

Acesse http://127.0.0.1:8000 e o painel em http://127.0.0.1:8000/admin.

## Estrutura

- `padaria/` – configurações do projeto
- `loja/` – app principal (models, views, forms, carrinho, admin)
- `templates/` – páginas HTML (Bootstrap 5)
- `static/css/estilo.css` – estilo próprio

## Créditos das imagens

Fotos de exemplo do [Wikimedia Commons](https://commons.wikimedia.org), usadas sob licenças livres (CC0, domínio público, CC BY e CC BY-SA). Autoria e licença de cada uma estão na página do arquivo no Commons:

Pao frances.jpg · Pão de Queijo (Brazilian Cheese Bread).jpg · Honey Wheat Bushman Bread.jpg · Vegan Nine Grain Whole Wheat Bread.jpg · Baguette mie.jpg · Brazilian Cream Doughnuts.jpg · Bolo de cenoura com chocolate e granulado.jpg · Croissants au beurre (18953292873).jpg · Coxinha - iguaria brasileira 01.jpg · Sfiha aberta.jpg · Mushroom and leek quiche.jpg · Café coado.jpg · Orange juice 1 edit1.jpg
