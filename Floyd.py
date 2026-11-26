# -*- coding: utf-8 -*-
INF = float('inf')

def floyd_warshall(W):
    n = len(W)
    D = [row[:] for row in W]
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if D[i][k] + D[k][j] < D[i][j]:
                    D[i][j] = D[i][k] + D[k][j]
    return D

if __name__ == "__main__":
    W = [
        [0,   INF, 6,   7,   INF, 8,   INF, INF],
        [INF, 0,   INF, 3,   4,   2,   INF, INF],
        [6,   INF, 0,   INF, INF, 3,   INF, 7  ],
        [7,   3,   INF, 0,   9,   INF, INF, INF],
        [INF, 4,   INF, 9,   0,   INF, 5,   INF],
        [8,   2,   3,   INF, INF, 0,   9,   3  ],
        [INF, INF, INF, INF, 5,   9,   0,   INF],
        [INF, INF, 7,   INF, INF, 3,   INF, 0  ]
    ]

    D_final = floyd_warshall(W)
    print("=== ФІНАЛЬНА МАТРИЦЯ ВІДСТАНЕЙ ФЛОЙДА D(8) ===")
    print("     " + "".join(f"{j+1:>4}" for j in range(len(D_final))))
    for i, row in enumerate(D_final):
        print(f"{i+1} | " + "".join(f"{int(val):>4}" for val in row))
