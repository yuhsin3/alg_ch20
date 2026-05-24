import time
import networkx as nx

def run_experiment():
    # 1. 讀取資料集
    file_path = r"C:\Users\olivia\OneDrive\桌面\graph_experiment\facebook_combined.txt"
    print("正在載入圖形資料 (facebook_combined.txt)...")
    
    # 讀取無向圖邊清單
    G = nx.read_edgelist(file_path, nodetype=int)
    
    # 2. 計算圖的基本統計量 (用於心得撰寫)
    num_nodes = G.number_of_nodes()       # |V|
    num_edges = G.number_of_edges()       # |E|
    avg_degree = (2 * num_edges) / num_nodes  # 平均度數
    
    print("\n" + "="*30)
    print("【圖形基本統計數據】")
    print(f" 節點數 |V| : {num_nodes}")
    print(f" 邊  數 |E| : {num_edges}")
    print(f" 平均度數   : {avg_degree:.2f}")
    print("="*30 + "\n")
    
    # 設定走訪起點為節點 0
    source_node = 0
    
    # 3. 量測 BFS 執行時間
    print("開始執行 BFS 遍歷...")
    start_bfs = time.perf_counter()
    # 使用 list() 強制走訪完畢，確保時間計算精準
    bfs_result = list(nx.bfs_edges(G, source=source_node))
    end_bfs = time.perf_counter()
    bfs_time = end_bfs - start_bfs
    print(f"  => BFS 完成！耗時: {bfs_time:.6f} 秒\n")
    
    # 4. 量測 DFS 執行時間
    print("開始執行 DFS 遍歷...")
    start_dfs = time.perf_counter()
    # 使用 list() 強制走訪完畢
    dfs_result = list(nx.dfs_edges(G, source=source_node))
    end_dfs = time.perf_counter()
    dfs_time = end_dfs - start_dfs
    print(f"  => DFS 完成！耗時: {dfs_time:.6f} 秒\n")
    
    print(f"【時間差統計】")
    print(f" BFS 與 DFS 的時間差: {abs(bfs_time - dfs_time):.6f} 秒")

if __name__ == "__main__":
    run_experiment()