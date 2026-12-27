fn sieve(n: usize) -> usize {
    if n < 2 {
        return 0;
    }

    let mut is_prime = vec![true; n as usize + 1];
    is_prime[0] = false;
    is_prime[1] = false;

    let mut p = 2;
    while p * p <= n {
        if is_prime[p] {
            for mul in ((p * p)..(n + 1)).step_by(p) {
                is_prime[mul] = false;
            }
        }
        p += 1;
    }

    is_prime
        .into_iter()
        .enumerate()
        .filter_map(|(i, b)| b.then_some(i))
        .sum()
}

fn main() {
    println!("{}", sieve(2_000_000));
}
