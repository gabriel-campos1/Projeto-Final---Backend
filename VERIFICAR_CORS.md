# Guia de Verificação de CORS

## Problema
Erro: "Access to XMLHttpRequest at 'http://localhost:8000/auth/login' from origin 'http://localhost:3000' has been blocked by CORS policy"

## Solução Passo a Passo

### 1. Verificar se o Backend está rodando

```bash
cd backend
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Você deve ver:
```
🚀 API de Transporte Escolar iniciada!
📚 Documentação: http://localhost:8000/docs
🔧 Health Check: http://localhost:8000/health
```

### 2. Testar se o backend está acessível

Abra no navegador:
- http://localhost:8000/health
- Deve retornar: `{"status": "healthy"}`

### 3. Verificar a porta do frontend

O frontend está rodando na porta 3000? Verifique no console do navegador.

Se estiver em outra porta, adicione no `backend/main.py` na lista `origins`.

### 4. Verificar no DevTools do Navegador

1. Abra o DevTools (F12)
2. Vá para a aba Network
3. Tente fazer login
4. Veja a requisição OPTIONS (preflight)
5. Verifique os headers da resposta:
   - Deve ter `Access-Control-Allow-Origin: http://localhost:3000`
   - Deve ter `Access-Control-Allow-Methods: *`
   - Deve ter `Access-Control-Allow-Headers: *`

### 5. Se ainda não funcionar

Temporariamente, permita todas as origens (APENAS PARA DESENVOLVIMENTO):

No `backend/main.py`, substitua:
```python
origins = ["*"]  # APENAS PARA DEV!
```

**NUNCA use isso em produção!**
