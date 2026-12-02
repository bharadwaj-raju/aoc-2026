const WAYPOINTS: &[u8] = b"roygbv";

fn program_distance(program: &[u8]) -> usize {
    let mut distance = 0;
    let mut pos = 0;

    for &dest in program {
        let target = WAYPOINTS
            .iter()
            .position(|&w| w == dest)
            .expect("invalid waypoint");
        if target == pos {
            distance += WAYPOINTS.len();
        } else {
            distance += (target + WAYPOINTS.len() - pos) % WAYPOINTS.len();
            pos = target;
        }
    }

    distance
}

fn main() {
    let input_path = std::env::args().nth(1).expect("requires input file arg");
    let input = std::fs::read_to_string(input_path).expect("input file should be readable");

    let program = input.trim().as_bytes();
    println!("p1 = {}", program_distance(program));

    let mut max_dist_program = program.to_vec();
    max_dist_program.sort_by_cached_key(|&dest| std::cmp::Reverse(program_distance(&[dest])));

    println!("{}", String::from_utf8_lossy(&max_dist_program));
    println!("p2 = {}", program_distance(&max_dist_program));
}
