def get_raw_input(day: str, example_mode: bool = False):
  return open(f"./input/{day}{'-example' if example_mode else ''}.txt", "r").read()

def write_output(day_and_part: str, output):
  output_file = open(f"./output/{day_and_part}.txt", "w")
  output_file.write(str(output))