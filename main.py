#Nama   : Ganendra Satya Sindhunata
#NIM    : 24060124120025
#Kelas  : B - Informatika S1

import time
import random

# 1. DATASET: 9 PEMAIN LA DODGERS 2026 BERDASARKAN WEBSITE BASEBALL REFERENCE
players = [
    {"id": "P01", "name": "Shohei Ohtani",       "OBP": 0.414, "SLG": 0.511, "wOBA": 0.405},
    {"id": "P02", "name": "Freddie Freeman",     "OBP": 0.360, "SLG": 0.478, "wOBA": 0.368},
    {"id": "P03", "name": "Max Muncy",           "OBP": 0.346, "SLG": 0.511, "wOBA": 0.370},
    {"id": "P04", "name": "Teoscar Hernandez",   "OBP": 0.348, "SLG": 0.436, "wOBA": 0.342},
    {"id": "P05", "name": "Alex Freeland",       "OBP": 0.328, "SLG": 0.371, "wOBA": 0.312},
    {"id": "P06", "name": "Hyeseong Kim",        "OBP": 0.323, "SLG": 0.328, "wOBA": 0.298},
    {"id": "P07", "name": "Mookie Betts",        "OBP": 0.248, "SLG": 0.359, "wOBA": 0.270},
    {"id": "P08", "name": "Alex Call",           "OBP": 0.386, "SLG": 0.348, "wOBA": 0.335},
    {"id": "P09", "name": "Santiago Espinal",    "OBP": 0.224, "SLG": 0.340, "wOBA": 0.252}
]


# 2. MATRIKS BOBOT STRATEGIS (POSISI 1-9)
WEIGHTS = [
    {"alpha": 0.5, "beta": 0.1, "gamma": 0.4},  # Posisi 1 (Fokus OBP)
    {"alpha": 0.4, "beta": 0.2, "gamma": 0.4},  # Posisi 2
    {"alpha": 0.3, "beta": 0.3, "gamma": 0.4},  # Posisi 3
    {"alpha": 0.1, "beta": 0.5, "gamma": 0.4},  # Posisi 4 (Cleanup - Fokus SLG)
    {"alpha": 0.1, "beta": 0.5, "gamma": 0.4},  # Posisi 5
    {"alpha": 0.2, "beta": 0.4, "gamma": 0.4},  # Posisi 6
    {"alpha": 0.3, "beta": 0.3, "gamma": 0.4},  # Posisi 7
    {"alpha": 0.4, "beta": 0.2, "gamma": 0.4},  # Posisi 8
    {"alpha": 0.4, "beta": 0.2, "gamma": 0.4},  # Posisi 9
]

def evaluate_lineup(lineup):
    """Menghitung nilai f(S) berdasarkan rumus fungsi evaluasi"""
    total_score = 0
    for i in range(9):
        p = lineup[i]
        w = WEIGHTS[i]
        pos_score = (w["alpha"] * p["OBP"]) + (w["beta"] * p["SLG"]) + (w["gamma"] * p["wOBA"])
        total_score += pos_score
    return total_score


# 3. IMPLEMENTASI ALGORITMA
def solve_greedy(player_pool):
    start_time = time.perf_counter()
    available = player_pool.copy()
    lineup = []
    
    for i in range(9):
        best_player = max(available, key=lambda p: (WEIGHTS[i]["alpha"] * p["OBP"]) + 
                                                   (WEIGHTS[i]["beta"] * p["SLG"]) + 
                                                   (WEIGHTS[i]["gamma"] * p["wOBA"]))
        lineup.append(best_player)
        available.remove(best_player)
        
    end_time = time.perf_counter()
    return lineup, evaluate_lineup(lineup), (end_time - start_time) * 1000

def solve_dp(player_pool):
    start_time = time.perf_counter()
    memo = {}
    
    def dp(idx, mask):
        if idx == 9:
            return 0, []
        if (idx, mask) in memo:
            return memo[(idx, mask)]
        
        max_score = -1
        best_lineup = []
        
        for p_idx, p in enumerate(player_pool):
            if not (mask & (1 << p_idx)):
                w = WEIGHTS[idx]
                score_p = (w["alpha"] * p["OBP"]) + (w["beta"] * p["SLG"]) + (w["gamma"] * p["wOBA"])
                sub_score, sub_lineup = dp(idx + 1, mask | (1 << p_idx))
                total = score_p + sub_score
                
                if total > max_score:
                    max_score = total
                    best_lineup = [p] + sub_lineup
                    
        memo[(idx, mask)] = (max_score, best_lineup)
        return memo[(idx, mask)]

    score, lineup = dp(0, 0)
    end_time = time.perf_counter()
    return lineup, score, (end_time - start_time) * 1000

def solve_hill_climbing(player_pool, max_iterations=5000):
    start_time = time.perf_counter()
    current_lineup = player_pool.copy()
    random.shuffle(current_lineup)
    current_score = evaluate_lineup(current_lineup)
    
    for _ in range(max_iterations):
        neighbor = current_lineup.copy()
        idx1, idx2 = random.sample(range(9), 2)
        neighbor[idx1], neighbor[idx2] = neighbor[idx2], neighbor[idx1]
        neighbor_score = evaluate_lineup(neighbor)
        
        if neighbor_score > current_score:
            current_lineup = neighbor
            current_score = neighbor_score
            
    end_time = time.perf_counter()
    return current_lineup, current_score, (end_time - start_time) * 1000


# 4. DRIVER CODE FOR TESTING
if __name__ == "__main__":
    print("=== MENJALANKAN EKSPERIMEN OPTIMASI LINEUP L.A. DODGERS ===")
    
    g_lineup, g_score, g_time = solve_greedy(players)
    print("\n[Greedy Approach]")
    print(f"Skor Fungsi Evaluasi f(S): {g_score:.5f}")
    print(f"Waktu Komputasi          : {g_time:.4f} ms")
    print(f"Susunan Pemain           : {[p['name'] for p in g_lineup]}")
    
    hc_lineup, hc_score, hc_time = solve_hill_climbing(players)
    print("\n[Hill Climbing Approach]")
    print(f"Skor Fungsi Evaluasi f(S): {hc_score:.5f}")
    print(f"Waktu Komputasi          : {hc_time:.4f} ms")
    print(f"Susunan Pemain           : {[p['name'] for p in hc_lineup]}")
    
    dp_lineup, dp_score, dp_time = solve_dp(players)
    print("\n[Dynamic Programming Approach]")
    print(f"Skor Fungsi Evaluasi f(S): {dp_score:.5f}")
    print(f"Waktu Komputasi          : {dp_time:.4f} ms")
    print(f"Susunan Pemain           : {[p['name'] for p in dp_lineup]}")