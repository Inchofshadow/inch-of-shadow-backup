"""Outside tool connectors (plans/research/outside-tools-2026-11-10.md section 3).

One small file per tool, all with the same call: run(input_dir, recipe) -> output_path. Fixed argument
list, no shell, a time limit, every path checked to sit inside the project; the output is always a new file.
"""
