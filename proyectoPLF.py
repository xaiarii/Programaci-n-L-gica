#Avance - angel haziel gonzalez chavira y armando alvidrez renteria
import time
from functools import reduce

#UNIDAD 1

print("Unidad 1: Introducción a los Paradigmas\n")

def hola_imperativo():
    print("Hola Mundo desde C (Imperativo)")

class HolaOO:
    def mostrar(self):
        print("Hola Mundo desde Java (OO)")

hola_funcional = lambda: "Hola Mundo desde Python (Funcional)"

# Ejemplos
hola_imperativo()
obj = HolaOO()
obj.mostrar()
print(hola_funcional())
print("\n")


#UNIDAD2

print("Unidad 2: Programación Funcional\n")

#expresiones
suma = lambda x, y: x + y
producto = lambda x, y: x * y

print("Evaluación de expresiones:")
print()
print("5 + 3 =", suma(5, 3))
print("4 * 6 =", producto(4, 6))
print()


#tipos
print("Análisis de tipos:")
print()
valores = [42, 3.14, "Hola", [1, 2, 3], {"clave": "valor"}]
for v in valores:
    print(f"Valor: {v}, Tipo: {type(v)}")
print()


#funciones
def cuadrado(n: int) -> int:
    """Devuelve el cuadrado de un número"""
    return n * n

def es_par(n: int) -> bool:
    """Verifica si un número es par"""
    return n % 2 == 0

print("Análisis de funciones:")
print()
print("Cuadrado de 5 =", cuadrado(5))
print("¿6 es par? =", es_par(6))
print()


#metricas
def suma_grande(n: int) -> int:
    """Suma todos los números desde 0 hasta n-1"""
    return sum(range(n))

print("Métricas de rendimiento:")
print()
inicio = time.time()
resultado = suma_grande(1000000)
fin = time.time()
print("Resultado de la suma grande =", resultado)
print("Tiempo de ejecución (segundos) =", fin - inicio)
print()


#operadores funcionales
numeros = [1, 2, 3, 4, 5]

cuadrados = list(map(cuadrado, numeros))
pares = list(filter(es_par, numeros))
suma_total = reduce(lambda a, b: a + b, numeros)

print("Operadores funcionales:")
print()
print("Lista de números:", numeros)
print("Cuadrados:", cuadrados)
print("Pares:", pares)
print("Suma total con reduce:", suma_total)
print()


#recursividad
def factorial(n: int) -> int:
    """Cálculo recursivo del factorial"""
    if n == 0:
        return 1
    else:
        return n * factorial(n-1)

print("Recursividad:")
print()
print("Factorial de 5 =", factorial(5))
print()


arbol = {
    "valor": "raiz",
    "hijos": [
        {"valor": "nodo1", "hijos": []},
        {"valor": "nodo2", "hijos": [
            {"valor": "nodo2.1", "hijos": []}
        ]}
    ]
}

def recorrer_arbol(nodo):
    print("Visita:", nodo["valor"])
    for hijo in nodo["hijos"]:
        recorrer_arbol(hijo)

print("Árbol (estructura anidada):")
print()
recorrer_arbol(arbol)
print()


def numeros_infinito():
    n = 0
    while True:
        yield n
        n += 1

print("Lazy Evaluation con generadores:")
print()
gen = numeros_infinito()
for i in range(5):
    print(next(gen))
print()

print("Avance de la unidad 3")
print("\nRepaso de Lógica de Primer Orden")
print("")

operadores = {'∧', '∨', '→', '↔', '¬'}
cuantificadores = {'∀', '∃'}

def es_formula_valida(formula):
    if isinstance(formula, str):
        return True
    if isinstance(formula, tuple):
        if formula[0] in cuantificadores and len(formula)==3:
            return True
        if formula[0]=='¬' and len(formula)==2:
            return True
        if formula[0] in {'∧','∨','→','↔'} and len(formula)==3:
            return True
    return False

# Ejemplos
formulas = [
    "P",
    ('∧','P','Q'),
    ('→','P','Q'),
    ('∀','x',('P','x')),
    ('∃','y',('Q','y'))
]

for f in formulas:
    print(f"Fórmula {f} -> {'Es válida' if es_formula_valida(f) else 'Es inválida'}")

def modus_ponens(premisas):
    for p in premisas:
        if isinstance(p, tuple) and p[0]=='→' and p[1] in premisas:
            return p[2]
    return None

def silogismo_hipotetico(premisas):
    for p1 in premisas:
        for p2 in premisas:
            if isinstance(p1, tuple) and p1[0]=='→' and isinstance(p2, tuple) and p2[0]=='→':
                if p1[2]==p2[1]:
                    return ('→',p1[1],p2[2])
    return None

premisas = ['P', ('→','P','Q'), ('→','Q','R')]
print("\nPremisas:", premisas)
print("Modus Ponens:", modus_ponens(premisas))
print("Silogismo hipotético:", silogismo_hipotetico(premisas))

print("\nSistema de Unificación (simplificado)")
print("")

def es_variable(x):
    return isinstance(x,str) and x.islower() and len(x)==1

def aplicar_subst(term, subst):
    if isinstance(term, tuple):
        return tuple(aplicar_subst(t, subst) for t in term)
    if isinstance(term, str) and term in subst:
        return subst[term]
    return term

def unificar(x,y,subst=None):
    if subst is None: subst={}
    x = aplicar_subst(x, subst)
    y = aplicar_subst(y, subst)
    if x==y: return subst
    if es_variable(x):
        s=subst.copy(); s[x]=y; return s
    if es_variable(y):
        s=subst.copy(); s[y]=x; return s
    if isinstance(x,tuple) and isinstance(y,tuple) and len(x)==len(y):
        s=subst.copy()
        for a,b in zip(x,y):
            s=unificar(a,b,s)
            if s is None: return None
        return s
    return None

ejemplos = [(('P','x'),('P','a')), (('Q','x','x'),('Q','a','b'))]
for t1,t2 in ejemplos:
    print(f"Unificar {t1} con {t2} -> {unificar(t1,t2)}")


print("\nCláusulas de Horn y Resolución SLD")
print("")

def parsear_literal(cadena):
    cadena = cadena.strip()
    if '(' in cadena:
        idx = cadena.index('(')
        nombre = cadena[:idx]
        args = cadena[idx+1:-1].split(',')
        return tuple([nombre]+[a.strip() for a in args])
    return (cadena,)

def parsear_clausula(texto):
    texto = texto.strip().replace('.','')
    if ':-' in texto:
        cabeza, cuerpo = texto.split(':-')
        cabeza = parsear_literal(cabeza)
        cuerpo = [parsear_literal(lit) for lit in cuerpo.split(',')]
        return ('regla',cabeza,cuerpo)
    else:
        return ('hecho', parsear_literal(texto))

base = [
    parsear_clausula("padre(juan,maria)."),
    parsear_clausula("padre(pedro,juan)."),
    parsear_clausula("abuelo(X,Y) :- padre(X,Z), padre(Z,Y).")
]

def resolver_goal(base,goal,subst=None):
    if subst is None: subst={}
    goal_sust = aplicar_subst(goal, subst)
    for c in base:
        if c[0]=='hecho':
            s = unificar(goal_sust,c[1],subst.copy())
            if s is not None:
                yield s
        elif c[0]=='regla':
            s = unificar(goal_sust,c[1],subst.copy())
            if s is not None:
                cuerpos = [aplicar_subst(lit,s) for lit in c[2]]
                if not cuerpos:
                    yield s
                else:
                    resultados = [s]
                    for lit in cuerpos:
                        nuevos=[]
                        for r in resultados:
                            nuevos.extend(resolver_goal(base,lit,r))
                        resultados = nuevos
                    for r in resultados:
                        yield r

goal = parsear_literal("abuelo(pedro,Y)")
print("\nConsulta SLD:", goal)
sols = list(resolver_goal(base,goal))
for i,s in enumerate(sols,1):
    res = aplicar_subst(goal,s)
    print(f"Solución {i}:", res)

print("\nProgramación con Cláusulas de Horn ")
print("")

conocimiento = [
    "hombre(juan).","hombre(pedro).","mujer(maria).",
    "padre(juan,maria).","padre(pedro,juan).",
    "abuelo(X,Y) :- padre(X,Z), padre(Z,Y)."
]

base_completa = [parsear_clausula(c) for c in conocimiento]

consultas = ["abuelo(pedro,Y)","padre(juan,X)"]

for c in consultas:
    goal = parsear_literal(c)
    print(f"\nConsulta: {c}")
    soluciones = list(resolver_goal(base_completa,goal))
    if soluciones:
        for i,s in enumerate(soluciones,1):
            res = aplicar_subst(goal,s)
            print(f"  Solución {i}: {res}")
    else:
        print("  No hay soluciones")


print("hola")