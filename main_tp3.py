from recursions import mult, factor, power, teams, knapsack, knapsack_memo
from advanced_sorts import quicksort, quickselect

def run_tp3():
    print("--- 1. Multiplicacao Recursiva ---")
    print(f"Produto 5 x 4: {mult(5, 4)}")

    print("\n--- 2. Fatoracao ---")
    print(f"Fatores de 36: {factor(36)}")
    print(f"Fatores de 17 (Primo): {factor(17)}")

    print("\n--- 3. Potenciacao ---")
    print(f"2 elevado a -3: {power(2, -3)}")

    print("\n--- 5. Combinacao de Times ---")
    print(teams(["A", "B", "C", "D"], 2))

    print("\n--- 6 e 8. Knapsack Tradicional vs Memoization ---")
    pesos = [2, 3, 5, 7, 10]
    alvo = 12
    print(f"Mochila (Soma exata {alvo}): {knapsack(alvo, pesos)}")
    print(f"Mochila c/ DP: {knapsack_memo(alvo, pesos)}")

    print("\n--- 10 e 12. Comparacao QuickSort vs QuickSelect ---")
    arr_sort = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5]
    arr_sel = list(arr_sort)
    
    stats_sort = {'comparisons': 0, 'copies': 0}
    quicksort(arr_sort, 0, len(arr_sort) - 1, stats_sort)
    print(f"QuickSort -> Comparacoes: {stats_sort['comparisons']}, Copias: {stats_sort['copies']}")

    stats_sel = {'comparisons': 0, 'copies': 0}
    mediana_index = len(arr_sel) // 2
    mediana = quickselect(arr_sel, 0, len(arr_sel) - 1, mediana_index, stats_sel)
    print(f"QuickSelect (Mediana: {mediana}) -> Comparacoes: {stats_sel['comparisons']}, Copias: {stats_sel['copies']}")

if __name__ == "__main__":
    run_tp3()