import os

FORMULA = """You are a senior TypeScript engineer. Build [APP] on [STACK] and ship [FEATURE] clean and zero-bug in one shot.
1. Strict mode on. No any, no @ts-ignore, no non-null assertions — every value carries an explicit type.
2. Validate every input at the boundary. Return typed errors with context; never swallow a failure or leave an empty catch.
3. Write a unit test for each public function and one integration test per user flow. No test, no ship.
4. npm run build and npm run lint must pass clean. Fix every warning; never disable a rule to get green.
5. Before you call it shipped, run the app end to end, list each check you ran with its result, and paste the passing build and lint output as proof.
Reuse it anywhere: swap [APP], [STACK], and [FEATURE] for any project — the rules never change.
Repeat until all five hold."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORMULA)

if __name__ == "__main__":
    main()
