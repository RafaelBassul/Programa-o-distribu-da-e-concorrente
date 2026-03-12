import queue
import threading
import time
from timeit import default_timer as timer
from math import sqrt


# ---------------------------------------------------------------------------
# Logica de primos (de primonucleo.py)
# ---------------------------------------------------------------------------

def eh_primo(x):
    """
    Retorna o proprio numero se for primo, None caso contrario.
    """
    if x < 2:
        return None
    if x == 2:
        return x
    if x % 2 == 0:
        return None

    limit = int(sqrt(x)) + 1
    for i in range(3, limit, 2):
        if x % i == 0:
            return None
    return x


# ---------------------------------------------------------------------------
# Thread (mesmo corpo do example_queue_thread.py)
# ---------------------------------------------------------------------------

class MyThread(threading.Thread):
    def __init__(self, name):
        threading.Thread.__init__(self)
        self.name = name

    def run(self):
        print('Iniciando thread %s.' % self.name)
        processando_fila()
        print('Encerrando thread %s.' % self.name)


# Gerenciador de filas — cada item e uma tupla (inicio, quantidade)
my_queue = queue.Queue()


def buscar_primos_no_intervalo(inicio, quantidade):
    """Encontra todos os primos em [inicio, inicio+quantidade)."""
    name_thread = threading.current_thread().name
    primos = []

    for num in range(inicio, inicio + quantidade):
        if eh_primo(num) is not None:
            primos.append(num)

    resultado = (
        f'Intervalo [{inicio:,} - {inicio + quantidade:,}): '
        f'{len(primos)} primos encontrados'
    )
    if primos:
        resultado += f' | menor={primos[0]:,}  maior={primos[-1]:,}'
    resultado += '\n' + '_' * 60

    print(f'[{name_thread}] {resultado}')


def processando_fila():
    while True:
        try:
            inicio, quantidade = my_queue.get(block=False)
        except queue.Empty:
            return
        else:
            buscar_primos_no_intervalo(inicio, quantidade)


# ---------------------------------------------------------------------------
# Configuracao do intervalo e divisao em 8 sub-intervalos
# ---------------------------------------------------------------------------

_inicio    = 10 ** 13
_quantidade = 1_000
_n_partes  = 8

tamanho_parte = _quantidade // _n_partes  # 125 numeros por sub-intervalo

print(f'Intervalo total : {_inicio:,} ate {_inicio + _quantidade:,}')
print(f'Sub-intervalos  : {_n_partes} partes de {tamanho_parte} numeros cada\n')

# Inserir os 8 sub-intervalos na fila
for i in range(_n_partes):
    inicio_parte = _inicio + i * tamanho_parte
    my_queue.put((inicio_parte, tamanho_parte))

# ---------------------------------------------------------------------------
# Criar e inicializar as threads
# ---------------------------------------------------------------------------

thread_01 = MyThread('A')
thread_02 = MyThread('B')
thread_03 = MyThread('C')

start = timer()

thread_01.start()
thread_02.start()
thread_03.start()

# Garantir a devida conclusao de cada uma das threads
thread_01.join()
thread_02.join()
thread_03.join()

tempo_total = timer() - start
print(f'Algoritmo finalizado! Tempo total: {tempo_total:.4f} s')
