import sys

blocked = set(open("blocked_dependencies.txt").read().splitlines())

for line in open("requirements.txt"):
    pkg = line.strip()
    if pkg in blocked:
        print(f"❌ BLOCKED: {pkg}")
        sys.exit(1)
