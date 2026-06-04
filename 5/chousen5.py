# エコシステムモデル（ゴミ問題）
def ecomodel(n, m, k):

    n_list = []
    m_list = []
    k_list = []
    i = 0
    
    while i < 360:
        n_dev = n - 1000  
        m_dev = m - 50    
        k_dev = k - 50   
        
        n = n - (3/100) * m_dev - (2/100) * k_dev + (1/100) * n_dev
        
        m = m + (4/100) * k_dev - (2/100) * m_dev
        
        k = k + (3/100) * n_dev - (2/100) * k_dev
        
        if i % 10 == 0:
            print(f"ゴミ:{n:.1f}, リサイクル率:{m:.1f}, 環境意識:{k:.1f}, 時間:{i}")
            n_list.append(n)
            m_list.append(m)
            k_list.append(k)
        i += 1
    
    return n_list, m_list, k_list


import matplotlib.pyplot as plt
import numpy as np
import japanize_matplotlib

x = np.arange(0, 360, 10)

print("=== 初期値1: ゴミ多い、リサイクル低、意識低 ===")
n1, m1, k1 = ecomodel(1500, 30, 30)

print("\n=== 初期値2: ゴミ少ない、リサイクル高、意識高 ===")
n2, m2, k2 = ecomodel(500, 70, 70)

print("\n=== 初期値3: 中間値 ===")
n3, m3, k3 = ecomodel(1000, 50, 50)

plt.figure(figsize=(15, 5))

plt.subplot(1, 3, 1)
plt.plot(x, n1, label='初期:ゴミ多', marker='o', markersize=3)
plt.plot(x, n2, label='初期:ゴミ少', marker='s', markersize=3)
plt.plot(x, n3, label='初期:中間', marker='^', markersize=3)
plt.axhline(y=1000, color='gray', linestyle='--', alpha=0.5)
plt.xlabel('Time')
plt.ylabel('ゴミの量 (n)')
plt.title('ゴミの量の推移')
plt.legend()
plt.grid(True)

plt.subplot(1, 3, 2)
plt.plot(x, m1, label='初期:ゴミ多', marker='o', markersize=3)
plt.plot(x, m2, label='初期:ゴミ少', marker='s', markersize=3)
plt.plot(x, m3, label='初期:中間', marker='^', markersize=3)
plt.axhline(y=50, color='gray', linestyle='--', alpha=0.5)
plt.xlabel('Time')
plt.ylabel('リサイクル率 (m)')
plt.title('リサイクル率の推移')
plt.legend()
plt.grid(True)

plt.subplot(1, 3, 3)
plt.plot(x, k1, label='初期:ゴミ多', marker='o', markersize=3)
plt.plot(x, k2, label='初期:ゴミ少', marker='s', markersize=3)
plt.plot(x, k3, label='初期:中間', marker='^', markersize=3)
plt.axhline(y=50, color='gray', linestyle='--', alpha=0.5)
plt.xlabel('Time')
plt.ylabel('環境意識 (k)')
plt.title('環境意識の推移')
plt.legend()
plt.grid(True)

plt.tight_layout()
plt.show()
