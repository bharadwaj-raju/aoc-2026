const WAYPOINTS: &str = "roygbv";

fn program_distance(program: &str) -> usize {
    let mut distance = 0;
    let mut pos = 0;

    for dest in program.chars() {
        if dest == WAYPOINTS.chars().nth(pos).unwrap() {
            distance += WAYPOINTS.len();
        } else {
            while WAYPOINTS.chars().nth(pos).unwrap() != dest {
                distance += 1;
                pos = (pos + 1) % WAYPOINTS.len();
            }
        }
    }

    distance
}

pub fn main() {
    let input_path = std::env::args().nth(1).expect("requires input file arg");
    let input = std::fs::read_to_string(input_path).expect("input file should be readable");

    let program = input.trim();
    println!("p1 = {}", program_distance(&program));

    let mut max_dist_program: Vec<char> = program.chars().collect();
    max_dist_program
        .sort_by_cached_key(|dest| std::cmp::Reverse(program_distance(&dest.to_string())));

    let max_dist_program: String = max_dist_program.iter().collect();
    println!("{}", max_dist_program);
    println!("p2 = {}", program_distance(&max_dist_program));
}
