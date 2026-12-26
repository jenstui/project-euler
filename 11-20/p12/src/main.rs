use std::collections::HashMap;

fn triangle_nums() -> impl Iterator<Item = u64> {
    let mut s = 1u64;

    std::iter::from_fn(move || {
        let n = s * (s + 1) / 2;
        s += 1;
        Some(n)
    })
}

fn factors_list_length(cache: &mut HashMap<u64, u64>, n: u64) -> u64 {
    if let Some(v) = cache.get(&n) {
        return *v;
    }

    let mut s = 0;
    for i in 1..(n.isqrt() + 1) {
        if n % i == 0 {
            if i * i == n { s += 1 } else { s += 2 }
        }
    }
    cache.insert(n, s);
    s
}

fn main() {
    let mut cache = HashMap::<u64, u64>::new();
    for n in triangle_nums() {
        let factors = factors_list_length(&mut cache, n);
        if factors > 500 {
            println!("{n}, {factors}");
            break;
        }
    }
}
