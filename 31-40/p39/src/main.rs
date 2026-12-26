use std::collections::HashSet;

fn is_right_angle(a: u64, b: u64, c: u64) -> bool {
    c * c == a * a + b * b
}

fn num_of_solutions(p: u64) -> usize {
    let mut s = HashSet::<u64>::new();

    for c in 1..(p / 2) {
        for b in 1..c {
            for a in 1..b {
                let triplet = [a, b, c];
                if triplet.iter().sum::<u64>() == p && is_right_angle(a, b, c) {
                    s.insert(triplet.iter().product());
                }
            }
        }
    }
    s.len()
}

fn main() {
    let mut m_i = 1;
    let mut maxi = 0;
    for i in 1..=1000 {
        let res = num_of_solutions(i);
        if maxi < res {
            m_i = i;
        }

        maxi = maxi.max(res);
    }
    println!("{m_i} {maxi}");
}
