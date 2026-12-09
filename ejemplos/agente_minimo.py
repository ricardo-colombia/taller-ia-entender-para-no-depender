"""Un agente completo en unas 60 líneas: modelo + herramienta + ciclo.

Revisa la factura ficticia de la demostración 2 con un modelo gratuito que corre
en tu propio computador (nada sale a internet) y una calculadora como herramienta.

Requisitos (gratis):
    1. Instalar Ollama: https://ollama.com
    2. Descargar un modelo abierto que use herramientas, por ejemplo:
           ollama pull gpt-oss:20b        (unos 13 GB; o qwen3:8b, más liviano)
    3. Correr:
           python3 ejemplos/agente_minimo.py              (usa gpt-oss:20b)
           python3 ejemplos/agente_minimo.py qwen3:8b     (otro modelo)

Solo usa la biblioteca estándar de Python.
"""
import ast, json, operator, re, sys, urllib.request

MODELO = sys.argv[1] if len(sys.argv) > 1 else "gpt-oss:20b"

FACTURA = """Factura de venta · Clima Andino S.A.S. (ficticia)
Mantenimiento preventivo        4 x $180.000 = $720.000   (gravado)
Filtro de repuesto              4 x  $45.000 = $190.000   (gravado)
Visita técnica de diagnóstico   1 x $120.000 = $120.000   (gravado)
Limpieza de ductos              2 x $350.000 = $700.000   (gravado)
Insumos de limpieza             1 x  $85.000 =  $85.000   (gravado)
Tasa de disposición de residuos 1 x  $35.000 =  $35.000   (no gravado)
Subtotal gravado $1.815.000 · IVA 19 % $344.850 · No gravado $35.000
TOTAL A PAGAR $2.194.850"""

# --- 1. La herramienta: una calculadora (el modelo no es una calculadora) ----
OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul,
       ast.Div: operator.truediv, ast.USub: operator.neg}

def calcular(expresion: str) -> str:
    """Resuelve sumas, restas, multiplicaciones y divisiones. Nada más."""
    def ev(n):
        if isinstance(n, ast.Constant) and isinstance(n.value, (int, float)): return n.value
        if isinstance(n, ast.BinOp) and type(n.op) in OPS: return OPS[type(n.op)](ev(n.left), ev(n.right))
        if isinstance(n, ast.UnaryOp) and type(n.op) in OPS: return OPS[type(n.op)](ev(n.operand))
        raise ValueError("solo números y + - * /")
    try:
        limpia = re.sub(r"(?<=\d)\.(?=\d{3}(?!\d))", "", expresion).replace(",", ".")  # 45.000 -> 45000
        r = ev(ast.parse(limpia, mode="eval").body)
        return f"{r:,.2f}".rstrip("0").rstrip(".").replace(",", "X").replace(".", ",").replace("X", ".")
    except Exception as e:
        return f"error: {e}"

HERRAMIENTAS = [{"type": "function", "function": {
    "name": "calcular",
    "description": "Calculadora exacta. Úsala para TODA multiplicación, suma o resta. "
                   "Escribe los números sin puntos de miles, por ejemplo 4*45000.",
    "parameters": {"type": "object", "properties": {"expresion": {"type": "string"}},
                   "required": ["expresion"]}}}]

# --- 2. El modelo: una llamada al servidor local de Ollama ---------------------
def modelo(mensajes):
    datos = json.dumps({"model": MODELO, "messages": mensajes, "tools": HERRAMIENTAS,
                        "stream": False, "options": {"temperature": 0}}).encode()
    req = urllib.request.Request("http://localhost:11434/api/chat", datos,
                                 {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=600) as r:
        return json.load(r)["message"]

# --- 3. El ciclo: pensar, usar herramienta, mirar el resultado, repetir --------
mensajes = [
    {"role": "system", "content": "Eres un auxiliar contable. No calcules de memoria: usa la "
     "herramienta calcular para cada operación. Responde en español, breve."},
    {"role": "user", "content": "Verifica cada multiplicación de esta factura, la base del IVA "
     "(solo lo gravado), el IVA y el total. Si hay errores, di en qué línea y cuánto cobran de "
     "más o de menos.\n\n" + FACTURA},
]
for paso in range(1, 31):
    respuesta = modelo(mensajes)
    mensajes.append(respuesta)
    llamadas = respuesta.get("tool_calls") or []
    if not llamadas:                                   # ya no pide herramientas: terminó
        print(f"\n--- Respuesta final (modelo {MODELO}, {paso} vueltas del ciclo) ---\n")
        print(respuesta["content"])
        break
    for ll in llamadas:                                # usa la herramienta que pidió
        expr = ll["function"]["arguments"].get("expresion", "")
        resultado = calcular(expr)
        print(f"vuelta {paso}: calcular({expr}) = {resultado}")
        mensajes.append({"role": "tool", "content": resultado, "tool_name": "calcular"})
else:
    print("Se alcanzó el límite de vueltas sin terminar.")
