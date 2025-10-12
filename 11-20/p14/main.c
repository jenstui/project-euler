#include <stdio.h>

typedef unsigned long long uint64;


uint64 next_collatz(uint64 n) {
    return n & 1 ? 3 * n + 1 : n / 2;
}



int main() {
    int max_iter = 0;
    int best_num;

    for (int i = 1; i < 1000000; i++) {
        uint64 current = i;
        int iter = 0;

        while (current > 1) {
            current = next_collatz(current);
            iter++;
        }

        if (iter > max_iter) {
            max_iter = iter;
            best_num = i;
        }

        if (i % 10000 == 0) {
            printf("Did %d\n", i);
        }
    }

    printf("Resultat: %d iterations, Nombre du debut: %d", max_iter, best_num);

    return 0;
}