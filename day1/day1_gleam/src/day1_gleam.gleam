import gleam/dict
import gleam/int
import gleam/io
import gleam/list
import gleam/string

import argv
import simplifile as file

pub fn main() {
  case argv.load().arguments {
    [path] -> {
      let assert Ok(contents) = file.read(path)
      let ids =
        contents
        |> string.split("\n")
        |> list.map(string.trim)
        |> list.filter(fn(line) { line != "" })

      let ids_by_freq =
        ids
        |> list.group(fn(id) { id })
        |> dict.map_values(fn(_id, id_instances) { list.length(id_instances) })
        |> dict.to_list
        |> list.sort(fn(a, b) { int.compare(b.1, a.1) })
        |> list.map(fn(pair) {
          let assert Ok(id) = int.parse(pair.0)
          id
        })

      let p1 =
        ids_by_freq
        |> list.take(3)
        |> list.fold(1, fn(acc, id) { acc * id })

      let p2 =
        ids_by_freq
        |> list.reverse
        |> list.take(3)
        |> list.fold(1, fn(acc, id) { acc * id })

      io.println(int.to_string(p1))
      io.println(int.to_string(p2))
    }
    _ -> io.println_error("Requires input file as argument")
  }
}
