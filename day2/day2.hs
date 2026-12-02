import Data.List (elemIndex, delete)
import Data.Maybe (fromMaybe, listToMaybe)
import Data.Text qualified as Text

dist :: Char -> Char -> Int
dist x y =
  if x == y
    then (length waypoints)
    else case (elemIndex x waypoints, elemIndex y waypoints) of
      (Just i, Just j) -> mod (j - i) (length waypoints)
      _ -> error "unknown waypoint"
  where
    waypoints = "roygbv"

programDist :: Char -> [Char] -> Int
programDist x [] = 0
programDist x (y : rest) = (dist x y) + (programDist y rest)

furthest :: Char -> [Char] -> Char
furthest x [y] = y
furthest x (y : rest) =
  if dist x y >= dist x bestOfTheRest
    then y
    else bestOfTheRest
  where
    bestOfTheRest = furthest x rest

route :: Char -> [Char] -> [Char]
route _ [] = []
route x [y] = [y]
route x ys = best : route best (delete best ys) where best = (furthest x ys)

main = do
  rawInput <- readFile "input"
  let input = fromMaybe "" (listToMaybe (lines rawInput))
  putStrLn (show (programDist 'r' input))
  putStrLn (show (programDist 'r' (route 'r' input)))
