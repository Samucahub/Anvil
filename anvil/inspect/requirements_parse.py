def parse_requirements(req_file):
    reqs = set()

    for line in req_file.read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        reqs.add(line.split("==")[0].split(">=")[0])

    return reqs
