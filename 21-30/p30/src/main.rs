fn digits_from_num(mut x: u64) -> Vec<u64> {
    let mut out = Vec::new();
    while x != 0 {
        let r = x % 10;
        x /= 10;
        out.insert(0, r);
    }
    out
}

fn fifth(x: u64) -> u64 {
    x * x * x * x * x
}

fn sum_of_fifth(digits: &[u64]) -> u64 {
    digits.into_iter().map(|&x| fifth(x)).sum()
}

fn solve() -> u64 {
    let mut s = 0;
    for i in 2..999_999 {
        if i == sum_of_fifth(&digits_from_num(i)) {
            s += i;
        }
    }
    s
}

fn main() {
    let ans = solve();
    println!("{ans}");
}
