import queue
import threading
import time
from math import sqrt
from timeit import default_timer as timer

# 1. Função Matemática Base
def eh_primo(x):
    if x < 2: return None
    if x == 2: return x
    if x % 2 == 0: return None
    limit = int(sqrt(x)) + 1
    for i in range(3, limit, 2):
        if x % i == 0:
            return None
    return x

# 2. Classe de Thread que processa INTERVALOS
class WorkerIntervalo(threading.Thread):
    def __init__(self, name, fila, lock, resultados_globais):
        threading.Thread.__init__(self)
        self.name = name
        self.fila = fila
        self.lock = lock
        self.resultados_globais = resultados_globais
    
    def run(self):
        with self.lock:
            print(f'[Thread {self.name}] Pronta para processar.')
        
        while True:
            try:
                # Pega um intervalo do array (ex: (1, 20))
                intervalo = self.fila.get(block=False)
            except queue.Empty:
                break
            else:
                inicio, fim = intervalo
                primos_do_intervalo = []
                
                # Processa todos os números dentro DESTE intervalo
                for num in range(inicio, fim + 1):
                    if eh_primo(num):
                        primos_do_intervalo.append(num)
                
                # Salva os resultados com segurança
                with self.lock:
                    print(f'[Thread {self.name}] Processou {inicio} até {fim}. Encontrou: {primos_do_intervalo}')
                    self.resultados_globais.extend(primos_do_intervalo)
                
                self.fila.task_done()

# 3. Configuração e Execução
if __name__ == "__main__":
    minha_queue = queue.Queue()
    print_lock = threading.Lock()
    todos_os_primos = []

    # Array de 9 intervalos conforme solicitado
# Cada intervalo processa 1.000 números na casa de 1 trilhão
    base = 10**12
    lista_de_tarefas = [
        (base, base + 1000),
        (base + 1001, base + 2000),
        (base + 2001, base + 3000),
        (base + 3001, base + 4000),
        (base + 4001, base + 5000),
        (base + 5001, base + 6000),
        (base + 6001, base + 7000),
        (base + 7001, base + 8000),
        (base + 8001, base + 9000)
    ]

    # Alimenta a fila com os intervalos
    for tarefa in lista_de_tarefas:
        minha_queue.put(tarefa)

    # Criando 3 threads para dividir o trabalho (3 intervalos para cada, em média)
    threads = [
        WorkerIntervalo('A', minha_queue, print_lock, todos_os_primos),
        WorkerIntervalo('B', minha_queue, print_lock, todos_os_primos),
        WorkerIntervalo('C', minha_queue, print_lock, todos_os_primos)
    ]

    start_total = timer()

    for t in threads:
        t.start()

    for t in threads:
        t.join()

    # Resultado final consolidado
    todos_os_primos.sort()
    
    print("\n" + "="*40)
    print(f"PROCESSAMENTO FINALIZADO")
    print(f"Total de primos encontrados: {len(todos_os_primos)}")
    print(f"Lista completa: {todos_os_primos}")
    print(f"Tempo de execução: {timer() - start_total:.5f}s")
    print("="*40)
