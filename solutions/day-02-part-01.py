from shared import get_raw_input, write_output

raw_input = get_raw_input("day-02", example_mode=False)

ORDER = {
  "r": 0,
  "o": 1,
  "y": 2,
  "g": 3,
  "b": 4,
  "v": 5
}

current_pos = "r"
current_distance = 0
for char in raw_input:
  if char in ORDER.keys():
    d = (ORDER[char] - ORDER[current_pos]) % len(ORDER.keys())
    current_distance += d if d != 0 else 6
    current_pos = char

write_output("day-02-part-01", current_distance)
