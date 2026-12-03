fn grid_get<'a>(grid: &'a Vec<&'a [u8]>, pos: (i32, i32)) -> Option<u8> {
    let (x, y) = pos;
    if y < 0 || x < 0 {
        None
    } else {
        grid.get(y as usize)
            .and_then(|row| row.get(x as usize))
            .cloned()
    }
}

fn main() {
    let input_path = std::env::args().nth(1).expect("requires input file arg");
    let input = std::fs::read_to_string(input_path).expect("input file should be readable");

    let grid: Vec<_> = input.lines().map(|line| line.as_bytes()).collect();
    let all_trees: Vec<_> = grid
        .iter()
        .enumerate()
        .flat_map(|(y, row)| row.iter().enumerate().map(move |(x, cell)| (x, y, cell)))
        .filter(|(_x, _y, cell)| **cell == b'#')
        .map(|(x, y, _cell)| (x as i32, y as i32))
        .collect();
    let mut all_squares = 0;
    for (i, t1) in all_trees.iter().enumerate() {
        for t2 in &all_trees[i + 1..] {
            let (x1, y1) = t1;
            let (x2, y2) = t2;
            let dx = x2 - x1;
            let dy = y2 - y1;
            let t3 = (x1 - dy, y1 + dx);
            let t4 = (x2 - dy, y2 + dx);
            if dx > 0 && grid_get(&grid, t3) == Some(b'#') && grid_get(&grid, t4) == Some(b'#') {
                all_squares += 1;
            }
        }
    }
    println!("p2 = {}", all_squares);
}
